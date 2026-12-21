# Kazi's Agents Army - Multi-Framework Implementations

This folder contains implementation scaffolds that map the same 10-agent operating model to multiple AI frameworks.

## Implemented Targets
- Python adapters: LangChain, LangGraph, LlamaIndex, OpenAI Agents SDK, Anthropic SDK, AutoGen, CrewAI, Haystack, Semantic Kernel
- TypeScript adapter: Vercel AI SDK
- Ecosystem runner: unified launcher for adapter orchestration

## Shared Core
`core/agents_army_core` provides:
- Agent registry (10 agents)
- Mission schema
- Keyword-based mission router

## Run
- Python adapter: `python runner.py` inside any framework folder
- Ecosystem sweep: `python ecosystem/ecosystem_runner.py`
- Vercel AI adapter: `npm run dev` in `vercel_ai`
