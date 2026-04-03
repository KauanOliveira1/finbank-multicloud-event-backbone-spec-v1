# 05-data-and-analytics.md

**Versão:** v1.0  
**Propósito:** definir a trilha de dados e os produtos operacionais mínimos do backbone.  
**Relevância:** guia para data engineering, observability e analytics engineering.

## 1. Camadas

### OLTP / Operational State
- ordering state
- duplicate registry
- replay jobs
- transaction intake logs

### Bronze
- raw event envelopes
- replay execution logs
- duplicate detection records

### Silver
- normalized events por domínio
- ordered stream views por conta
- replay success/failure records

### Gold
- lag por cloud path
- duplicate rate por domínio
- replay recovery lead time
- out-of-order incidence por conta/faixa

## 2. Produtos analíticos mínimos

1. `gold.backbone_latency_by_path`
2. `gold.event_duplicate_rate`
3. `gold.ordering_recovery_per_account`
4. `gold.replay_jobs_effectiveness`

## 3. Regra de modelagem

Persistir fatos operacionais e sinais suficientes para derivar métricas.
Não esconder incidentes, reorder ou duplicates sob agregados que destruam causalidade.
