# 18-mvp-scope-and-slices.md

**Versão:** v1.0  
**Propósito:** definir o recorte final do MVP com slices end-to-end pequenos e demonstráveis.

## Dentro do escopo
- transaction intake
- event processing
- ordering control
- duplicate handling
- replay jobs
- health surface
- synthetic scenarios

## Fora do escopo
- integração real com broker gerenciado
- autenticação enterprise completa
- dashboards prontos
- replicação real entre provedores
- decisão de risco de negócio

## Slices end-to-end

### Slice 1 — Transaction Intake
Receber transação, validar e devolver perfil operacional.

### Slice 2 — Event Processing
Receber evento e classificá-lo entre accepted, deferred_out_of_order e duplicate.

### Slice 3 — Replay
Abrir replay job válido e rejeitar ranges inválidos.

### Slice 4 — Observability Surface
Expor health e ordering state para inspeção e testes.

### Slice 5 — Scenario Runner
Executar fixtures sintéticas representando os principais modos operacionais.
