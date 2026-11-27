# Dashboard unreachable while the laptop slept

- **Symptom:** On 11 September 2026, a phone on home Wi-Fi could not load the dashboard while `workbench` was asleep.
- **Failed attempt:** While `workbench` was asleep, a restart via SSH timed out before the restart command ran.
- **Diagnosis:** The dashboard was running on `workbench`. Waking the laptop restored access from the same phone without restarting the dashboard.
- **Fix:** Moved the dashboard to `potting-shed`. The post-move check in [`garden-dashboard.md`](../services/garden-dashboard.md#access-and-recovery) showed current readings with the laptop asleep.
- **Prevention:** Follow the unattended-service rule in [`principles.md`](../principles.md) when choosing a host.
