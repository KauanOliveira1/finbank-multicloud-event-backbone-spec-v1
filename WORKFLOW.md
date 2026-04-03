# WORKFLOW.md

## 1. Propósito

Este documento define o fluxo padrão de trabalho do repositório.

A intenção é impedir:
- implementação prematura;
- mudança semântica implícita;
- alteração de contrato sem teste;
- automação sem governança;
- decisão multi-cloud sem explicitar trade-offs.

## 2. Fluxo macro

```text
[Ideia / incidente / necessidade]
   ↓
[Contexto de negócio]
   ↓
[Semântica do domínio]
   ↓
[Fluxo funcional]
   ↓
[Arquitetura / contratos]
   ↓
[TDD]
   ↓
[Implementação stub]
   ↓
[Integração]
   ↓
[Observabilidade / operação]
   ↓
[Replay / recuperação]
   ↓
[Release / demo / evolução]
```

## 3. Workflow padrão por mudança

### 3.1 Classificação
Classificar a mudança como:
- latência;
- resiliência;
- ordering;
- duplicate handling;
- replay;
- observabilidade;
- segurança;
- contrato;
- implementação;
- dado analítico.

### 3.2 Leitura obrigatória
Ler, conforme aplicável:
- `README.md`
- `AGENTS.md`
- `docs/03-technical-architecture.md`
- `docs/07-testing-strategy-tdd.md`
- `docs/25-nfr-and-operational-model.md`
- contratos e testes afetados

### 3.3 Pré-código
Antes de escrever código:
- identificar bounded context;
- identificar regra;
- identificar impacto cross-cloud;
- identificar como provar a mudança.

### 3.4 Ordem padrão
1. atualizar docs;
2. atualizar contratos;
3. atualizar testes;
4. atualizar stub/runtime;
5. executar testes;
6. revisar cenários sintéticos;
7. registrar impacto operacional.

## 4. Gatilho de atenção máxima

Toda mudança em:
- replay;
- ordering state;
- idempotency;
- event envelope;
- retention/recovery;
- cross-cloud timeout;
- observability critical path

exige revisão explícita de arquitetura.
