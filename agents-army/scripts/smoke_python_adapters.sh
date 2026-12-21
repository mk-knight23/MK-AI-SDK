#!/usr/bin/env bash
set -euo pipefail

BASE="$(cd "$(dirname "$0")/.." && pwd)/implementations"
MISSION="orchestrate secure build and deployment"

adapters=(
  langchain
  langgraph
  llamaindex
  openai_agents
  anthropic
  autogen
  crewai
  haystack
  semantic_kernel
)

for a in "${adapters[@]}"; do
  echo "=== smoke:$a ==="
  python3 "$BASE/$a/runner.py" --mission "$MISSION" >/tmp/kazi_${a}.log 2>&1 || {
    cat /tmp/kazi_${a}.log
    exit 1
  }
  sed -n '1,8p' /tmp/kazi_${a}.log
  if ! grep -Eq "verification|Verification" /tmp/kazi_${a}.log; then
    echo "Missing verification output for $a"
    exit 1
  fi
done

echo "All python adapter smoke checks passed."
