# Write and update JEM notes

## Choose the owning note

| Place           | What it owns                                                                                                                      |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `services/`     | How a service is meant to run, what's confirmed about its current state, and how to operate it.                                   |
| `domains/`      | Shared infrastructure, how it fits together, and the rules services rely on.                                                      |
| `principles.md` | Long-lived rules agents must follow across the setup. If a rule came from a choice worth explaining, link to its decision record. |
| `attention.md`  | Open checks and decisions that need follow-up.                                                                                    |
| `decisions/`    | Lasting choices, why they were made, and when to revisit them or what replaced them.                                              |
| `incidents/`    | Recognisable symptoms, what was confirmed, what fixed the problem, and how to prevent it recurring.                               |
| `ledger/`       | Brief, dated records of substantive changes and their outcomes.                                                                   |

Before creating a note, search existing notes and dated history for an owner. Give each detailed fact one home and link to it elsewhere. Add or update a route in [index.md](index.md) if a fresh reader would otherwise miss an owning note. Use paths relative to the index for its routes. Link incidents from the notes where readers would look for the symptoms. Keep project internals in the project's own docs and link to them when relevant.

## Record evidence

Use a small YAML block at the top of service and domain notes. List affected hosts under `applies_to` and non-secret verification sources under `authority`. Include `verified_from` when the evidence came from a different host or several hosts. Omit fields you cannot fill in.

```yaml
---
applies_to: [mini-pc]
authority:
  - host: mini-pc
    path: /srv/dashboard/compose.yaml
verified_from: [laptop]
---
```

Record the date, source and result of each important check next to the claim it supports. A note-wide verification date does not verify every claim. In decisions and incidents, record or link to the evidence needed to understand the choice or reproduce the diagnosis.

Keep reusable lessons separate from dated observations. Keep or link the smallest non-secret record needed to check a lesson: the conditions, what was tried, and the observed result. If new evidence overturns a lesson, mark it superseded and link the replacement guidance. Keep the original observation intact.

## Record changes, open checks and failed fixes

- **Ledger:** In one or two sentences, record what changed, what it affected and what the checks showed. For an upgrade, name the deployed version and the result of the check. Say what remains unverified and why. Record the old and new values when the difference matters for troubleshooting, rollback or handover. Include the execution host only if it helps with one of those. Link to the detail and leave routine steps and failed attempts out of the ledger.
- **Open checks:** Create `attention.md` when there is something to follow up. Record the next action, who or what can verify it, and when to check if known. Link to the detailed evidence. Close resolved checks and record their outcomes in the ledger.
- **Pitfalls and failed fixes:** In the relevant service or domain note, say when a recurring pitfall applies and what to do instead. If someone is likely to retry a failed fix, record what was tried, the result that ruled it out for that symptom, and what change in conditions would justify a retry, if any. Link to an incident if the diagnosis needs more detail. Create a decision or incident only if its reasoning or diagnosis will help with future work.

## Retire or replace a service

Mark the service retired. Say when the old setup stopped being authoritative if known, and link to a confirmed replacement if there is one. Search notes for old names and links to the retired note. Fix references that still present it as current. Close obsolete checks and transfer those that still apply to the note that now owns them. Keep dated history. From the index, confirm that a fresh reader can find the replacement, any remaining checks and the verification source.
