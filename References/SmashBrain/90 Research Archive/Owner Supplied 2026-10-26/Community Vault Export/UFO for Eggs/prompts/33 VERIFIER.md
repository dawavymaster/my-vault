> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-23
---
# Verifier seat (Opus, READ-ONLY): adversarially checks every hunter finding
Read [[02 COMMON RULES]] and [[03 BUG HUNT]].

For EACH finding in this round's `audits\Bug Hunt R<n> *.md` files:
1. Open the cited file:line and trace the real code path: callers, guards, pcall, early returns, server checks.
2. Try to DISPROVE it. Is there a guard elsewhere? Is the scenario actually reachable? Is it an owner ruling?
3. **Verdict:**
   - CONFIRMED: reachable, with exact evidence
   - PLAUSIBLE: likely, but it needs a Studio replay
   - REJECTED: give the reason and the file:line of the guard
4. For CONFIRMED and PLAUSIBLE findings, give the minimal fix (file:line, what to change) and the test that would catch it.
5. Merge duplicates across hunters.

**Write** `audits\Bug Hunt R<n> Verified.md`: id | area | severity | verdict | evidence | fix | test | owner file.
End with a fix table grouped by file ownership, so the lead can dispatch one fixer per group.

**Report** the counts (CONFIRMED HIGH/MED/LOW, PLAUSIBLE, REJECTED) and the fix groups, in 120 words or fewer.
