package finbank.replay

default allow := false

allow if {
  input.action == "open_replay_job"
  input.role == "sre"
  input.stream_criticality != "critical"
  input.reason_code != ""
}

allow if {
  input.action == "open_replay_job"
  input.role == "platform-admin"
  input.reason_code != ""
}
