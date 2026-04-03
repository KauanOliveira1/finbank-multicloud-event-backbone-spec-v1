# AGENTS.md

## 1. Identidade do repositório

Projeto: FinBank Multi-Cloud Event Backbone  
Tipo: especificação técnica executável com API stub, contratos, cenários sintéticos e TDD-first  
Objetivo: provar, de forma verificável, que um backbone event-driven multi-cloud pode ser construído com disciplina de latência, resiliência, ordenação, deduplicação e observabilidade.

Este repositório não é um playground de prompts.  
Ele deve ser tratado como uma linha de produção de artefatos verificáveis.

## 2. Regra de ouro

Nada é considerado verdadeiro neste sistema sem evidência verificável.

Documentos explicam.  
Contratos delimitam.  
Arquitetura organiza.  
Testes provam.  
Operação confirma.

## 3. Princípios obrigatórios

### 3.1 TDD-first
Toda mudança relevante começa por:
- hipótese;
- happy path;
- sad path;
- evidência observável;
- impacto em contrato;
- impacto em replay, ordering, duplicate handling ou observability.

### 3.2 Contratos antes de implementação
Todo comportamento relevante deve respeitar:
- `api/openapi.yaml`
- `events/asyncapi.yaml`
- decision docs
- policies
- cenários sintéticos

### 3.3 Multi-cloud não é detalhe de infraestrutura
Toda mudança deve declarar:
- qual hop cross-cloud está envolvido;
- qual impacto de latência existe;
- como timeout, batching e compressão são tratados;
- como replay e recuperação funcionam;
- como ordering e duplicates são mitigados.

### 3.4 Event backbone é produto crítico
O backbone deve ser tratado como produto interno com:
- SLO;
- observabilidade;
- runbooks;
- ownership;
- critérios de replay;
- evidência auditável.

### 3.5 Fatos primeiro, interpretação depois
Persistir fatos operacionais e trilhas mínimas.
Não transformar score derivado ou inferência operacional em verdade canônica do OLTP sem justificativa explícita.

### 3.6 Falha é cenário primário
A arquitetura deve ser desenhada assumindo:
- timeout;
- atraso cross-cloud;
- falha parcial;
- reorder;
- duplicate;
- replay;
- recuperação pós-incidente.
