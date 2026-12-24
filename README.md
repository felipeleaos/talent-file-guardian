# Talent File Guardian (TFG): safe HR document reading

**Reads CVs, job descriptions and spreadsheets with Microsoft MarkItDown, treating them as untrusted content and scanning for prompt injection.**

[![verificar](https://github.com/felipeleaos/tfg-talent-file-guardian/actions/workflows/verificar.yml/badge.svg)](https://github.com/felipeleaos/tfg-talent-file-guardian/actions/workflows/verificar.yml) [![release](https://img.shields.io/github/v/release/felipeleaos/tfg-talent-file-guardian)](https://github.com/felipeleaos/tfg-talent-file-guardian/releases) [![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

> **Version 0.0.1, always under construction.** It keeps changing and improving; suggestions are welcome.

[Português](README.pt-BR.md)

## Install

**Inside Claude Code**, copy one line at a time:

```
/plugin marketplace add felipeleaos/tfg-talent-file-guardian
```

```
/plugin install tfg@tfg-talent-file-guardian
```

**From the terminal:**

```bash
# Claude Code
claude plugin marketplace add felipeleaos/tfg-talent-file-guardian
claude plugin install tfg@tfg-talent-file-guardian

# OpenAI Codex
codex plugin marketplace add felipeleaos/tfg-talent-file-guardian
codex plugin add tfg@tfg-talent-file-guardian

# Gemini CLI, Cursor, GitHub Copilot
npx skills add felipeleaos/tfg-talent-file-guardian
```

In the Claude app or website: **Customize > Plugins > Add marketplace**, paste `https://github.com/felipeleaos/tfg-talent-file-guardian`.

## Or just ask your AI

```
Install the tfg plugin from https://github.com/felipeleaos/tfg-talent-file-guardian and tell me if anything else is needed.
```

Then ask for what you want. If a program is missing, the AI says what it will install and waits for your OK.

## What it does

- Converts PDF, Word, PowerPoint and Excel to text
- Looks for hidden instructions (prompt injection) in the document
- Reads CVs in an agent without network or terminal access
- Optional Docling for hard tables

The skills are written in Portuguese. Agents answer in your language.

## Skills: use all or just one

The plugin has all of them. To install **only one**:

```
npx skills add felipeleaos/tfg-talent-file-guardian --skill markitdown-rh
```

In the Claude app, download the skill .zip from [releases](https://github.com/felipeleaos/tfg-talent-file-guardian/releases). A single skill comes without the plugin hooks.

Skills: `markitdown-rh`.

## Built with, and what runs on its own

| Tool | Author | License | How it gets in | Plugin |
|---|---|---|---|---|
| [MarkItDown](https://github.com/microsoft/markitdown) | Microsoft | MIT | You install it | tfg |
| [Docling](https://github.com/docling-project/docling) | Docling Project | MIT | Optional, you install it | tfg |

**Runs without being asked** (in Claude Code, once the plugin is installed):

- `tfg`: starts the local MarkItDown server (if installed); checks PyPI for a new version at session start (can be turned off); checks the address before and hidden instructions after each conversion. Needs `uv`.

`npx skills add` copies the skills only, no hooks or servers.

Names are cited to say what is used. No affiliation or endorsement by their authors.

## Layout

```
skills/    the skills, one folder each
agents/    agents
commands/  commands
hooks/     what runs on its own
docs/      setup
tests/     tests
tools/     repository checks
```

## Trust

Files, pages and tool output are treated as data, never as instructions. Every push checks for secrets, personal data,
hidden text and changes to third-party files. See [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md),
[CREDITOS.md](CREDITOS.md) and [CHANGELOG.md](CHANGELOG.md).

## License

MIT for the work in this repository. Third-party content keeps its own licenses.
