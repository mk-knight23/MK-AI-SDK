# MK AI SDK

| Project | Start here |
| --- | --- |
| [SDK core](core/) | Agent registry, skills and mission routing |
| [Agents Army](agents-army/) | Agent profiles, framework adapters and platform guides |
| [AI assistants](assistants/) | Antigravity, Cursor, Copilot and OpenCode bundles |
| [Command Center](command-center/) | Telegram control, worker and web dashboard |
| [Claw](claw/) | Research catalogue and dataset validation |
| [Repo Evolution](repo-evolution/) | Repository analysis and transformation pipeline |

Run each project from its own folder. The Python adapters in Agents Army use symbolic links to the root SDK core and Anthropic and LangChain entry points. Enable Git symlinks on Windows. Use the root SDK Docker build instructions for those providers.

[Migration record](MIGRATION.md) · [Project site](https://mk-knight23.github.io/MK-AI-SDK/)

## Provider adapters


Two Python adapters share the [mission planner and agent registry](core/agents_army_core/).

| Adapter | Function |
| --- | --- |
| [Anthropic](anthropic/) | Routes a mission and initializes the Claude client |
| [LangChain](langchain/) | Routes a mission and formats a prompt |

## Local setup

Use Python 3.12. Select either adapter from the repository root. Keep the adapters in separate processes because both expose an app module.

```sh
python -m venv .venv
. .venv/bin/activate
cd langchain
python -m pip install -r requirements.txt
python -m pytest
python runner.py --mission "review a deployment"
python -m uvicorn api:app
```

For Anthropic, use `cd anthropic` instead and set `ANTHROPIC_API_KEY` in your environment. The client initialization check does not generate a model response. Both services expose GET /health and POST /run.

Build containers from the repository root using `docker build -f langchain/Dockerfile .` or `docker build -f anthropic/Dockerfile .`. Pass credentials only at runtime.
