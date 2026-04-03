# 10-decision-models.md

## 1. Decisão: Transaction Publish Profile

Entradas:
- source_cloud
- target_domains_count
- cross_cloud
- criticality
- account_id

Saídas:
- compression_enabled
- timeout_ms
- batch_window_ms
- partition_bucket

Regra-base:
- cross_cloud = true → compressão habilitada;
- criticalidade alta → timeout mais baixo e previsível;
- partition bucket sempre derivado de `account_id`.

## 2. Decisão: Replay Eligibility

Entradas:
- requester_role
- stream_criticality
- reason_code
- maintenance_window

Saídas:
- allowed
- approval_required
- execution_mode
