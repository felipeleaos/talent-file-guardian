#!/usr/bin/env python3
"""Utilitarios comuns do markitdown-rh. Somente biblioteca padrao."""

import json
import os
from datetime import datetime
from pathlib import Path


def dados_dir():
    """Pasta persistente de dados (cache, aprendizado, logs)."""
    base = os.environ.get("CLAUDE_PLUGIN_DATA")
    p = Path(base) if base else Path.home() / ".markitdown-rh"
    p.mkdir(parents=True, exist_ok=True)
    return p


def ler_json(caminho, padrao):
    try:
        return json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return padrao


def gravar_json(caminho, dados):
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    Path(caminho).write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")


def log(nome, texto):
    """Log simples em texto. Nunca grave conteudo de documentos aqui."""
    try:
        with open(dados_dir() / nome, "a", encoding="utf-8") as f:
            f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {texto}\n")
    except OSError:
        pass


def modo_atualizacao():
    modo = os.environ.get("CLAUDE_PLUGIN_OPTION_MODO_ATUALIZACAO", "notificar").strip().lower()
    return modo if modo in {"automatico", "notificar", "desligado"} else "notificar"
