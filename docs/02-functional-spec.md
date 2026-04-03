# 02-functional-spec.md

**Versão:** v1.0  
**Propósito:** detalhar o comportamento funcional do MVP do backbone de eventos multi-cloud.  
**Relevância:** documento de referência funcional para produto técnico, engenharia, QA e arquitetura.  
**Personas:** Product Owner técnico, Architect, Tech Lead, QA Lead, SRE Lead.

---

## 1. Escopo funcional do MVP

O MVP cobre cinco módulos funcionais:

1. **Transaction Intake**
2. **Event Processing**
3. **Ordering Control**
4. **Replay & Recovery**
5. **Operational Observability Surface**

---

## 2. Módulo: Transaction Intake

### Objetivo
Receber pedido de publicação de transação e devolver envelope operacional com partição, timeout, compressão e hints de batching.

### Regras principais
- toda transação deve possuir `transaction_id`, `account_id`, `amount`, `currency` e `sequence`;
- toda transação recebe `partition_key = account_id`;
- toda transação recebe `partition_bucket = hash(account_id) mod N` ou equivalente estável;
- perfis cross-cloud usam compressão habilitada e timeout calibrado;
- transação com valor não positivo é inválida.

---

## 3. Módulo: Event Processing

### Objetivo
Classificar evento recebido como:
- `accepted`
- `deferred_out_of_order`
- `duplicate`

### Regras principais
- `event_id` já visto implica `duplicate`;
- sequência exatamente igual a `last_sequence + 1` implica `accepted`;
- sequência maior que `last_sequence + 1` implica `deferred_out_of_order`;
- sequência menor ou igual a `last_sequence` implica `duplicate_or_stale`.

---

## 4. Módulo: Ordering Control

### Objetivo
Manter estado mínimo por conta para orientar processamento ordenado.

### Estado mínimo
- `account_id`
- `last_sequence`
- `pending_sequences`
- `updated_at`

### Regras principais
- ordering é controlado por conta;
- backlog fora de ordem é permitido e observável;
- replay não deve furar ordering state sem trilha explícita.

---

## 5. Módulo: Replay & Recovery

### Objetivo
Permitir solicitação controlada de replay por janela de offsets ou por período lógico.

### Regras principais
- replay exige `reason_code`;
- replay precisa de domínio-alvo;
- `start_offset` não pode ser negativo;
- `end_offset` deve ser maior ou igual a `start_offset`;
- replay deve produzir trilha observável e status inicial `scheduled`.

---

## 6. Critérios de aceite do MVP

1. API responde rotas mínimas documentadas.
2. Testes unitários e contratuais passam.
3. Cenários sintéticos existem e são legíveis por runner.
4. Duplicata é detectada com base em `event_id`.
5. Reorder é diferenciado de aceite normal.
6. Replay job inválido falha em validação.
