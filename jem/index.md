# Just Enough Memory (JEM)

Start here for technical lookups and changes. Read only the notes relevant to the task.

JEM is a historical record. Check live state and intended configuration before relying on claims that can change.

## Retrieval protocol

1. Before planning or making a change, read `principles.md` if it exists. For a routine lookup, read it only if the answer depends on a rule that applies across the setup.
2. Use **Domain routing** for shared infrastructure and **Service routing** for specific applications. Follow both when they apply. If no route fits or the owning note does not answer the question, search the notes for the exact error or config key first, if known. If that does not help, try the service name, old names or symptom wording. Read only matching sections and check whether the evidence applies to the host, version or setup. Start in `decisions/` for rationale and `incidents/` for past diagnoses or failed fixes.
3. Read `attention.md`, if it exists, for planning, handover, a setup review or a linked open check. For history, search `ledger/` by service, symptom or date and read only the matching entries.
4. Before planning a change, check **Estate-wide decisions** and read the relevant decisions linked here or from the notes for the task. Before proposing a fix for a recurring symptom, check the relevant notes and linked incidents for fixes already ruled out. Read incidents that cover a risky procedure before carrying it out.
5. For impact assessments, migrations, retirements and faults that may cross services, follow outgoing relationships and search for incoming links to the affected note or heading. Check names, aliases and ordinary references too. Follow indirect dependencies where the effect could spread. Missing links do not establish independence.
6. Before acting on claims that can change, identify the affected hosts and check the right source: runtime for what is live, authoritative configuration for what is intended. Use service and domain notes for the latest recorded context. If sources conflict, investigate. If you cannot verify a claim, say what is known and what is unverified. When restating a claim, keep its host or scope, evidence and verification limits attached.

Use non-secret sources. Skip credential stores and any locations the owner designates as off-limits. Keep secrets out of JEM.

## Routes

### Domain routing

| Task concerns | Read |
|---|---|
| | |

### Service routing

| Service | Read |
|---|---|
| | |

## Estate-wide decisions

Link only decisions that apply across the setup and could be missed through a domain or service route. Link narrower decisions from their owning notes.

- 

## Maintain JEM as you work

Correct confirmed drift in the note that owns the fact. After a substantive change, update the owning note, add one dated ledger entry and record any open check. Read [writing.md](writing.md) before writing, updating or reviewing notes for maintenance, including when retiring or replacing a service. Capture reusable findings in the owning note without logging the investigation. Track temporary resources until removal or reassessment. Leave no entry for a lookup that finds nothing new.
