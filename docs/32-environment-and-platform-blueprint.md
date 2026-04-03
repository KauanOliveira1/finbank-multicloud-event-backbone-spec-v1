# 32-environment-and-platform-blueprint.md

## 1. Ambientes previstos

- local dev
- CI validation
- shared integration
- pre-prod
- prod

## 2. Capacidades mínimas da plataforma

- broker com partições e retenção;
- storage para outbox/event store;
- observabilidade com logs, métricas e traces;
- gestão de segredos;
- execução de replay controlada;
- pipeline CI para validar contratos e testes.

## 3. Mapeamento ilustrativo multi-cloud

### On-prem
- transaction intake
- outbox
- core event source

### AWS
- risk consumers
- duplicate guard opcional por domínio

### Azure
- analytics consumers
- replay coordination
- observability consolidation

## 4. Observability blueprint

Métricas mínimas:
- accepted events
- deferred events
- duplicate events
- replay jobs opened
- replay jobs completed
- recovery lead time
- lag por cloud path
