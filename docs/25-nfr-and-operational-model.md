# 25-nfr-and-operational-model.md

## NFRs prioritários

### Latência
- perfil cross-cloud deve ser explícito;
- timeout deve ser calibrado por tipo de fluxo;
- partição por conta deve reduzir embaralhamento desnecessário.

### Disponibilidade e recuperação
- retenção deve permitir replay suficiente;
- eventos não podem ser perdidos silenciosamente;
- recovery lead time deve ser mensurável.

### Integridade temporal
- ordering violations devem ser observáveis;
- duplicates devem ser mensuráveis;
- stale events devem ser distinguíveis.

### Auditabilidade
- replay job precisa de razão;
- processamento precisa expor decisão e motivo;
- mudanças críticas exigem trilha.

## Modelo operacional

- operações consultam health e ordering state;
- SRE abre replay jobs;
- plataforma evolui contratos e runtime;
- arquitetura revisa mudanças em backbone semantics.
