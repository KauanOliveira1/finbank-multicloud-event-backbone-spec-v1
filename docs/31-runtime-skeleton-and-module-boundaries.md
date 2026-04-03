# 31-runtime-skeleton-and-module-boundaries.md

## 1. Estrutura alvo

```text
finbank-multicloud-event-backbone-spec/
  apps/
    api/
    simulator/
  libs/
    domain/
  api/
  events/
  decisions/
  policies/
  docs/
  synthetic/
  tests/
```

## 2. Boundary rules

### Transaction Intake
Responsável por validar entrada e calcular perfil operacional.

### Event Processing
Responsável por decisão imediata de accepted, deferred ou duplicate.

### Ordering Control
Responsável pelo estado por conta.

### Replay
Responsável por agendamento e rastreabilidade de recuperação.

### Synthetic Scenario Runner
Responsável por verificar a existência e a forma mínima dos cenários.

## 3. Regra de dependência

- API depende do domínio, nunca o contrário;
- testes podem ler contratos e docs, mas runtime não depende de docs;
- políticas e decisões são artefatos de controle, não detalhes invisíveis.
