# 03-technical-architecture.md

**Versão:** v1.0  
**Propósito:** definir a arquitetura técnica, componentes, integrações, runtime e princípios do backbone multi-cloud.  
**Relevância:** guia principal para arquitetura, engenharia, plataforma, dados e segurança.  
**Personas:** Enterprise Architect, Platform Engineering, DevOps, SRE, Security, Tech Leads.

---

## 1. Princípios de arquitetura

1. **Backbone antes de feature downstream** — sem transporte confiável, os demais domínios quebram.
2. **Contratos antes de acoplamento** — OpenAPI e AsyncAPI delimitam superfícies mínimas.
3. **Replay é arquitetura, não remendo**.
4. **Ordering é explícito por entidade de consistência**.
5. **Deduplicação é defense-in-depth**.
6. **Observabilidade precisa ligar causa, decisão e consequência**.
7. **Portabilidade consciente** — evitar dependência irreversível de recurso proprietário quando a capacidade pode ser abstraída.

---

## 2. Topologia lógica

```mermaid
architecture-beta
    group core(database)[On-Prem Core]
    service tx(server)[Transaction Intake API] in core
    service outbox(database)[Outbox / Event Store] in core
    service ordering(database)[Ordering State Store] in core

    group aws(cloud)[AWS Risk Domain]
    service risk(server)[Risk Consumers] in aws
    service dup(server)[Duplicate Guard] in aws

    group azure(cloud)[Azure Analytics Domain]
    service analytics(server)[Analytics Consumers] in azure
    service replay(server)[Replay Orchestrator] in azure

    group ops(cloud)[Shared Platform]
    service broker(queue)[Event Backbone]
    service obs(server)[Observability]
    service policy(server)[Policy / Access]
    service ci(server)[CI/CD]

    tx --> outbox
    outbox --> broker
    broker --> risk
    broker --> analytics
    risk --> obs
    analytics --> obs
    replay --> broker
    ordering --> tx
    dup --> risk
    policy --> replay
    ci --> tx
```

---

## 3. Componentes principais

### 3.1 Transaction Intake API
Recebe fatos, valida invariantes mínimas e calcula perfil operacional de publicação.

### 3.2 Outbox / Event Store
Armazena eventos persistentes para publicação e recuperação.

### 3.3 Event Backbone
Representa o broker lógico. A especificação assume Kafka ou equivalente capaz de particionamento, retenção e replay.

### 3.4 Ordering State Store
Guarda última sequência aceita e backlog pendente por conta.

### 3.5 Duplicate Guard
Registra `event_id` já processados por consumidor ou domínio.

### 3.6 Replay Orchestrator
Agenda reprocessamento controlado, com trilha de auditoria e parâmetros explícitos.

### 3.7 Observability Stack
Expõe métricas, logs estruturados, traces e eventos operacionais de recuperação.

---

## 4. Estratégias centrais

### 4.1 Latência
- compressão habilitada para hops cross-cloud;
- timeout calibrado por perfil;
- batching pequeno e previsível;
- particionamento por `account_id`.

### 4.2 Resiliência
- outbox persistente;
- retries com backoff;
- retenção suficiente para replay;
- replay sistemático pós-incidente.

### 4.3 Ordering
- sequência estritamente crescente no publisher;
- validação por conta no consumer;
- mensagens fora de ordem entram em backlog observável.

### 4.4 Duplicatas
- `event_id` globalmente único;
- registro de vistos;
- handlers idempotentes;
- replay consciente de duplicate semantics.

---

## 5. Decisão de plataforma

A especificação não fixa AWS EventBridge, Azure Event Hubs ou Kafka gerenciado como escolha única. Ela fixa **capacidades**:
- chave de partição;
- retenção e replay;
- garantia suficiente de entrega;
- telemetria;
- DLQ ou equivalente;
- compatibilidade com contratos e observabilidade.
