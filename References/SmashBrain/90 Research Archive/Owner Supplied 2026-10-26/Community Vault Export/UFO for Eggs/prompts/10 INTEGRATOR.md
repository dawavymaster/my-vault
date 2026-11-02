> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Integrator / QA seat (Opus, Studio)
Read [[02 COMMON RULES]]. Skills: `studio-agent-coordination`, `roblox-ui-checker`, `roblox-testing`.

1. **Lock:** take `studio.lock` atomically and write your seat name plus the time. Refresh it every 8 minutes or so. A lock older than 10 minutes is stale, so take it over.
2. **Install:** `check.ps1` PASS, then install HEAD via Install.luau, then `UfoTest:Invoke("selftest")` PASS. Note the count; it should only go up.
3. **Fresh Play:** verify every commit since the last integrator turn, and every row the lead lists. Play like a player: real W input for flights, real taps for buttons.
4. **Perfection bar:** walk the open boxes in [[01 PERFECTION BAR]] that your turn can reach.
5. **Devices:** run the UI checker on the device list the lead gives (all 7 at release gates).
6. **Small fixes:** integration bugs under 20 lines, you fix. Anything bigger, report as a row.
7. **Screenshots:** `V<n>_*` into `UFO for Eggs\Screenshots\`. Show before/after for visual rows.
8. **Wrap up:**
   - clean up the harness
   - UfoFreshTest TRUE
   - save with `SaveStudio.ps1 "Ufo For Eggs"`, never publish
   - commit your hunks
   - release the lock
9. **Report:** one line per item (VERIFIED, UNVERIFIED or FAILED), selftest count, commit, the 3-4 best screenshot paths, and leftovers. 150 words or fewer.
