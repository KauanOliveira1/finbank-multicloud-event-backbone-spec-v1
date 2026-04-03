# 20-traceability-matrix.md

| Rule ID | Descrição | Documento | Contrato/Teste |
|---|---|---|---|
| MCB-001 | valor de transação deve ser positivo | 02-functional-spec | test_transaction_amount_must_be_positive |
| MCB-002 | particionamento por conta deve ser estável | 03-technical-architecture | test_partition_bucket_is_stable |
| MCB-003 | duplicate deve ser detectado por event_id | 02-functional-spec | test_duplicate_registry_flags_second_seen_event |
| MCB-004 | sequência futura deve ser adiada | 02-functional-spec | test_future_sequence_is_deferred |
| MCB-005 | replay range inválido falha | 02-functional-spec | test_replay_job_rejects_inverted_range |
| MCB-006 | API expõe rotas mínimas | 09-api-contracts | test_api_surface_contains_core_routes |
| MCB-007 | cenários sintéticos devem existir | 18-mvp-scope-and-slices | test_scenario_fixtures_exist |
