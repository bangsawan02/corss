"""GitHub catch-up digest: everything merged in a repo since a date and the PRs still
waiting on review, each as a one-line summary with a link, posted to the token owner's
own Slack DM (a self-conversation is only writable with a Slack user token).
"""

from __future__ import annotations

import os
from datetime import date, timedelta

import pydantic
import mistralai.workflows as workflows

GITHUB_API = "https://api.github.com"
SLACK_API = "https://slack.com/api"
MAX_MERGED_PAGES = 10
MAX_REVIEW_CHECKS = 30


class CatchupInput(pydantic.BaseModel):
    repo: str
    since: str
    dry_run: bool = False


class PullRequestSummary(pydantic.BaseModel):
    number: int
    title: str
    url: str
    author: str
    merged_at: str | None = None
    updated_at: str | None = None


class CatchupOutput(pydantic.BaseModel):
    repo: str
    since: str
    merged: list[PullRequestSummary]
    awaiting_review: list[PullRequestSummary]
    digest: str
    posted_to: str | None = None
    dry_run: bool


def parse_repo(repo: str) -> tuple[str, str]:
    cleaned = repo.strip().strip("/")
    for prefix in ("https://github.com/", "http://github.com/", "github.com/", "git@github.com:"):
        if cleaned.startswith(prefix):
            cleaned = cleaned[len(prefix) :]
    cleaned = cleaned.removesuffix(".git").strip("/")
    parts = cleaned.split("/")
    if len(parts) != 2 or not all(parts):
        raise ValueError(f"expected a repo handle like 'owner/name' or a GitHub URL, got: {repo!r}")
    return parts[0], parts[1]


def _github_headers() -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "github-catchup-digest",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _parse_since(since: str) -> str:
    return date.fromisoformat(since.strip()).isoformat()


def _on_or_after(iso_timestamp: str | None, since: str) -> bool:
    return iso_timestamp is not None and iso_timestamp[:10] >= since


def build_digest(
    repo: str,
    since: str,
    merged: list[PullRequestSummary],
    awaiting_review: list[PullRequestSummary],
) -> str:
    lines = [f"*Catch-up for `{repo}` since {since}*", ""]

    lines.append(f"*Merged ({len(merged)})*")
    if merged:
        lines.extend(f"• <{pr.url}|#{pr.number} {pr.title}> — _{pr.author}_" for pr in merged)
    else:
        lines.append("_Nothing merged in this period._")
    lines.append("")

    lines.append(f"*Waiting on review ({len(awaiting_review)})*")
    if awaiting_review:
        lines.extend(f"• <{pr.url}|#{pr.number} {pr.title}> — _{pr.author}_" for pr in awaiting_review)
    else:
        lines.append("_Nothing waiting on review._")

    return "\n".join(lines)


@workflows.activity(
    name="fetch-github-pull-requests",
    start_to_close_timeout=timedelta(seconds=120),
)
async def fetch_github_pull_requests(
    owner: str, repo: str, since: str
) -> tuple[list[PullRequestSummary], list[PullRequestSummary]]:
    import httpx

    since = _parse_since(since)
    merged: list[PullRequestSummary] = []
    open_prs: list[dict] = []

    async with httpx.AsyncClient(
        base_url=GITHUB_API, headers=_github_headers(), timeout=30.0, follow_redirects=True
    ) as client:
        for page in range(1, MAX_MERGED_PAGES + 1):
            response = await client.get(
                f"/repos/{owner}/{repo}/pulls",
                params={
                    "state": "closed",
                    "sort": "updated",
                    "direction": "desc",
                    "per_page": 100,
                    "page": page,
                },
            )
            response.raise_for_status()
            items = response.json()
            if not items:
                break
            reached_past_window = True
            for pr in items:
                if _on_or_after(pr.get("merged_at"), since):
                    merged.append(_to_summary(pr))
                if _on_or_after(pr.get("updated_at"), since):
                    reached_past_window = False
            if reached_past_window:
                break

        response = await client.get(
            f"/repos/{owner}/{repo}/pulls",
            params={"state": "open", "sort": "updated", "direction": "desc", "per_page": 100},
        )
        response.raise_for_status()
        open_prs = response.json()

    awaiting_review: list[PullRequestSummary] = []
    candidates = [pr for pr in open_prs if not pr.get("draft")][:MAX_REVIEW_CHECKS]
    async with httpx.AsyncClient(
        base_url=GITHUB_API, headers=_github_headers(), timeout=30.0, follow_redirects=True
    ) as client:
        for pr in candidates:
            response = await client.get(f"/repos/{owner}/{repo}/pulls/{pr['number']}/reviews")
            if response.status_code == 404:
                awaiting_review.append(_to_summary(pr))
                continue
            response.raise_for_status()
            if not any(review.get("state") == "APPROVED" for review in response.json()):
                awaiting_review.append(_to_summary(pr))

    return merged, awaiting_review


def _to_summary(pr: dict) -> PullRequestSummary:
    return PullRequestSummary(
        number=pr["number"],
        title=pr.get("title") or f"pull request #{pr['number']}",
        url=pr["html_url"],
        author=(pr.get("user") or {}).get("login") or "unknown",
        merged_at=pr.get("merged_at"),
        updated_at=pr.get("updated_at"),
    )


@workflows.activity(
    name="post-slack-digest",
    start_to_close_timeout=timedelta(seconds=60),
)
async def post_slack_digest(digest: str) -> str:
    import httpx

    token = os.environ.get("SLACK_USER_TOKEN")
    if not token:
        raise RuntimeError("SLACK_USER_TOKEN is not set; bind it as a workspace secret")

    async with httpx.AsyncClient(
        base_url=SLACK_API,
        headers={"Authorization": f"Bearer {token}"},
        timeout=30.0,
    ) as http:
        auth = (await http.post("/auth.test")).json()
        if not auth.get("ok"):
            raise RuntimeError(f"Slack auth.test failed: {auth.get('error')}")
        user_id = auth["user_id"]

        opened = (await http.post("/conversations.open", json={"users": user_id})).json()
        if not opened.get("ok") and opened.get("error") != "already_open":
            raise RuntimeError(f"Slack conversations.open failed: {opened.get('error')}")
        channel = opened["channel"]["id"]

        posted = (
            await http.post(
                "/chat.postMessage",
                json={"channel": channel, "text": digest, "unfurl_links": False},
            )
        ).json()
        if not posted.get("ok"):
            raise RuntimeError(f"Slack chat.postMessage failed: {posted.get('error')}")
        return f"<@{user_id}> (DM)"


@workflows.workflow.define(name="github-catchup-digest")
class GitHubCatchupWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, params: CatchupInput) -> CatchupOutput:
        owner, name = parse_repo(params.repo)
        since = _parse_since(params.since)
        merged, awaiting_review = await fetch_github_pull_requests(
            owner=owner, repo=name, since=since
        )
        digest = build_digest(params.repo, since, merged, awaiting_review)
        posted_to = None
        if not params.dry_run:
            posted_to = await post_slack_digest(digest=digest)
        return CatchupOutput(
            repo=params.repo,
            since=since,
            merged=merged,
            awaiting_review=awaiting_review,
            digest=digest,
            posted_to=posted_to,
            dry_run=params.dry_run,
        )
