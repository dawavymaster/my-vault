---
title: "Checklist design"
tags: [research, claude-campaign, track-f, verification, checklist]
date: 2026-10-25
---
# Checklist design

Related: [Track F index](INDEX.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Import and orientation sanity checks](32%20Import%20and%20orientation%20sanity%20checks.md) · [Reference study protocol](31%20Reference%20study%20protocol.md)

## Purpose

To write checklists that get used and catch errors, rather than long lists that get ticked from memory.

## Mechanism

From summaries of Atul Gawande's *The Checklist Manifesto* (secondary):
- **Two types.** DO-CONFIRM: do the work from skill, then pause and confirm the critical items. READ-DO: read each step and do it, for procedures where order matters or under stress.
- **Pause points.** Defined moments when the list is run (surgery's "before incision").
- **Killer items.** Include only the steps that are dangerous to skip and still get skipped. Rare or obvious items stay off.
- **Short.** Often cited as about five to nine items per pause point. The WHO surgical list had 19 items across three pause points.
- **Tested and revised** in real use.

Claude Code adds the AI angle: if an instruction keeps being skipped despite being written down, the instruction file is probably too long. Make the step deterministic (a hook or script) where possible.

## Application to SMASH

| Checklist | Type | Pause point |
| --- | --- | --- |
| [Reference study protocol](31%20Reference%20study%20protocol.md) | READ-DO | Before any beat sheet |
| [Import and orientation sanity checks](32%20Import%20and%20orientation%20sanity%20checks.md) | READ-DO | After every FBX import |
| [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) | DO-CONFIRM | Before telling the owner it is ready |
| Kickoff + pre-mortem | DO-CONFIRM | Before building |

Rules: every item cites the failure it prevents. Ticks point to files. Prune items that never fail after about five uses. Promote any item that is skipped twice into a script default (poka-yoke).

## Failure checklist

- [ ] My checklist has 30 items.
- [ ] It mixes trivial and critical items.
- [ ] It has no defined pause point.
- [ ] An item that is repeatedly skipped is still only text.

## Sources

- [secondary] Checklist Manifesto summaries, e.g. https://www.stevegrossi.com/on/the-checklist-manifesto and https://www.shortform.com/blog/types-of-checklists/. Read via search summaries. The book was not read.
- [official] Claude Code best practices (pruning CLAUDE.md, hooks for must-happen actions), https://code.claude.com/docs/en/best-practices. Read.

## Evidence limits

The item counts are second-hand. The book itself was not consulted.

## Next exercise

Time a run of the pre-ship checklist on a real delivery. If it takes over five minutes or has never-failing items, prune it.
