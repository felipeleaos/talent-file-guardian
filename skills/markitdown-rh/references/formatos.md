# Formatos e desempenho

- PDF: texto nativo converte bem. PDF escaneado volta vazio sem erro; o convert.py emite PDF_PROVAVELMENTE_ESCANEADO. Faca OCR local antes (por exemplo OCRmyPDF com Tesseract) e depois converta.
- DOCX, PPTX: notas do apresentador, comentarios e alt text podem conter instrucoes; o scanner varre o arquivo original.
- XLSX: planilhas muito grandes consomem muita memoria no MarkItDown; divida em abas ou exporte para CSV antes.
- Audio: nao use o conversor do MarkItDown com dados de candidatos, porque pode enviar a gravacao a um servico externo. Use a transcricao local e converta o .txt.
- OCR por LLM e Azure Document Intelligence: desligados por padrao (envio para a nuvem). Confirme que as variaveis MARKITDOWN_DOCINTEL_ENDPOINT e MARKITDOWN_CU_ENDPOINT nao estao definidas.
- Lote: o convert.py usa uma unica instancia do conversor, cache por hash do arquivo mais versao do MarkItDown, e limite de 60 mil caracteres por documento lido.
- Windows: defina PYTHONUTF8=1 (ja configurado no MCP e no convert.py).
