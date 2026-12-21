# AI SDK/Framework Research (For Kazi's Agents Army Replication)

Date: 2026-03-20

## 1) LangChain
How it works:
- High-level framework to compose LLM apps from models, prompts, tools, memory, retrievers, and agent loops.
- Best for fast assembly of tool-calling and RAG chains.

Official docs:
- https://docs.langchain.com/oss/python/langchain/overview

## 2) LangGraph
How it works:
- Low-level orchestration/runtime for long-running, stateful agents.
- Uses graph/state-machine execution with durability, checkpoints, and human-in-the-loop controls.

Official docs:
- https://docs.langchain.com/oss/python/langgraph/overview

## 3) LlamaIndex
How it works:
- Data-centric framework for ingestion, indexing, retrieval, query engines, and agent-over-data patterns.
- Strong connector ecosystem and retrieval abstractions.

Official docs:
- https://docs.llamaindex.ai/en/stable/

## 4) OpenAI (Agents + API)
How it works:
- Provider SDK and agent SDK models focused on tool use, session/state, and realtime/streaming options.
- Suitable when building directly on OpenAI platform primitives.

Official docs:
- https://openai.github.io/openai-agents-python/
- https://platform.openai.com/docs/guides/agents

## 5) Anthropic
How it works:
- Claude API supports tool use/function calling, long-context workflows, and MCP-related agent/tool integrations.
- Strong fit for policy-heavy assistant systems and structured tool orchestration.

Official docs:
- https://docs.anthropic.com/en/docs/agents-and-tools

## 6) AutoGen
How it works:
- Multi-agent framework with explicit agent roles, messaging patterns, and coordination loops.
- Good for collaborative multi-agent workflows.

Official docs:
- https://microsoft.github.io/autogen/stable/

## 7) CrewAI
How it works:
- Role-based multi-agent teams (agents + tasks + crews + process strategy).
- Emphasizes team orchestration and delegated task execution.

Official docs:
- https://docs.crewai.com/

## 8) Haystack
How it works:
- Pipeline-oriented framework for search/RAG/NLP components (retrievers, rankers, generators, evaluators).
- Strong for document-centric production pipelines.

Official docs:
- https://docs.haystack.deepset.ai/docs/intro

## 9) Semantic Kernel
How it works:
- Microsoft orchestration layer around plugins/functions, planners, and enterprise integration patterns.
- Geared toward structured enterprise copilots and plugin ecosystems.

Official docs:
- https://learn.microsoft.com/semantic-kernel/overview/

## 10) Vercel AI SDK
How it works:
- TypeScript toolkit for AI apps/agents with unified model APIs and streaming UI patterns.
- Core building blocks include text generation, structured outputs, tool calling, and provider adapters.

Official docs:
- https://ai-sdk.dev/docs/introduction

## 11) Ecosystem Layer
How it works:
- A meta-layer that normalizes mission schema, agent routing, and evaluation/deployment logic across all frameworks.
- In this repo, the ecosystem role is implemented by shared core + adapter-specific runners.

## Practical mapping for Kazi's Agents Army
- Common across all frameworks: mission schema -> routing -> execution adapter -> verification.
- Main differences: orchestration primitives (graph vs pipeline vs agent loop), memory model, tool integration API, and deployment runtime.
