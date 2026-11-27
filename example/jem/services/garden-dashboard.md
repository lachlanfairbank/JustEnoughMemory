---
applies_to: [potting-shed]
authority:
  - host: potting-shed
    path: /srv/garden-dashboard/compose.yaml
verified_from: [potting-shed, workbench]
---

# Garden dashboard

Shows the latest soil moisture readings. The Docker Compose deployment is on `potting-shed` (see [`hosts.md`](../domains/hosts.md)). Access is intended for the home network only; see [`0001-local-only.md`](../decisions/0001-local-only.md).

## Access and recovery

**2026-09-11 — Access after the move:** The dashboard showed current readings on a phone over home Wi-Fi while `workbench` was asleep. Mobile-data access is unverified; the check used home Wi-Fi only. Automatic recovery after a host reboot is also unverified; the host was not rebooted during the check. See the reboot check in [`attention.md`](../attention.md#dashboard-after-reboot).

### When to retry a dashboard restart

- **Host asleep.** If the dashboard runs on a sleeping `workbench`, do not retry a remote restart. The earlier restart attempt could not reach the host. Wake the host and check access first.
- **Host reachable.** If the dashboard fails after the move and `potting-shed` is reachable, the earlier failure does not rule out a restart. Check the container first. A restart is reasonable if the container is running but fails its local health check. Verify access after the restart.

See the [11 September incident](../incidents/2026-09-11-dashboard-unreachable-during-laptop-sleep.md) for the earlier attempt and what restored access. The second case is a troubleshooting example, not a recorded outage.

## Refresh interval

**2026-09-12 — Configuration:** The Compose file on `potting-shed` set a 60-second interval. Once a minute is enough for watering decisions.

**2026-09-12 — Browser:** On `workbench`, successive refresh requests were 60 seconds apart while the dashboard tab was open and in the foreground. Background refresh is unverified; the check did not cover it.
