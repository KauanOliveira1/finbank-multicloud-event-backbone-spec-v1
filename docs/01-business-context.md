# 01-business-context.md

**Versão:** v1.0  
**Propósito:** consolidar a visão de negócio, objetivos, riscos e valor esperado do backbone de eventos multi-cloud.  
**Relevância:** documento-base para framing executivo, discovery técnico e alinhamento operacional.  
**Personas:** CTO, CIO, Head of Platform, Head of Payments, Risk Director, Enterprise Architect, SRE Lead, Security Lead.

---

## 1. Resumo executivo

O produto sintético **FinBank Multi-Cloud Event Backbone** representa um recorte crítico da modernização bancária: transações e decisões operacionais precisam atravessar fronteiras de cloud sem perder consistência temporal, capacidade de recuperação e auditabilidade.

A essência do negócio é:

- transações financeiras são fatos críticos e precisam atravessar domínios com baixo atraso previsível;
- análises de risco e projeções analíticas não podem assumir entrega perfeita;
- falhas cross-cloud não são exceções, mas parte do desenho normal;
- replays e deduplicação são capacidades de negócio-operação, não "gambiarras de suporte";
- a empresa precisa reduzir lock-in sem abrir mão de observabilidade e resiliência.

---

## 2. Problemas que a solução ataca

### 2.1 Latência composta entre clouds
Cada hop adicional aumenta tempo de resposta, aciona timeouts e eleva risco de decisões tardias.

### 2.2 Recuperação incompleta pós-incidente
Muitos times focam em sobreviver ao outage, mas não em recompor eventos perdidos e alinhar estados depois.

### 2.3 Eventos fora de ordem
Risco, analytics e core podem receber eventos em ordens diferentes, produzindo inconsistência operacional e regulatória.

### 2.4 Duplicatas inevitáveis
Retries, replay e falhas intermitentes geram duplicatas; o problema real é tratá-las sem efeitos colaterais.

### 2.5 Baixa explicabilidade operacional
Sem trilhas explícitas, o time não prova por que um evento foi aceito, adiado, reprocessado ou descartado.

---

## 3. Tese de valor

1. **O backbone é produto crítico** — precisa de ownership, contratos e SLO.
2. **Resiliência inclui recuperação** — replay e recomposição fazem parte do design.
3. **Ordering é local ao domínio correto** — por conta, por stream ou por entidade de consistência.
4. **Idempotência é obrigatória** — não opcional.
5. **Observabilidade precisa narrar causalidade** — não só CPU e memória.

---

## 4. Objetivos do MVP

- receber evento de transação e devolver configuração operacional de publicação;
- registrar estado de ordering por conta;
- diferenciar evento aceito, fora de ordem e duplicado;
- abrir job de replay para recuperação pós-falha;
- expor superfície HTTP mínima que permita testes e evolução orientada por contrato;
- publicar cenários sintéticos representando happy path, outage/replay, reorder e duplicate.
