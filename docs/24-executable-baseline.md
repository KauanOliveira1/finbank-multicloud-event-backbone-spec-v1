# 24-executable-baseline.md

**Versão:** v1.0  
**Propósito:** explicar como a especificação se torna baseline executável.

## 1. Por que existe uma baseline executável

A baseline existe para transformar decisões arquiteturais em artefatos mecanicamente verificáveis:
1. contratos HTTP;
2. contratos de evento;
3. testes unitários;
4. testes de superfície;
5. cenários sintéticos;
6. API stub.

## 2. Modelo de maturidade

### Stage A — Truth by documents
Escopo, semântica e arquitetura explícitos.

### Stage B — Truth by contracts
OpenAPI e AsyncAPI definem superfícies mínimas.

### Stage C — Truth by tests
Unidades de domínio e presença de artefatos validam a coerência mínima.

### Stage D — Truth by runnable baseline
FastAPI, runner e fixtures permitem execução local e evolução com agentes.

## 3. Artefatos executáveis presentes

- `apps/api/app/main.py`
- `api/openapi.yaml`
- `events/asyncapi.yaml`
- `tests/executable`
- `apps/api/tests`
- `synthetic/scenarios`
- `apps/simulator/runner.py`

## 4. Limite explícito

Esta baseline não prova throughput real nem garantias reais de broker multi-cloud.  
Ela prova coerência arquitetural, direção operacional e evolução orientada por especificação.
