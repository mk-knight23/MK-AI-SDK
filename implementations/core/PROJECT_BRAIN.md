# Project Brain: core

## Purpose
Define a framework-agnostic contract for Kazi's Agents Army that all adapters share.

## Core Mechanism
- Canonical 10-agent registry and invoke keywords.
- Mission request schema.
- Deterministic routing to primary and support agents.

## Current State
- Implemented in `agents_army_core` package.
- Used by all Python framework adapters.

## Production Plan
- Add weighted routing based on historical quality and cost.
- Add policy profiles (strict, balanced, speed-first).
- Add telemetry hooks for routing decisions.

## Risks
- Static keyword routing can underfit complex prompts.
- Needs eval-driven tuning against real workloads.
