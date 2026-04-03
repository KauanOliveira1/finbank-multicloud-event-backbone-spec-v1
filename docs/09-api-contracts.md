# 09-api-contracts.md

**Endpoints mínimos:**
- `GET /health`
- `POST /transactions`
- `POST /event-processing`
- `POST /replay-jobs`
- `GET /accounts/{accountId}/ordering-state`

## Semântica principal

### `POST /transactions`
Recebe uma intenção de publicação de transação e devolve perfil operacional recomendado.

### `POST /event-processing`
Classifica evento como aceito, adiado por reorder ou duplicado.

### `POST /replay-jobs`
Agenda replay controlado.

### `GET /accounts/{accountId}/ordering-state`
Expõe estado mínimo de ordering por conta.
