# runtime/README.md

O runtime desta baseline é propositalmente mínimo:
- FastAPI como stub HTTP;
- memória local como estado de ordering e duplicatas;
- runner sintético para fixtures;
- contratos e testes como superfícies canônicas.

A evolução esperada é substituir:
- armazenamento em memória por store persistente;
- replay stub por orchestration real;
- surface HTTP por integração com broker e observability stack.
