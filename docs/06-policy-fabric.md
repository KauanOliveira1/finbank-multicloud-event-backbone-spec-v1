# 06-policy-fabric.md

**Versão:** v1.0  
**Propósito:** descrever o tecido de políticas aplicável a replay, acesso operacional e ações sensíveis.  
**Relevância:** guia para segurança, plataforma e arquitetura.

## 1. Separação obrigatória

- semântica do domínio;
- decisão operacional;
- autorização;
- política de consumo.

Essas dimensões não devem ser colapsadas numa única camada.

## 2. Políticas do MVP

1. somente perfis autorizados podem abrir replay job;
2. replay em stream crítico exige motivo explícito;
3. operadores podem consultar estado;
4. apenas automações de runtime podem registrar duplicate markers em massa;
5. trilhas de decisão devem permanecer consultáveis.

## 3. Engines previstas

- OPA/Rego para autorização contextual;
- Cedar para exemplo de política declarativa centrada em principal/recurso/ação.
