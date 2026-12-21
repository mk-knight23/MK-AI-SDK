# Project Brain: AI-SDK-ANTHROPIC

## Purpose

Claude-centered secure agent runtime with policy-first design.

## Current State

- Mission-to-agent routing through the shared Agents Army registry.
- FastAPI service with `GET /health` and `POST /run`.
- CLI runner for local mission smoke checks.
- Anthropic client initialization path with graceful dependency handling.
- Dockerfile, GitHub Actions CI, pytest contract tests, and repository metadata.

## Upgrade Direction

- Connect routed missions to Claude Messages API calls.
- Add safety policy templates and refusal/audit logging.
- Add evaluation traces for cost, latency, and policy compliance.

## Quality Bar

- Keep the repository runnable from a fresh clone.
- Keep generated caches and local secrets out of git.
- Keep README, skill matrix, tests, and CI aligned with actual behavior.
