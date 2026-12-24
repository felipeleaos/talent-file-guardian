# Atualizacao do MarkItDown

## No Claude Code (PC)
Um hook no inicio da sessao roda `scripts/check_version.py --hook`. Nao ha tarefa agendada do sistema.
- Modo automatico: se existir versao FINAL (sem beta) publicada ha pelo menos 3 dias, atualiza em segundo plano com `uv tool install --reinstall "markitdown[all]==X"`, roda um autoteste (converte uma amostra e confere o scanner) e, se falhar, volta para a versao anterior. O resultado vale na proxima sessao. Log em atualizacao.log na pasta de dados do plugin.
- Modo notificar (padrao): so avisa, com o SHA-256 do wheel.
- Modo desligado: nao faz nada.
Troque o modo nas opcoes do plugin (modo_atualizacao). Atualizacao manual: /markitdown-update.

## No Claude.ai e no Claude Desktop (chat)
A skill roda no ambiente da Anthropic, nao no seu PC. Nao ha como atualizar sozinha: vale a versao disponivel no ambiente. Para mudar a skill, suba um novo zip em Configuracoes, Skills.

## Comandos uteis
- Estado: `python scripts/check_version.py --status`
- Autoteste: `python scripts/check_version.py --selftest`
- Versao instalada: `markitdown --version`
