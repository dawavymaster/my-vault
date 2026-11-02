---
title: Milestone Retro
created: 2026-11-02
type: system
status: active
tags:
  - workflow
  - state
  - retro
---

# Milestone Retro

## TL;DR
- Close a milestone only when its backlog is done, tests are green and no open errors remain.
- Write `Retros/Retro-<Milestone>-<date>.md`: shipped, worked, hurt, lessons (→ System update or ADR), carry-over.

Protocol to close a phase when a major feature set is completed. Triggered by the user ("run milestone retro") or proposed by the agent when every backlog item of a milestone is done; the agent asks before starting ([[System/Engineering-Rules#24. Milestone Retro]]).

## 1. Trigger Check
- All tasks tagged with the milestone in [[State/Task-Backlog]] are **Done** or explicitly deferred.
- Tests pass and validation is green ([[Workflows/Validation-Loop]], [[Testing/TDD-Standards]]).
- No `🔴 open` entries in [[State/Error-Resolution-Log]] tied to the milestone.
If any fail, list them and stop.

## 2. Summarize Architectural Lessons
Create `Retros/Retro-<Milestone>-<YYYY-MM-DD>.md` (frontmatter `type: reference`, `status: finished`, tags `retro`) with:
1. **Shipped:** features and modules delivered (paths).
2. **What worked:** patterns worth keeping.
3. **What hurt:** bugs ([[QA/Bug-Tracker]] entries), performance misses ([[System/Performance-Budgets]]), standard violations.
4. **Architectural lessons:** each one becomes either an update to a `System/` standard or a new ADR ([[Decisions/ADR-Template]]).
5. **Carry-over:** deferred tasks moved to the next phase.
Add the retro to [[System/Master-Index]] and a one-line summary to [[State/Long-Term-Memory]].

## 3. Archive Old Backlog Items
1. Move **Done** items from [[State/Task-Backlog]] into `Archive/Backlog-<Milestone>-<YYYY-MM-DD>.md` (frontmatter `status: finished`), written in one Write; never read `/Archive` afterwards ([[CLAUDE#9. Archive]]).
2. Notes for the finished phase that are now `deprecated`/`finished` are moved to `/Archive` only with the user's confirmation, after updating every wikilink that points to them ([[CLAUDE#4. Markdown & Documentation]]).
3. Remove archived files' rows from [[System/Master-Index]].
4. Run the link checker: `node System/tools/checklinks.js .`

## 4. Reset Active Working State
1. Run [[Workflows/Memory-Compaction]] on [[State/Active-Working-Memory]].
2. Clear **Current State** and set it to: `Phase: <next milestone> · Status: planning`.
3. In [[State/Task-Backlog]]: keep **Blocked** and carry-over items, clear **Done**, add the next milestone header.
4. Close resolved entries in [[State/Error-Resolution-Log]]; keep **Known Patterns**.

## 5. Report
One short summary to the user: retro file path, number of items archived, lessons turned into ADRs/standard updates, next phase name.

## Related
- [[Workflows/Memory-Compaction]] · [[State/Long-Term-Memory]]

## LihFolk References
- [[Live Incident Response and Post-Mortems]]
- [[Lessons Learned Index]]
- [[Roadmaps Milestones and Scope Control]]
