# Aprendizado e aprimoramento (supervisionado)

O plugin melhora com o uso, mas SO com a sua aprovacao. Ele nunca aprende sozinho com o conteudo de documentos,
porque um documento malicioso poderia "ensinar" o plugin a ignorar alertas.

## O que pode ser aprendido (arquivos locais e reversiveis)
- Padroes novos de injection que voce viu e aprovou: `learn.py add-padrao "REGEX" --nota "origem"`
- Silenciar alertas de baixo risco que viram ruido: `learn.py ignorar LINK_EXTERNO`
  (so LINK_EXTERNO, PDF_LINK, COMENTARIO_HTML, BLOCO_BASE64, PDF_ANEXO; alertas graves nunca podem ser silenciados)
- Licoes de uso: `learn.py nota "CV de consultoria costuma trazer links de portfolio"`
- Revisao: `learn.py resumo` mostra padroes, silenciados, licoes e os alertas mais frequentes (so codigos, sem nomes de arquivo).

## Como funciona o aprimoramento
O comando /markitdown-learn le o historico de codigos de alerta, propoe ajustes e so aplica depois da sua confirmacao.
Padroes novos sao testados contra textos normais de curriculo e recusados se forem amplos demais.
Para desfazer: `learn.py remover-padrao N` ou `learn.py reativar CODIGO`.
