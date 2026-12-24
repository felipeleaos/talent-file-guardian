#!/usr/bin/env python3
"""Hook PreToolUse: o MCP do MarkItDown so pode ler file: dentro da pasta de trabalho.
Bloqueia http, https, data e qualquer caminho fora da pasta (anti SSRF e anti leitura de credenciais)."""

import json
import os
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


def negar(motivo):
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": motivo,
                }
            }
        )
    )
    sys.exit(0)


def main():
    try:
        evento = json.load(sys.stdin)
    except ValueError:
        negar("Entrada do hook invalida; acesso negado por seguranca.")
    uri = str(evento.get("tool_input", {}).get("uri", ""))
    raiz = os.environ.get("CLAUDE_PLUGIN_OPTION_PASTA_TRABALHO", "")
    if not raiz:
        negar("Pasta de trabalho nao configurada no plugin markitdown-rh.")
    u = urlparse(uri)
    if u.scheme != "file":
        negar(
            "markitdown-rh bloqueia URIs do tipo '"
            + (u.scheme or "sem esquema")
            + "'. Use apenas arquivos locais da pasta de trabalho."
        )
    caminho = unquote(u.path)
    if os.name == "nt" and caminho.startswith("/") and len(caminho) > 2 and caminho[2] == ":":
        caminho = caminho[1:]
    try:
        Path(caminho).resolve().relative_to(Path(raiz).resolve())
    except ValueError:
        negar("Arquivo fora da pasta de trabalho permitida: " + raiz)


if __name__ == "__main__":
    main()
