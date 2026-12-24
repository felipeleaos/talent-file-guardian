#!/usr/bin/env python3
"""Conversao em lote com cache, varredura de injection e limite de contexto.

Uso: convert.py ARQUIVO_OU_PASTA
Saida: Markdown em <pasta de trabalho>/_md (ou pasta temporaria se nao houver escrita).
Imprime so um resumo JSON, para nao encher o contexto do Claude.
Funciona com o pacote Python 'markitdown' ou, na falta dele, com o comando 'markitdown'.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from scan_injection import filtrar, varrer_arquivo, varrer_texto  # noqa: E402
from mrh_common import ler_json, gravar_json  # noqa: E402

EXTS = {".pdf", ".docx", ".pptx", ".xlsx", ".xls", ".csv", ".html", ".txt", ".msg"}
LIMITE = int(os.environ.get("MARKITDOWN_RH_LIMITE", "60000"))


def conversor():
    """Devolve (funcao_converter, versao). Prefere o pacote; usa a CLI como alternativa."""
    try:
        from markitdown import MarkItDown

        try:
            from markitdown import __version__ as versao
        except ImportError:
            versao = "desconhecida"
        md = MarkItDown(enable_plugins=False)
        conv = getattr(md, "convert_local", md.convert)
        return (lambda p: conv(str(p)).markdown or ""), versao
    except ImportError:
        exe = shutil.which("markitdown")
        if not exe:
            sys.exit(
                'markitdown nao encontrado. Instale com: uv tool install "markitdown[all]" '
                '(PC) ou pip install "markitdown[all]" (nuvem).'
            )
        versao = subprocess.run([exe, "--version"], capture_output=True, text=True).stdout.strip().split()[-1]

        def via_cli(p):
            r = subprocess.run([exe, str(p)], capture_output=True, timeout=300, env={**os.environ, "PYTHONUTF8": "1"})
            if r.returncode != 0:
                raise RuntimeError(r.stderr.decode("utf-8", "ignore")[:300])
            return r.stdout.decode("utf-8", "ignore")

        return via_cli, versao


def pasta_saida(raiz):
    for tentativa in (raiz / "_md", Path(tempfile.gettempdir()) / "markitdown-rh_md"):
        try:
            tentativa.mkdir(parents=True, exist_ok=True)
            return tentativa
        except OSError:
            continue
    sys.exit("Sem permissao para gravar saida.")


def main(alvo):
    alvo = Path(alvo).resolve()
    raiz_cfg = os.environ.get("CLAUDE_PLUGIN_OPTION_PASTA_TRABALHO")
    raiz = Path(raiz_cfg).resolve() if raiz_cfg else (alvo.parent if alvo.is_file() else alvo)
    alvo.relative_to(raiz)  # erro se estiver fora da pasta de trabalho
    converter, versao = conversor()
    saida = pasta_saida(raiz)
    cache_path = saida / ".cache.json"
    cache = ler_json(cache_path, {})
    arquivos = (
        [alvo]
        if alvo.is_file()
        else sorted(p for p in alvo.rglob("*") if p.suffix.lower() in EXTS and "_md" not in p.parts)
    )
    resumo = []
    for arq in arquivos:
        sha = hashlib.sha256(arq.read_bytes()).hexdigest()
        chave = f"{sha}:{versao}"
        destino = saida / (arq.stem + ".md")
        if cache.get(chave) and destino.exists():
            resumo.append({"arquivo": arq.name, "status": "cache"})
            continue
        try:
            texto = converter(arq)
        except Exception as e:  # noqa: BLE001
            resumo.append({"arquivo": arq.name, "status": "erro", "detalhe": str(e)[:200]})
            continue
        alertas = varrer_arquivo(arq) + filtrar(varrer_texto(texto))
        if arq.suffix.lower() == ".pdf" and len(texto.strip()) < 50:
            alertas.append({"codigo": "PDF_PROVAVELMENTE_ESCANEADO"})
        codigos = sorted({a["codigo"] for a in alertas})
        cab = (
            f'<<<DOCUMENTO_NAO_CONFIAVEL fonte="{arq.name}" sha256="{sha}" markitdown="{versao}" '
            f'data="{datetime.now():%Y-%m-%d %H:%M}" alertas="{",".join(codigos) or "nenhum"}">>>\n'
        )
        destino.write_text(cab + texto + "\n>>>FIM\n", encoding="utf-8")
        cache[chave] = destino.name
        resumo.append(
            {
                "arquivo": arq.name,
                "saida": str(destino),
                "caracteres": len(texto),
                "acima_do_limite": len(texto) > LIMITE,
                "alertas": codigos,
            }
        )
    gravar_json(cache_path, cache)
    print(json.dumps(resumo, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
