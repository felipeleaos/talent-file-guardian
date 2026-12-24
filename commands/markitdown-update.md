---
description: Verifica e atualiza o MarkItDown com quarentena, autoteste e rollback
argument-hint: "[versao-alvo opcional, ex. 0.1.10]"
disable-model-invocation: true
allowed-tools: Bash(uv run --no-project *check_version.py --status), Bash(uv run --no-project *check_version.py --selftest)
---

1. Rode `uv run --no-project "${CLAUDE_PLUGIN_ROOT}/skills/markitdown-rh/scripts/check_version.py" --status` e mostre o resultado.
2. Mostre o log recente de `atualizacao.log` (pasta de dados do plugin) se existir.
3. Se houver versao elegivel (final, publicada ha 3 dias ou mais), mostre as notas em
   https://github.com/microsoft/markitdown/releases e PECA CONFIRMACAO antes de qualquer mudanca.
4. Com confirmacao, rode (versao alvo = $ARGUMENTS, ou a elegivel): 
   `uv run --no-project "${CLAUDE_PLUGIN_ROOT}/skills/markitdown-rh/scripts/check_version.py" --apply <versao>`
   Esse comando instala, roda o autoteste e faz rollback se falhar.
5. Rode o autoteste: `... check_version.py --selftest` e informe o resultado.
6. Peca ao usuario para rodar `/reload-plugins`. Nunca crie tarefa agendada.
