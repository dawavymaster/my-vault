---
title: Error Resolution Log
created: 2026-11-02
tags:
  - state
  - agent
  - errors
type: state
status: active
---

# Error Resolution Log

A permanent record of **command failures, mistakes, and how they were fixed**, so the same problem isn't solved twice.
- Governed by [[Agent-Core-Directives]].
- Entries are referenced from [[Active-Working-Memory]] (latest result) and [[Task-Backlog]] (`blocked-by: E-###`).

---

## Known Patterns
<!-- Recurring problems promoted from entries (see SOP-4). Check here BEFORE debugging -->

| Pattern | Symptom | Fix | Source |
|---|---|---|---|
| Python not on PATH (Windows) | `Python was not found; run without arguments to install from the Microsoft Store` | Use `node -e` for quick calculations | `E-001` |
| Wikilink to a missing note | A rule example such as `[[Wikilinks]]` written as a real link creates a link to a note that doesn't exist | Write examples as inline code: `` `[[Note]]` `` | `E-002` |

---

## Entries
<!-- Newest first -->

### E-002 · 2026-11-02 · Wikilink to a missing note in System notes
- **Command:** Write `CLAUDE.md`, `System/Agent-Core-Directives.md`, `System/Token-Optimization.md`
- **Error:** The text `[[Wikilinks]]` linked to a note that doesn't exist (found by a link-check script: 226 links, 2 flagged)
- **Cause:** The rule's wording was written as a real link instead of as an example
- **Fix:** Replaced it with plain text and inline code in all three notes. The other flagged link, `[[ ]]` in [[Project Template]], is an intentional placeholder
- **Prevention:** Run the link check (`System/tools/checklinks.js`) after writing ([[Agent-Core-Directives#7. Verification]])
- **Status:** ✅ resolved · Task: `T-005`

### E-001 · 2026-11-02 · Python unavailable for number checks
- **Command:** `python -c "…"` (checking XP / upgrade-cost tables in [[GDD/Core-Loop]])
- **Error:** `Python was not found` (exit code 49)
- **Cause:** Only the Microsoft Store stub for Python is installed; Node.js is available
- **Fix:** Re-ran the calculation with `node -e`
- **Prevention:** Default to Node for calculations in this environment
- **Status:** ✅ resolved · Task: `T-003`

---

## Standard Operating Procedure

### SOP-1. What counts as an error
| Log it | Don't log it |
|---|---|
| A command exits non-zero or a tool returns an error | An expected "no matches" from Grep or Glob |
| An Edit fails (snippet not found or not unique) | A permission denied by the user. Adjust and record it in [[Active-Working-Memory]] instead |
| A link turns out to be broken | Typos fixed before any command ran |
| Output is wrong (bad numbers, wrong file changed) | — |
| A rule in [[Agent-Core-Directives]] was broken | — |

### SOP-2. After a failed command
1. **Check Known Patterns first** (Grep this note for the error text). If it's a known pattern, apply the fix and add only `Source: E-###` to [[Active-Working-Memory#Current State]]. No new entry is needed.
2. Otherwise, **add an entry at the top of Entries** using the template in [[#SOP-3. Entry template]] with `Status: 🔴 open`.
3. Put the entry ID in **Last result** in [[Active-Working-Memory]].
4. If the task can't continue, move its [[Task-Backlog]] item to **Blocked** with `blocked-by: E-###`.
5. Find the cause, then retry with a **changed** approach; never repeat the identical command ([[Token-Optimization#7. Anti-Patterns]]).
6. When fixed, fill in **Cause / Fix / Prevention** and set `Status: ✅ resolved`.
7. If it can't be fixed, set `Status: ⚠️ escalated`, tell the user plainly with the error output, and leave the backlog item blocked.

### SOP-3. Entry template
```markdown
### E-### · YYYY-MM-DD · <short title>
- **Command:** <tool + target, one line>
- **Error:** <exact error text, trimmed to the key line>
- **Cause:** <root cause, only if verified; otherwise "unknown">
- **Fix:** <what changed>
- **Prevention:** <rule or habit, linking the relevant System note>
- **Status:** 🔴 open | ✅ resolved | ⚠️ escalated · Task: `T-###`
```
- IDs are sequential `E-###` and never reused.
- Record only causes that were actually verified; never guess ([[Agent-Core-Directives#7. Verification]]).
- Trim error output to the key lines; never paste full logs ([[Token-Optimization#6. Output Economy]]).

### SOP-4. Promoting to Known Patterns
- When the same cause appears **twice**, or a fix is clearly reusable, add a row to **Known Patterns** that points to the source entries.
- If the pattern points to a missing rule, propose that rule for the right System note ([[Agent-Core-Directives]], [[Context-Management-Rules]], or [[Token-Optimization]]) and ask the user before changing it.

### SOP-5. Session start
- Read **Known Patterns** and any `🔴 open` entries only ([[Context-Management-Rules#1. Context Budget]]). Resolved entries are read only when Grep finds a matching error.

---

## Related
- Bridges: [[Loop-Health-Checklist]] · [[Network-and-Technical-Requirements]]
- [[Agent-Core-Directives]]: [[Agent-Core-Directives#5. Link Integrity|link integrity]], [[Agent-Core-Directives#7. Verification|verification]]
- [[Active-Working-Memory]] · [[Task-Backlog]]
- [[Context-Management-Rules]] · [[Token-Optimization]]
