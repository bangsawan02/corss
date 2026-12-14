FROM node:22-bookworm-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates git curl \
    && rm -rf /var/lib/apt/lists/*

RUN npm install -g @opencode/cli \
    && opencode --version

RUN useradd -m -s /bin/bash opencode
USER opencode
WORKDIR /workspace

ENTRYPOINT ["opencode"]
