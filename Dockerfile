FROM ghcr.io/anomalyco/opencode:2.4.4

RUN apk add --no-cache git ca-certificates

WORKDIR /workspace

ENTRYPOINT ["opencode"]
