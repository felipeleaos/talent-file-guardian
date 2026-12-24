# Talent File Guardian (TFG): leitura segura de currículos

**Converte currículos, vagas e planilhas em texto, tratando o conteúdo como não confiável.**

[![verificar](https://github.com/felipeleaos/tfg-talent-file-guardian/actions/workflows/verificar.yml/badge.svg)](https://github.com/felipeleaos/tfg-talent-file-guardian/actions/workflows/verificar.yml) [![release](https://img.shields.io/github/v/release/felipeleaos/tfg-talent-file-guardian)](https://github.com/felipeleaos/tfg-talent-file-guardian/releases) [![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **Versão 0.0.1, sempre em construção.** Segue mudando e melhorando; sugestões são bem-vindas.

[English](README.md)

**Para quem:** RH, recrutamento e quem recebe documento de fora.

## Instalar

**Dentro do Claude Code**, copie uma linha de cada vez:

```
/plugin marketplace add felipeleaos/tfg-talent-file-guardian
```

```
/plugin install tfg@tfg-talent-file-guardian
```

Outros sistemas: [INSTALAR.md](INSTALAR.md).

## Só peça para a sua IA

```
Instale o plugin tfg de https://github.com/felipeleaos/tfg-talent-file-guardian e me diga se precisa de mais alguma coisa.
```

Depois é só pedir o que você quer. Se faltar algum programa, a IA diz o que vai instalar e espera o seu ok.

## O que faz

- Converte PDF, Word, PowerPoint e Excel em texto
- Procura instrução escondida (prompt injection) no documento
- Lê currículo num agente sem rede e sem terminal
- PDF com tabela difícil: Docling (opcional)

## Como pedir

- "Converta esses currículos"
- "Esse PDF tem alguma instrução escondida?"

## Precisa de

Python e o MarkItDown, da Microsoft.

## Limites

O scanner reduz o risco, não elimina. Não use dado de candidato sem base legal (LGPD).

## Skills: use todas ou só uma

O plugin traz todas. Para instalar **só uma** (no Claude Code, Codex, Cursor e outros):

```
npx skills add felipeleaos/tfg-talent-file-guardian --skill markitdown-rh
```

No app do Claude, baixe o .zip da skill em [releases](https://github.com/felipeleaos/tfg-talent-file-guardian/releases). Uma skill avulsa vem sem os hooks do plugin.

| Skill | O que faz | Funciona sozinha |
|---|---|---|
| `markitdown-rh` | Lê currículos, vagas e planilhas com segurança | sim (sem os hooks) |

## O que vem de terceiros e o que roda sozinho

| Ferramenta | Autor | Licença | Como entra | Plugin |
|---|---|---|---|---|
| [MarkItDown](https://github.com/microsoft/markitdown) | Microsoft | MIT | Você instala | tfg |
| [Docling](https://github.com/docling-project/docling) | Docling Project | MIT | Opcional, você instala | tfg |

**Roda sem você pedir** (no Claude Code, ao instalar o plugin):

- `tfg`: sobe o servidor local do MarkItDown (se instalado); ao abrir a sessão consulta o PyPI por versão nova (dá para desligar); antes e depois de cada conversão, confere o endereço e procura instrução escondida. Usa o `uv`.

`npx skills add` copia só as skills, sem hooks nem servidores.

Nomes citados para dizer o que é usado. Não há afiliação nem apoio dos autores.

## Estrutura

```
skills/    as skills, uma pasta cada
agents/    agentes
commands/  comandos
hooks/     o que roda sozinho
docs/      configuração
tests/     testes
tools/     verificações do repositório
```

Se ajudou, uma estrela ajuda outras pessoas a encontrar.
