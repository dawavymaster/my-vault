---
title: Task Backlog
created: 2026-11-02
tags:
  - state
  - agent
  - tasks
type: state
status: active
---

# Task Backlog

A queue of agent work: requested, in progress, blocked, and done.
- Governed by [[Agent-Core-Directives]].
- The item being worked on is mirrored in [[Active-Working-Memory]]; failures link to [[Error-Resolution-Log]].

---

## In Progress
<!-- At most 1 item. It must match "Active task" in Active-Working-Memory -->
- —

## Queued
<!-- Highest priority first -->
- [ ] `T-021` 2026-11-02: Bring ProgressionService persistence up to [[DataStore-Protocol]] (session lock, backoff) (Maid.luau done in T-035) · priority: high · suggested

## Blocked
- —

## Done
<!-- Newest first. Keep only the last 5 here; older items go to the Archive file (SOP-5) -->
- [x] `T-044` 2026-11-03: Token diet: `CLAUDE.md` 13.5 KB → 5.3 KB; §8, §10–16, §26 moved to [[Workflow-Rules]] (29 links retargeted); startup = Current State only; Done trimmed to 5, `T-001`–`T-041` → `Archive/Task-Backlog-Done.md`
- [x] `T-039` 2026-11-02: Rokit 1.2.0 (user ran self-install) + rojo 7.7.1, luau-lsp 1.70.1, selene 0.32.0, wally 0.3.2 in `rokit.toml`; Jest 3.10.0 via `wally install`; `selene.toml`; first [[Validation-Loop]] run: 41 strict type errors fixed, sourcemap/types/lint all pass; Jest suite not run yet (Studio closed)
- [x] `T-017` 2026-11-02: `src/server/Services/ProgressionService.luau`, `src/client/Controllers/CrewController.luau` + `Runtime.server.luau` / `Runtime.client.luau`; old Scripts removed; DI deps for tests; specs + `tests/mocks/FakeDataStore.luau`; gamepad toggle added; not run (no tooling/Studio)
- [x] `T-043` 2026-11-02: [[Decisions/ADR-001-Unit-Test-Framework]] accepted; `wally.toml`, `tests/JestRunner.luau`, `tests/jest.config.luau`; DevPackages → `ServerStorage.DevPackages`; [[Tech-Stack]] + [[TDD-Standards]] updated
- [x] `T-042` 2026-11-02: `tests/shared/*.spec.luau` (EconomyManager, Maid, ErrorCodes, Logger, Remotes) + `tests/mocks/FakePlayer.luau`; `tests` → `ServerStorage.Tests` in `default.project.json`; not run (Jest-Lua not approved, no Studio)

## Archive
- Older Done items (`T-001`–`T-041`): `Archive/Task-Backlog-Done.md` (append-only; never read it, [[CLAUDE#9. Archive]])

---

## Standard Operating Procedure

### SOP-1. Item format
```
- [ ] `T-###` YYYY-MM-DD: <imperative summary> · priority: high|med|low · files: [[Note]], path · notes
```
| Rule | Detail |
|---|---|
| ID | Sequential `T-###`; never reuse a number. The next ID is the highest existing number + 1 (find it with Grep `T-\d+`) |
| Status | Given by the section the item sits in, not by a field |
| Links | Wikilinks for notes; plain paths for code under `src/` ([[CLAUDE]]) |
| Blocked items | Add `· blocked-by: <question or E-###>` |

### SOP-2. When to update
| Trigger | Action |
|---|---|
| The user gives a new request | Add it to **Queued**, or straight to **In Progress** if work starts now |
| Work starts | Move the item to **In Progress**; update [[Active-Working-Memory#Current State]] |
| A multi-step task is found to need extra steps | Add the steps as indented child items (`  - [ ] …`) under the parent |
| A command finishes a step | Tick the child item. **Don't** log every command; that belongs in [[Active-Working-Memory]] |
| A command fails and the item can't continue | Move it to **Blocked** with `blocked-by: E-###` from [[Error-Resolution-Log]] |
| An error is resolved | Move the item back to **Queued** or **In Progress** |
| The task finishes and has been checked ([[Agent-Core-Directives#7. Verification]]) | Tick it, add the date and a one-line outcome with links to what was produced, move it to the top of **Done** |
| The user cancels | Delete the item from **Queued**; if it was in progress, log `cancelled` in **Done** |

### SOP-3. Rules
1. **One item in progress at a time.** It must match [[Active-Working-Memory]].
2. Make each change as a small edit inside its section ([[Token-Optimization#5. Edit Economy]]).
3. Only the user sets priority. The agent may suggest one but never reorders the user's items without saying so.
4. Don't add items the user didn't ask for. Suggested follow-ups go in **Queued** tagged `· suggested`, and the user is told in one line.
5. Every **Done** item must link to its outputs, so the backlog doubles as an index of past work.

### SOP-4. Session start
0. Not read at startup ([[CLAUDE#6. Session Start]]); read this note only when picking or closing a task.
1. Read **In Progress** and **Blocked** only ([[Context-Management-Rules#1. Context Budget]]).
2. For each blocked item, check whether the reason still applies (e.g. the linked [[Error-Resolution-Log]] entry is now resolved).

### SOP-5. Housekeeping
- When **Done** has more than 5 items, append the oldest to `Archive/Task-Backlog-Done.md` under a new `## Archived YYYY-MM-DD` heading, using `>>` (never read the file), keeping their IDs and links.
- If links in items break after a rename, fix them per [[Agent-Core-Directives#5. Link Integrity]].

---

## Related
- [[Agent-Core-Directives]]: [[Agent-Core-Directives#1. Priority Order|priority order]], [[Agent-Core-Directives#7. Verification|verification]]
- [[Active-Working-Memory]] · [[Error-Resolution-Log]]
- [[Context-Management-Rules]] · [[Token-Optimization]]
