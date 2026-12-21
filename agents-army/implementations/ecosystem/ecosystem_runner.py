"""Unified launcher for all framework adapters."""

from importlib import import_module
from pathlib import Path
import argparse
import sys

sys.path.append(str(Path(__file__).resolve().parents[2]))

FRAMEWORK_MODULES = {
    "langchain": "implementations.langchain.runner",
    "langgraph": "implementations.langgraph.runner",
    "llamaindex": "implementations.llamaindex.runner",
    "openai": "implementations.openai_agents.runner",
    "anthropic": "implementations.anthropic.runner",
    "autogen": "implementations.autogen.runner",
    "crewai": "implementations.crewai.runner",
    "haystack": "implementations.haystack.runner",
    "semantic-kernel": "implementations.semantic_kernel.runner",
}


def run(framework: str) -> None:
    target = FRAMEWORK_MODULES.get(framework)
    if not target:
        raise ValueError(f"Unsupported framework: {framework}")
    mod = import_module(target)
    try:
        mod.demo()
    except TypeError:
        mod.demo("orchestrate build, verify, and deploy")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--framework", choices=list(FRAMEWORK_MODULES), help="Run one framework only")
    args = parser.parse_args()

    if args.framework:
        run(args.framework)
    else:
        for fw in FRAMEWORK_MODULES:
            print(f"=== {fw} ===")
            run(fw)
