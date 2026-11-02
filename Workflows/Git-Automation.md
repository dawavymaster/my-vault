---
title: Git Automation
created: 2026-11-02
tags:
  - workflow
  - git
type: system
status: active
---

# Git Automation

## TL;DR
- After a new Luau script or fix passes [[Validation-Loop]], run `git add .` + `git commit -m '[Action]: [desc]'`.
- Commit before updating State notes; one commit per script or fix; mark `(unverified)` if validation was skipped.

> [!important] Rule
> Immediately after writing a new Luau script or fixing a bug, and after verifying it compiles, you must automatically execute `git add .` and `git commit -m '[Action]: [Brief description]'` in the terminal to snapshot the progress.

## 1. Order
```mermaid
flowchart LR
  A[Write / fix Luau] --> B[Validation-Loop passes] --> C[git add . + git commit] --> D[Update State notes]
  B -->|fails| E[Fix loop; no commit]
```
1. **Only commit verified code.** No commit while [[Validation-Loop]] is failing. If validation was *skipped* (tools missing), commit anyway, with `(unverified)` at the end of the message.
2. Commit **before** updating the State notes. State edits go into the next snapshot.
3. One commit per script or fix. Don't batch unrelated changes.

## 2. Message Format
```
[Action]: [Brief description]
```
| Action | Use for |
|---|---|
| `Add` | New script or module |
| `Fix` | Bug fix (add the ID: `Fix: B-004 tier unlock ignored Scrap cost`) |
| `Update` | Change to an existing script's behaviour |
| `Refactor` | Same behaviour, new structure |

- The description is ≤ 60 characters, written as a command, with no trailing period.
- Add the attribution trailer as a second `-m` when required by the session.
- Command: `git add . && git commit -m 'Add: CrewService invite handling'`

## 3. Safety
- Before the first commit, `git status` must show a repo. **Never** run `git init` without asking the user.
- `.gitignore` must exclude `sourcemap.json`, `globalTypes.d.luau`, `.obsidian/workspace*.json` and other tools' folders before any `git add .`.
- **Never** `push`, `--force`, `reset --hard`, `--amend` or `--no-verify` without asking the user. This workflow only makes local commits.
- If a commit fails (hooks, nothing to commit), log it in [[Error-Resolution-Log]]. Don't retry with bypass flags.

---

## Related
- [[Validation-Loop]] · [[Bug-Tracker]] · [[Memory-Compaction]]

## LihFolk References
- [[Git and Source Control for Roblox]]
- [[Code Pipeline - Rojo Git and CI]]
