# assumptions/README.md

Assunções explícitas:
- broker oferece partições e retenção;
- replay por offset é suportado ou emulado;
- `account_id` é chave suficiente para ordering do recorte MVP;
- consumo downstream é idempotente ou está sendo evoluído para isso.
