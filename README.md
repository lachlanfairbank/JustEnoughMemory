# Just Enough Memory - A simple Markdown memory system for agents

Just Enough Memory (JEM) is your entry-level agent memory system built on Markdown. Designed for simplicity, its a self-evolving memory system for vibe-coders, technical hobbyists, and shines when using AI for homelabs or side projects.

Your agent starts at the [JEM index](jem/index.md) and reads only the notes for the service or shared infrastructure it's working on. When it makes a change, it records where the change lives, what it was, and the decisions behind it. The next session can use those notes without reading old chats.

You can edit the notes yourself (its just Markdown after all). You don't need to install a package, run a database or import chat history. You own the memories - everything stays local

[Try the example](#how-it-works-an-example) · [Start your own](#start-your-own) · [Browse the starter index](jem/index.md)


## Start your own

Open the workspace you want to document. Give your agent the link or local path to [`initialise.md`](initialise.md) and say:

> Set up Just Enough Memory in this workspace. Follow `initialise.md`.

The agent asks where to put JEM, which project instruction file to update, and whether to seed notes from your current files. You can give it all three answers in your first message. If you skip seeding, setup copies the starter index and its [writing guide](jem/writing.md), then adds the instruction that points to the index.


## What's recorded

```text
jem/
├── services/            # How each service runs today
├── domains/             # Shared details, such as hosts and networking
├── attention.md         # Open checks and follow-ups
├── principles.md        # Rules to read before planning or making changes
├── decisions/           # Choices, their rationale and when to revisit them
├── incidents/           # Symptoms, diagnosis, fix and prevention
└── ledger/              # Brief dated entries for substantive changes
```

Something not relevant to you? Remove it!
Want t add a different type of memory? Add it to the index!

This system works out of the box, but can be easily tailored to you, your workflow, your projects or your specific needs. Just update the index and your agent does the rest.

## How it works: an example

To get an understanding of the system, I've included an example setup. 
Say you're going away for the weekend and ask:

> Can I check the garden dashboard from my phone while I'm away? What should I test before I leave?

The agent starts at the example's [`index.md`](example/jem/index.md) and answers:

> The dashboard is meant for your home network only. It showed current readings on a phone over home Wi-Fi after the move to the spare mini PC. We didn't test access over mobile data or recovery after a reboot. After the next planned reboot, check that current readings come back on your phone over home Wi-Fi without restarting the dashboard by hand.

The agent finds the recorded test in [`garden-dashboard.md`](example/jem/services/garden-dashboard.md) and the reboot check in [`attention.md`](example/jem/attention.md#dashboard-after-reboot). [`hosts.md`](example/jem/domains/hosts.md) identifies the mini PC. [`0001-local-only.md`](example/jem/decisions/0001-local-only.md) explains why the dashboard stays on the home network. For the date and result of the move, search [`2026-09.md`](example/jem/ledger/2026-09.md).

To choose a host for another service, the agent reads [`principles.md`](example/jem/principles.md) and the host decision in [`0002-unattended-host.md`](example/jem/decisions/0002-unattended-host.md). If the dashboard goes offline when the laptop sleeps, the agent follows the service note's link to [`2026-09-11-dashboard-unreachable-during-laptop-sleep.md`](example/jem/incidents/2026-09-11-dashboard-unreachable-during-laptop-sleep.md).

## Check for drift

If the agent confirms that a note is out of date, it corrects the note, even during a lookup. After a substantive change, it updates the owning note and adds a dated ledger entry. The entry says what the agent checked and what remains unverified. A reusable finding belongs in its owning note even if nothing changed, without a ledger entry for the investigation. The agent keeps no record of a lookup that finds nothing new. The [writing guide](jem/writing.md) defines substantive changes, supersession and follow-up for temporary resources.

For an optional read-only structural check, run `uv run --script skills/jem-maintenance/scripts/jem-check.py example/jem` from this repository. Replace `example/jem` with your notes directory. The first run may download Python dependencies. Alternatively, install PyYAML and markdown-it-py in a Python 3.10+ environment and run the script with Python.

The checker reads UTF-8 Markdown and checks YAML frontmatter syntax, relative Markdown links, GitHub-style heading anchors, [typed relationships](jem/writing.md#record-relationships) and routes from `index.md`. It skips hidden files, external destinations and links outside the notes directory. It does not validate wikilinks, live state or completeness. A full review also compares a bounded inventory with notes and checks for missing relationships by meaning. Exit codes: 0 for no errors, 1 for findings, 2 for invalid arguments or entry paths. Unreachable notes are warnings. Use `--index NAME.md` for a different entry note, `--search-dir DIR` for folders found by search like `ledger`, or `--skip-links NOTE.md` to preserve outgoing links in an archived snapshot. Paths are relative to the notes directory.

99% of the time the agent will keep things up date, but some drift is bound to happen. Personally, I've never had it cause an issue, but just in case I've included a [maintenance skill](skills/jem-maintenance/SKILL.md) to make sure everything is current, and to condense/prune where appropriate.

## Note from the author

I created this system when my agent was attempting the same fix it had already tried three times. I designed it to be token efficient, yet context aware. 
Most agent memory systems around are designed for people who use agents way more in depth than I will ever need. I don't need complex graph systems, and I don't need every session history mined for memories. I just needed my agent to remember my context so I never had to repeat myself again. 

This system works great for a hobbyist. Its lightweight and flexible, works freakishly well for how basic it is, and is very flexible. If you're more serious (like massive codebases, dozens of services, or a professional setting), this is probably not the solution for you. 

Please let me know what changes you made, or suggestions for improvement, I'd love to hear how you are making it work better! 

## Licence

Just Enough Memory is licensed under the [MIT License](LICENSE).
