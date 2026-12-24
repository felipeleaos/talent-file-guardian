# Como instalar o Talent File Guardian (TFG)

Antes, veja [o que vem de terceiros e o que roda sozinho](README.pt-BR.md).

## Claude Code

```
/plugin marketplace add felipeleaos/tfg-talent-file-guardian
```

```
/plugin install tfg@tfg-talent-file-guardian
```

Pelo terminal: `claude plugin marketplace add felipeleaos/tfg-talent-file-guardian` e `claude plugin install tfg@tfg-talent-file-guardian`.
Atualizar: `claude plugin marketplace update tfg-talent-file-guardian` e `claude plugin update tfg@tfg-talent-file-guardian`.

## Claude no site, app e Cowork

**Customize > Plugins > Add marketplace**, cole `https://github.com/felipeleaos/tfg-talent-file-guardian` e instale.
Uma skill só: baixe o .zip na página de [releases](https://github.com/felipeleaos/tfg-talent-file-guardian/releases) e envie em
**Plugins > Add > Upload plugin** ou **Customize > Skills > Upload a skill**. Precisa de execução de código ligada.
Skills que usam programas do seu computador pedem Claude Code ou Cowork.

## OpenAI Codex

```
codex plugin marketplace add felipeleaos/tfg-talent-file-guardian
codex plugin add tfg@tfg-talent-file-guardian
```

## Gemini CLI, Cursor, GitHub Copilot e outros

```
npx skills add felipeleaos/tfg-talent-file-guardian -a gemini-cli -a cursor -a github-copilot
```

Sem Node: copie a pasta de cada skill para `~/.agents/skills/` (Gemini CLI e Codex), `~/.claude/skills/` (Claude)
ou `~/.copilot/skills/` (Copilot).

Skills: markitdown-rh.

## O que foi testado

Claude Code e Codex CLI, a partir de pasta local. Site e app do Claude, Gemini CLI, Cursor e Copilot seguem a
documentação e não foram executados.
