> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-23
---
# Bug Hunt R1 Studio Console (Integrator-R1, HEAD 8b63a18)
Install HEAD OK (check.ps1 CHECK PASS; luau-lsp analyze WARN 100 type errors, mostly UfoServer weak-table casts at 333/334/2142). Selftest: **PASS 740**. No code edited. Saved (no publish), lock released, UfoFreshTest TRUE, HttpEnabled false.

Sweep (VERIFIED by console diff after each step): selftest; vis tutdone, money:100000, egg, thrust, reachzone x9 + reachgate, chase (Forest, Farm) + stopchase, fillall/fillclear, event on/off, skiphatch; 2 full runs (Board, real click on the timing meter, real W held, Idle at end); open + close of all 28 windows; Wheel spin x2 (Act "Spin"), Rebirth (rebirthready, Rebirths=1), Report a bug (Act "Feedback"), penclear/pendclear.
The tool returns text with no level tag, so levels below are from the source (warn/print/error).

Result: **0 uncaught errors, 0 stack traces from game code in any real flow. 17 distinct warnings, all selftest-induced or Studio noise** (single run, count = lines).

| message | count | trigger | likely file:line |
|---|---|---|---|
| [Game] product refused after purchase (cash refund): SelftestNope selftest | 1 | selftest (expected) | UfoServer.luau (receipt path) |
| [Game] anti-cheat 1 admin command as a non-admin: coins 10 | 1 | selftest (expected) | UfoServer.luau anti-cheat |
| DataStore request was added to queue ... Key = 1 | 1 | selftest save burst (Roblox engine warning) | UfoServer.luau save path |
| [Analytics] not in Analytics Plan: funnel Run step name Bord / funnel Nope / funnel Run step 99 / onb FirstNope / event NotAnEvent | 5 | selftest typo probes (expected) | UfoServer.luau:455 |
| [Game] Feedback submit error: ...Feedback:306: boom | 1 | selftest forced failure (expected) | UfoFeedbackServer.luau:306 |
| [Plot] quarantined an unreadable save record (PendingEggs x2, Animals, Growing) | 4 | selftest bad-record probes (expected) | UfoPlotServer.luau |
| [Plot] addPendingEgg: bad egg for run run-X | 1 | selftest (expected) | UfoPlotServer.luau |
| [Run] forcing a stuck Extracting / Launching run back to Idle (selftest) | 2 | selftest (expected) | UfoRunServer.luau |
| [Game] receipt after-work deferred (marker store down): aw-3 | 1 | selftest (expected) | UfoServer.luau |
| **[Analytics] throttled 3744109040: events over the cap are dropped** | 1 | opening/closing 28 windows in ~35 s (window-open funnel events) | UfoServer.luau:450 (budget) + the window-open logger in UfoUI.luau |
| The execute_luau changed camera type. Resetting Scriptable to Custom | 2 | my `tp:pad`/`board` harness calls (Run camera), Studio Assistant noise | not game code |
| Requiring asset 6738245247 (Atmos.PluginUpdates line 36) | 1 | Atmos plugin at Play start | third-party plugin, not game code |
| AnalyticsService: Log*Event event fired (about 100 lines) | ~100 | normal funnel/economy events | informational, not a warning |

## Findings (not console errors)
1. **Quests and Mails windows still register and open** (UfoHud.luau:1185 `U.window("Quests"...)`, UfoSocial.luau:269 `U.window("Mails"...)`); UfoHud.luau:1003 still has the Quests top button behind `on("Quests")`. Owner removed both ([[02 COMMON RULES]]). Check the feature flags are off and the windows are not reachable by a player.
2. Analytics throttle fires on a rapid menu tour; a real player is unlikely to hit it, so low priority.
3. Real mouse clicks on the Wheel Spin button via the Studio mouse tool did not register (no spin events); the same action through `Act "Spin"` worked. UNVERIFIED whether this is the harness (click coordinates) or a real hit-area problem; worth a device pass with the UI checker.
4. `skiphatch` returned 0 because the placed egg had already hatched; the hatch reveal itself was not seen on screen (UfoReveal Enabled false at check time). Hatch UNVERIFIED visually; server state OK (Animals 7, Growing 0).
5. Thread-safe: 2 runs ended in Idle, no stuck state.
