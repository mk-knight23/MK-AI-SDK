# MK AI SDK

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
