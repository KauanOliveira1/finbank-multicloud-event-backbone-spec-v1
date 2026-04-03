# 11-ontology-and-vocabulary.md

## Termos canônicos

- **Backbone**: malha lógica de transporte e recuperação de eventos.
- **Ordering state**: estado mínimo por entidade de consistência para decidir aceite sequencial.
- **Duplicate**: evento cujo `event_id` já foi observado no domínio corrente.
- **Deferred out of order**: evento futuro aceito semanticamente, mas adiado operacionalmente.
- **Replay**: republicação ou reprocessamento controlado de faixa de eventos persistidos.
- **Cloud path**: caminho operacional entre origem e destino, por exemplo `onprem->aws`, `onprem->azure`.
