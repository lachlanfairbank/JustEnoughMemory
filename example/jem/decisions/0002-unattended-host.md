# 0002 — Use the mini PC for unattended services

**Status:** Accepted  
**Date:** 2026-09-11

Use `potting-shed`, the spare mini PC in [`hosts.md`](../domains/hosts.md), for services that need to be available unattended. The outage in [`2026-09-11-dashboard-unreachable-during-laptop-sleep.md`](../incidents/2026-09-11-dashboard-unreachable-during-laptop-sleep.md) showed that leaving a service on `workbench` made it depend on the laptop staying awake. The mini PC can stay on without a user session. Revisit this choice if the mini PC can no longer stay on when needed.
