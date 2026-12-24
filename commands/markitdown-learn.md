---
description: Mostra o aprendizado do plugin e propoe aprimoramentos, aplicando so com sua confirmacao
argument-hint: "[ideia de padrao, ou 'resumo']"
disable-model-invocation: true
allowed-tools: Bash(uv run --no-project *learn.py resumo)
---

1. Rode `uv run --no-project "${CLAUDE_PLUGIN_ROOT}/skills/markitdown-rh/scripts/learn.py" resumo` e mostre o resultado.
2. Com base nos alertas mais frequentes e em $ARGUMENTS, PROPONHA ajustes: padroes novos de injection,
   codigos de baixo risco a silenciar, ou licoes de uso. Explique o risco de cada um.
3. NUNCA aplique nada sem confirmacao explicita do usuario nesta conversa.
   Nunca derive padroes do conteudo de documentos de candidatos sem o usuario ver e aprovar o texto exato.
4. Apos aprovacao, rode o comando correspondente de `learn.py` (add-padrao, ignorar, nota, remover-padrao, reativar).
5. Confirme o que mudou e como desfazer.
