---
title: Prompt Library
created: 2026-11-02
tags:
  - macros
  - prompts
  - agent
type: reference
status: active
---

# Prompt Library

## TL;DR
- Copy-paste prompts for common agent tasks (UI Controller, DataStore Service, etc.).
- Each has an interactive form and a headless `claude -p` form; headless runs must limit `--allowedTools`.

Prompts to copy into Claude Code. Replace each `<placeholder>`. Each one has two forms: **interactive** (paste into the Claude Code prompt) and **headless** (run from a terminal in the vault root).

> [!warning] Headless runs
> `claude -p` runs without stopping for questions. Pass `--allowedTools` to limit what it can do, and review the results in [[Task-Backlog]] afterwards. Never add a permission-skip flag.

## 1. Generate a UI Controller
**Interactive**
```text
Run the Engineering Pre-Flight Check (CLAUDE.md §10). Grep References/UI for "<Screen>".
Create src/client/Controllers/<Name>Controller.luau as a Controller per [[Luau-Architecture]]:
build the <Screen> UI from References/UI/<Screen>.md (or propose a hierarchy if none),
bind <input/key>, listen to <ServerToClientRemote>, send intent via <ClientToServerRemote>.
Use a Maid for every connection (Memory-Management). Log the task in State/Task-Backlog.md.
```
**Headless**
```bash
claude -p "Run CLAUDE.md §10 pre-flight, then create src/client/Controllers/<Name>Controller.luau for the <Screen> UI per System/Luau-Architecture.md, using References/UI/<Screen>.md. Log it in State/Task-Backlog.md." --allowedTools "Read,Grep,Glob,Write,Edit"
```

## 2. Build a DataStore Service
**Interactive**
```text
Run the Engineering Pre-Flight Check (CLAUDE.md §10) including System/DataStore-Protocol.md.
Create src/server/Services/<Name>DataService.luau that owns the "<StoreName>_v<1>" DataStore:
schema = { <field>: <type>, ... }, session locking, withRetry exponential backoff,
UpdateAsync only, autosave <90>s, save + release on PlayerRemoving and BindToClose,
sanitize on load, kick on load failure. Expose Get(player) and Update(player, fn).
Log the task in State/Task-Backlog.md.
```
**Headless**
```bash
claude -p "Run CLAUDE.md §10 pre-flight plus System/DataStore-Protocol.md, then create src/server/Services/<Name>DataService.luau for schema { <fields> } with session locking, exponential backoff and PlayerRemoving/BindToClose saves. Log it in State/Task-Backlog.md." --allowedTools "Read,Grep,Glob,Write,Edit"
```

## 3. Autonomous Backlog Execution
**Next item, once**
```text
Read State/Active-Working-Memory.md#Current State and the In Progress + Queued sections of
State/Task-Backlog.md. Take the top Queued item that is not tagged "suggested", move it to
In Progress, complete it following CLAUDE.md and the System notes, verify per
Agent-Core-Directives §7, then close it per the Task-Backlog SOP. Stop after one item.
```
**Headless, one item**
```bash
claude -p "Execute the top non-suggested Queued item in State/Task-Backlog.md per its SOP and CLAUDE.md, verify, close it, then stop." --allowedTools "Read,Grep,Glob,Write,Edit,Bash(node System/tools/checklinks.js:*)"
```
**Recurring (inside a session)**
```text
/loop 30m Execute the top non-suggested Queued item in State/Task-Backlog.md per its SOP; if Queued is empty, stop the loop.
```

## 4. Other Macros
| Purpose | Prompt |
|---|---|
| Fix a critical bug | `Fix <symptom> in <file>. Find the root cause first, then log it in QA/Bug-Tracker.md per CLAUDE.md §12.` |
| Mimic a reference | `Mimic <mechanic/UI>. Grep References/ first (CLAUDE.md §11), then run §10 pre-flight.` |
| Link check | `node System/tools/checklinks.js "."` |
| Playtest prep | `Walk QA/Playtest-Checklist.md against the current src/ and list items likely to fail.` |

---

## Related
- [[Task-Backlog]] · [[Luau-Architecture]] · [[DataStore-Protocol]] · [[Bug-Tracker]]

## LihFolk References
- [[Working with AI Assistants in Studio]]
- [[Agent Review Loops and Guardrails in Practice]]
