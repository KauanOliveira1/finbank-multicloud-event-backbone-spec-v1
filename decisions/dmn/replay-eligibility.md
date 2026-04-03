# replay-eligibility

Objetivo: definir se um replay pode ser aberto sem aprovação adicional.

## Regras mínimas
- `operator` -> não autorizado
- `sre` -> autorizado para streams não críticos
- `platform-admin` -> autorizado para streams críticos
- sem `reason_code` -> negar
