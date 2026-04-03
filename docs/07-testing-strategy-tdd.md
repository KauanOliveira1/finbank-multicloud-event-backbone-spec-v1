# 07-testing-strategy-tdd.md

**Versão:** v1.0  
**Propósito:** formalizar a estratégia de testes e o papel do TDD como especificação operacional.  
**Relevância:** documento matriz de qualidade e construção.

## 1. Tese central

Neste projeto, testes não validam apenas código.  
Eles validam a interpretação da especificação.

## 2. Níveis obrigatórios

```mermaid
flowchart TB
    A[Domain Unit Tests]
    B[API Tests]
    C[Contract Presence Tests]
    D[Scenario Fixture Tests]
    E[Operational Evolution]

    A --> B --> C
    B --> D
    C --> E
```

## 3. Hipóteses mínimas a provar

- transação inválida falha;
- particionamento por conta é estável;
- duplicate registry detecta repetição;
- ordering state aceita sequência esperada;
- ordering state adia sequência futura;
- replay job inválido falha;
- API expõe rotas mínimas;
- contratos existem;
- cenários sintéticos existem.

## 4. Regra de aceitação

Nenhuma feature relevante entra como pronta sem:
- happy path;
- sad path;
- contrato ou artefato equivalente;
- evidência observável.
