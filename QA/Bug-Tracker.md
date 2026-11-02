---
title: Bug Tracker
created: 2026-11-02
tags:
  - qa
  - bugs
  - luau
type: state
status: active
---

# Bug Tracker

Game-code bugs (Luau, Studio, assets) and how they were fixed, kept so they don't come back. Agent tooling failures go in [[Error-Resolution-Log]] instead.

> [!important] Rule
> Every **critical** Luau bug fix is logged here with its root cause and solution ([[Workflow-Rules#12. QA Logging]]).

## Severity
| Level | Meaning | Must log? |
|---|---|---|
| 🔴 Critical | Data loss, duplication or exploit, a currency or progression error, a crash, a server-wide break | **Yes** |
| 🟠 Major | Feature broken, with a workaround | Yes |
| 🟡 Minor | Cosmetic or small UX problem | Optional |

## Regression Patterns
<!-- One line per lesson that applies more than once; link the bug IDs -->
- —

## Open
- —

## Fixed
<!-- Newest first -->
- —

---

## Entry Template
```
### B-### · 🔴 <short title>
| Field | Value |
|---|---|
| Date | YYYY-MM-DD |
| Status | open / fixed / wontfix |
| Files | `src/...luau:line` |
| Symptom | What the player or tester saw |
| Repro | 1. … 2. … |
| Root cause | The actual defect (not the symptom) |
| Solution | What changed and why it fixes the root cause |
| Regression guard | Check, assert, test or standard that stops it coming back |
| Standard broken | [[Security-Standards]] / [[Memory-Management]] / [[DataStore-Protocol]] / — |
```

## SOP
1. IDs are sequential `B-###` and never reused.
2. New bugs go under **Open**. Once fixed and checked, move them to **Fixed** with every field filled in.
3. If the root cause broke a System standard, link it. If the standard missed the case, add the lesson to that note.
4. A cause that repeats becomes a line under **Regression Patterns**.

---

## Related
- [[Playtest-Checklist]] · [[Error-Resolution-Log]] · [[Task-Backlog]]

## LihFolk References
- [[Lessons Learned Index]]
- [[Live Incident Response and Post-Mortems]]
