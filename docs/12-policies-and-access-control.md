# 12-policies-and-access-control.md

## Papéis

- `operator`
- `sre`
- `platform-admin`
- `auditor`
- `automation`

## Regras mínimas

1. `operator` pode consultar health e ordering state.
2. `sre` pode abrir replay job.
3. `platform-admin` pode abrir replay job em stream crítico.
4. `auditor` pode consultar evidências e logs, mas não alterar estado.
5. `automation` pode registrar markers e executar replay programado.

## SoD mínimo

Quem aprova replay crítico não deve ser o mesmo ator que o executa manualmente sem trilha.
