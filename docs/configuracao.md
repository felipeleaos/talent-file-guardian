# Configurar o Talent File Guardian (TFG)

Instalação em cada sistema de IA: [INSTALAR.md](../INSTALAR.md). Precisa do
[MarkItDown](https://github.com/microsoft/markitdown) no computador (`uv tool install "markitdown[all]==0.1.10"`) e, para o servidor local, `uv tool install markitdown-mcp==0.0.1a9`.

## Opções do plugin

- `pasta_trabalho`: única pasta que o plugin lê. Use uma pasta só para o trabalho de RH, de preferência num
  cofre cifrado: currículos são dados pessoais (LGPD).
- `modo_atualizacao`: `notificar` (padrão), `automatico` ou `desligado`.

## Comandos (Claude Code)

- `/markitdown-status`, `/markitdown-learn` (só aplica com a sua confirmação) e `/markitdown-update`.

## Recomendado para triagem de candidatos

No `settings.json` do Claude Code, negue ferramentas de rede nas sessões de triagem:

```json
{ "permissions": { "deny": ["WebFetch", "Bash(curl *)", "Bash(Invoke-WebRequest *)"] } }
```

## Testar

```
python tests/testar.py
```

No chat do Claude, hooks, comandos e o MCP local não rodam: valem a skill e as regras de segurança.
