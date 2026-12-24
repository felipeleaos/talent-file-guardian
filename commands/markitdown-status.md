---
description: Mostra versao do MarkItDown, modo de atualizacao e resultado do autoteste
disable-model-invocation: true
allowed-tools: Bash(uv run --no-project *check_version.py --status), Bash(uv run --no-project *check_version.py --selftest)
---

Rode `uv run --no-project "${CLAUDE_PLUGIN_ROOT}/skills/markitdown-rh/scripts/check_version.py" --status`
e depois `... --selftest`. Resuma em tres linhas: versao instalada, modo de atualizacao e resultado do autoteste.
