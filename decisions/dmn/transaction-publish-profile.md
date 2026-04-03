# transaction-publish-profile

Objetivo: determinar perfil operacional de publicação.

## Regras mínimas
- cross-cloud = true -> `compression_enabled = true`
- criticality = high -> `timeout_ms = 250`
- criticality = normal -> `timeout_ms = 400`
- `batch_window_ms = 25`
- `partition_bucket = stable_hash(account_id) mod 16`
