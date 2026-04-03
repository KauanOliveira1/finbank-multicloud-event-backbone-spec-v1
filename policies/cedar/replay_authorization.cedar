permit (
  principal in [Role::"sre", Role::"platform-admin"],
  action == Action::"open_replay_job",
  resource
)
when { context.reason_code != "" };
