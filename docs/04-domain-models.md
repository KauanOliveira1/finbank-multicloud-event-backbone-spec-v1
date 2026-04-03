# 04-domain-models.md

**Versão:** v1.0  
**Propósito:** definir o núcleo conceitual do domínio.  
**Relevância:** usado por arquitetura, backend, QA e modelagem de contratos.  
**Personas:** Software Architect, Backend Engineer, QA Lead.

## 1. Entidades principais

### TransactionIntent
Representa a intenção validada de publicar uma transação.

Campos mínimos:
- `transaction_id`
- `account_id`
- `amount`
- `currency`
- `source_cloud`
- `target_domains`
- `sequence`

### EventProcessingResult
Representa a decisão operacional sobre um evento.

Campos mínimos:
- `event_id`
- `account_id`
- `sequence`
- `status`
- `reason`
- `ordering_state_version`

### OrderingState
Representa a progressão sequencial por conta.

Campos mínimos:
- `account_id`
- `last_sequence`
- `pending_sequences`

### ReplayJob
Representa solicitação controlada de recuperação.

Campos mínimos:
- `job_id`
- `stream_name`
- `start_offset`
- `end_offset`
- `reason_code`
- `target_domain`
- `status`

## 2. Value Objects

- `PartitionProfile`
- `LatencyProfile`
- `IdempotencyMarker`
- `ReasonCode`
- `CloudPath`

## 3. Invariantes

- sequência deve ser inteira positiva;
- valor monetário deve ser positivo;
- replay range não pode ser invertido;
- duplicate marker deve ser estável por `event_id`.
