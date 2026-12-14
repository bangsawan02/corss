import asyncio
from datetime import timedelta

import pytest
import mistralai.workflows as workflows
from mistralai.workflows.testing import create_test_worker

from worker.workflows import github_catchup as gc


def test_parse_repo_accepts_handles_and_urls() -> None:
    assert gc.parse_repo("bangsawan02/corss") == ("bangsawan02", "corss")
    assert gc.parse_repo("https://github.com/bangsawan02/corss") == ("bangsawan02", "corss")
    assert gc.parse_repo("https://github.com/bangsawan02/corss.git/") == ("bangsawan02", "corss")
    with pytest.raises(ValueError):
        gc.parse_repo("not-a-repo")


def test_build_digest_lists_each_pr_on_one_line_with_link() -> None:
    merged = [
        gc.PullRequestSummary(
            number=1,
            title="Add feature",
            url="https://github.com/o/r/pull/1",
            author="alice",
            merged_at="2026-12-02T10:00:00Z",
        )
    ]
    awaiting = [
        gc.PullRequestSummary(
            number=2,
            title="Fix bug",
            url="https://github.com/o/r/pull/2",
            author="bob",
            updated_at="2026-12-03T10:00:00Z",
        )
    ]
    digest = gc.build_digest("o/r", "2026-12-01", merged, awaiting)
    assert "*Merged (1)*" in digest
    assert "<https://github.com/o/r/pull/1|#1 Add feature> — _alice_" in digest
    assert "*Waiting on review (1)*" in digest
    assert "<https://github.com/o/r/pull/2|#2 Fix bug> — _bob_" in digest


@workflows.activity(name="fetch-github-pull-requests")
async def _stub_fetch(owner: str, repo: str, since: str) -> tuple[list, list]:
    merged = [
        gc.PullRequestSummary(
            number=101,
            title="Merged work",
            url="https://github.com/bangsawan02/corss/pull/101",
            author="carol",
            merged_at=f"{since}T12:00:00Z",
        )
    ]
    awaiting = [
        gc.PullRequestSummary(
            number=102,
            title="Open work",
            url="https://github.com/bangsawan02/corss/pull/102",
            author="dave",
            updated_at=f"{since}T13:00:00Z",
        )
    ]
    return merged, awaiting


async def test_dry_run_builds_digest_without_posting(temporal_env) -> None:
    async with create_test_worker(
        temporal_env,
        workflows=[gc.GitHubCatchupWorkflow],
        activities=[_stub_fetch],
    ):
        handle = await temporal_env.client.start_workflow(
            "github-catchup-digest",
            {"repo": "bangsawan02/corss", "since": "2026-01-01", "dry_run": True},
            id="test-github-catchup-digest",
            task_queue="test-task-queue",
            execution_timeout=timedelta(seconds=10),
        )
        result = await asyncio.wait_for(handle.result(), timeout=15)

    assert result["dry_run"] is True
    assert result["posted_to"] is None
    assert "#101 Merged work" in result["digest"]
    assert "#102 Open work" in result["digest"]
    assert "Waiting on review (1)" in result["digest"]
