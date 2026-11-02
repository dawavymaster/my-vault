> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-23
---
# BUG HUNT protocol (lead): run rounds until the game is clean, then the owner playtests

Owner goal (2026-10-23): "run subagents to fill seats until they can't find any more bugs... make no mistakes."

## A round
1. **Hunt (parallel, read-only).** Run 5 hunters from `32 BUG HUNTER.md`, one per area, plus 1 Studio QA sweep from `10 INTEGRATOR.md` (console errors plus scripted play) when the lock is free.
   - A. Run state machine: board → meter → launch → extraction → escape → guardian → return → carry → place
   - B. Data and money: saves, session lock, receipts, gifts, products, passes, PolicyService, limited stock
   - C. Client UI: HUD, windows, nil indexing, connection leaks, layout and scale (U6), tutorial flow
   - D. Plots, pets, hatch, pen, index, rebirth, fuse, sell, the 6 plots and multiplayer
   - E. Events, retention, social, feedback, notifications, analytics, leaderboards, the wheel, offline
2. **Verify (one Opus seat, `33 VERIFIER.md`).**
   - Every finding gets a CONFIRMED, PLAUSIBLE or REJECTED verdict, backed by code evidence: file:line plus the exact failing scenario.
   - Hunters never fix anything. Only CONFIRMED findings are fixed.
3. **Fix (seats by file ownership, `2x` prompts).** Each fix needs:
   - a minimal change
   - a selftest or Lune test that FAILS before the fix and PASSES after it, where possible
   - check.ps1 PASS
   - a commit of only its own hunks
4. **Integrate (one Studio seat).**
   - install, then selftest PASS with the count rising
   - replay each fixed scenario and mark it VERIFIED
   - a console-clean fresh Play
   - save, commit, release the lock
5. **Log.** Write `audits\Bug Hunt R<n> <date>.md`: finding | verdict | fix commit | verified.

## Exit condition
STOP hunting when **two rounds in a row** produce **0 CONFIRMED HIGH or MED bugs** and the Studio sweep shows **0 script errors**. Then:
- confirm that `01 PERFECTION BAR` has no failing box an agent can check
- save (no publish)
- tell the owner in 3 lines that the game is ready for their human playtest, and keep Studio free (no lock)

## No-mistakes rules
- Never mark something fixed without a test or a Studio replay. "Coded" is not "fixed".
- Never let two seats edit the same file at once. Hunters and verifiers are read-only.
- Never undo an owner ruling to fix a bug. If a bug *is* an owner ruling, log it and leave it.
- Rejected findings stay in the log with their reason, so the next round doesn't re-report them.
- Lesson R7 (2026-10-23): a "fixed" UI plug-in can throw at load and still pass CHECK. Every UI fix must be opened once in Studio (or covered by the plug-in load check) before it counts as fixed.
- Round n+1 hunters get the previous round's log so they look elsewhere and re-check the fixes.
