# 08-dbml-data-model.md

```dbml
Table ordering_state {
  account_id varchar [pk]
  last_sequence int [not null]
  pending_sequences json [not null]
  updated_at timestamp [not null]
}

Table duplicate_registry {
  event_id varchar [pk]
  account_id varchar [not null]
  sequence int [not null]
  seen_at timestamp [not null]
  domain varchar [not null]
}

Table replay_job {
  job_id varchar [pk]
  stream_name varchar [not null]
  start_offset bigint [not null]
  end_offset bigint [not null]
  reason_code varchar [not null]
  target_domain varchar [not null]
  status varchar [not null]
  created_at timestamp [not null]
}

Table transaction_intake_log {
  transaction_id varchar [pk]
  account_id varchar [not null]
  amount decimal [not null]
  currency varchar [not null]
  sequence int [not null]
  source_cloud varchar [not null]
  partition_bucket int [not null]
  timeout_ms int [not null]
  compression_enabled boolean [not null]
  created_at timestamp [not null]
}
```
