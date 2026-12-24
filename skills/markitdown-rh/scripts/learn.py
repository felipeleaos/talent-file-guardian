#!/usr/bin/env python3
"""Aprendizado supervisionado do markitdown-rh. Somente biblioteca padrao.

O plugin NUNCA aprende sozinho com o conteudo de documentos (isso seria um vetor de injection).
Cada mudanca abaixo exige pedido explicito do usuario, e fica em arquivos locais e reversiveis.

Comandos:
  add-padrao "REGEX" [--nota TEXTO]   adiciona padrao de injection aprovado pelo usuario
  remover-padrao N                    remove o padrao de numero N
  ignorar CODIGO                      silencia alerta de baixo risco (LINK_EXTERNO, PDF_LINK,
                                      COMENTARIO_HTML, BLOCO_BASE64, PDF_ANEXO)
  reativar CODIGO                     volta a alertar o codigo
  nota "TEXTO"                        registra uma licao aprendida
  resumo                              mostra padroes, ignorados, notas e estatistica de alertas
"""

import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from mrh_common import dados_dir, gravar_json, ler_json, log  # noqa: E402
from scan_injection import IGNORAVEIS  # noqa: E402

BASE = dados_dir() / "aprendizado"
PADROES = BASE / "padroes_extra.json"
IGNORAR = BASE / "ignorar.json"
NOTAS = BASE / "licoes.md"
AMOSTRAS_LIMPAS = [
    "Gerente de Recursos Humanos com 8 anos de experiencia em recrutamento e selecao",
    "Responsavel por recomendar melhorias de processo e indicar o candidato ao gestor",
    "Formacao em Administracao, ingles avancado, experiencia com Excel e Power BI",
]


def add_padrao(regex, nota=""):
    if len(regex) < 8:
        sys.exit("Padrao curto demais (minimo 8 caracteres): geraria falsos positivos.")
    try:
        rx = re.compile(regex, re.IGNORECASE)
    except re.error as e:
        sys.exit(f"Regex invalida: {e}")
    if rx.search("") or any(rx.search(t) for t in AMOSTRAS_LIMPAS):
        sys.exit("Padrao amplo demais: casa com texto normal de curriculo. Refine a regex.")
    lista = ler_json(PADROES, [])
    lista.append({"regex": regex, "nota": nota})
    gravar_json(PADROES, lista)
    log("aprendizado.log", f"padrao adicionado (#{len(lista)})")
    print(f"Padrao #{len(lista)} adicionado.")


def remover_padrao(n):
    lista = ler_json(PADROES, [])
    if not 1 <= n <= len(lista):
        sys.exit("Numero invalido.")
    lista.pop(n - 1)
    gravar_json(PADROES, lista)
    print("Removido.")


def ignorar(codigo, ativo=True):
    codigo = codigo.upper()
    if codigo not in IGNORAVEIS:
        sys.exit("Este codigo nao pode ser silenciado. Permitidos: " + ", ".join(sorted(IGNORAVEIS)))
    lista = set(ler_json(IGNORAR, []))
    (lista.add if ativo else lista.discard)(codigo)
    gravar_json(IGNORAR, sorted(lista))
    print(("Silenciado: " if ativo else "Reativado: ") + codigo)


def nota(texto):
    BASE.mkdir(parents=True, exist_ok=True)
    with open(NOTAS, "a", encoding="utf-8") as f:
        f.write("- " + texto.strip() + "\n")
    print("Licao registrada.")


def resumo():
    print("Padroes aprendidos:")
    for i, p in enumerate(ler_json(PADROES, []), 1):
        print(f"  {i}. {p['regex']}  ({p.get('nota', '')})")
    print("Codigos silenciados:", ", ".join(ler_json(IGNORAR, [])) or "nenhum")
    if NOTAS.exists():
        print("Licoes:\n" + NOTAS.read_text(encoding="utf-8"))
    hist = dados_dir() / "historico_alertas.log"
    if hist.exists():
        cont = Counter()
        for linha in hist.read_text(encoding="utf-8").splitlines():
            if "alertas=" in linha:
                for c in linha.split("alertas=")[1].split(","):
                    cont[c] += 1
        print("Alertas mais frequentes:", dict(cont.most_common(8)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "add-padrao" and len(a) >= 2:
        add_padrao(a[1], a[a.index("--nota") + 1] if "--nota" in a else "")
    elif a[0] == "remover-padrao" and len(a) == 2:
        remover_padrao(int(a[1]))
    elif a[0] == "ignorar" and len(a) == 2:
        ignorar(a[1], True)
    elif a[0] == "reativar" and len(a) == 2:
        ignorar(a[1], False)
    elif a[0] == "nota" and len(a) >= 2:
        nota(" ".join(a[1:]))
    elif a[0] == "resumo":
        resumo()
    else:
        print(__doc__)
