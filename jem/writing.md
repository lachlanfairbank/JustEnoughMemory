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

## Decide what belongs in the ledger

A change is substantive if a future operator needs it to run, diagnose, recover, migrate or retire part of the setup. Consider deployments, access, storage, dependencies, recovery policy, persistent resources and changes to established procedures. Keep cosmetic work, routine checks and development progress in the project. Record undeployed work only if it changes what the next operator must do.

A reusable finding belongs in its owning note, even if nothing changed. Add a ledger entry only for a substantive change or a meaningful verification that closes an open check. Do not log the review itself, routine note maintenance or a second entry for a check already covered by the change.

If a temporary resource or exception survives the session, record its purpose, responsible person or service and removal condition in the owning note. Track removal or reassessment in `attention.md`. If intent is unknown, record what needs confirming rather than inventing an expiry.

## Record relationships

Record a relationship only if it changes a diagnosis, impact assessment, migration or operational decision. Use one labelled Markdown link per line, directly below the note title for a single entity or below the entity's unique heading in a shared note.

```markdown
- Runs on: [Mini PC](../domains/hosts.md#mini-pc)
- Governed by: [Local access](../decisions/0001-local-only.md)
```

| Exact label | Target |
| --- | --- |
| `Runs on:` | Host or execution environment |
| `Depends on:` | Component required for normal operation |
| `Routes through:` | Traffic intermediary |
| `Stores on:` | Persistent storage |
| `Governed by:` | Decision or principle that constrains the source |

Use the most specific label. Use the same name and relative Markdown path for a target from the same location. Link to the file for a single entity or its stable heading anchor in a shared note. Use `#heading` within a note. Keep supporting evidence beside the list under the evidence rules below.

Record each relationship once, from the component that relies on the target. Keep ordinary references as ordinary links. Do not add reverse links, entity IDs or relationship YAML. Avoid repeating unambiguous metadata. Affected hosts alone do not establish where a service runs.

Remove obsolete links. When a dependency changes, check notes that rely on it, including indirect dependants where the change could spread.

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

## Capture reusable knowledge

After an investigation, diagnosis or change, record a finding in its owning note if it would change a future action, diagnosis, decision or verification step. Include the conditions and evidence that make it useful. Skip session summaries, routine steps and facts readily available at the source.

## Check for contradictions

When a fact changes, check notes that link to its owner or rely on the old value, name or assumption. Search for the old wording as well as links. Correct only claims the evidence invalidates. If you cannot verify an affected claim, mark it unverified and record an open check if follow-up is needed. Preserve dated observations. Replace obsolete operational guidance and mark superseded conclusions beside the old evidence with a link or reference to the resolution.

## Record changes, open checks and failed fixes

- **Ledger:** In one or two sentences, record what changed, what it affected and what the checks showed. For an upgrade, name the deployed version and the result of the check. Say what remains unverified and why. Record the old and new values when the difference matters for troubleshooting, rollback or handover. Include the execution host only if it helps with one of those. Link to the detail and leave routine steps and failed attempts out of the ledger.
- **Open checks:** Create `attention.md` when there is something to follow up. Record the next action, who or what can verify it, and when to check if known. Link to the detailed evidence and state what will close the check. Remove resolved checks and apply the ledger rule above.
- **Pitfalls and failed fixes:** In the relevant service or domain note, say when a recurring pitfall applies and what to do instead. If someone is likely to retry a failed fix, record what was tried, the result that ruled it out for that symptom, and what change in conditions would justify a retry, if any. Link to an incident if the diagnosis needs more detail. Create a decision or incident only if its reasoning or diagnosis will help with future work.

## Review coverage

For a full review, compare a bounded inventory of configured services, running and stopped workloads, persistent resources and exceptions with the routes, owning notes and ledger. Check both directions. Investigate gaps that affect operation, access, storage, recovery or retirement. Check indirect dependencies and missing relationships by meaning. A clean structural check cannot find omitted links. Record material gaps or unresolved intent, not a container catalogue. Never infer a change date or purpose from inventory alone.

## Retire or replace a service

Mark the service retired. Say when the old setup stopped being authoritative if known, and link to a confirmed replacement if there is one. Search notes for old names and links to the retired note. Fix references that still present it as current. Close obsolete checks and transfer those that still apply to the note that now owns them. Keep dated history. From the index, confirm that a fresh reader can find the replacement, any remaining checks and the verification source.
