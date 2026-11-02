> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 7
area: C (client UI, HUD included)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R7 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs`, HEAD `5e62ed8`. Working tree: UfoRun.luau (whitespace/CRLF only), UfoPlotTests.luau (+6, a test stub), AGENT_BRIEF.md, STATUS.md. None of the findings depend on them.
Read first: `02 COMMON RULES`, `32 BUG HUNTER`, `03 BUG HUNT`, Bug Hunt R1-R6 Verified, R6 C UI.
**Label for every row: UNVERIFIED in Studio** (code trace, no Studio run, no Lune run, the lock was not taken). The code trace for R7-C1 is certain, since every call it depends on is quoted below.

## Result: 1 HIGH, 0 MED, 1 LOW (new). Both come from the R6 fixes.

The R6 round fixed the Helper window (R6-C1) with a bad call. The Helper window no longer builds at all, so it is worse than before the fix.

## Re-check of dbacbf5 and 5e62ed8

| piece | verdict | trace |
|---|---|---|
| R6-C1 Helper window (UfoHelperUI.luau:32) | **REGRESSION, HIGH (R7-C1)** | see the finding below |
| R6-C2 Index keeps scroll (UfoIndex.luau:255-263, 266-283, 349-362) | OK | Cases traced. (1) A second sig change while `g.old` exists: `gridFor` destroys the half-built frame and keeps the original `g.old` (:273). The old fill thread stops at its loop check (`grids[mut] ~= g`, :248) and its tail skips the swap (:256). (2) A tab switch mid-fill: the loop breaks, `refresh` hides both `old` and `frame` of that tab (:352), and the return trip resumes through `buildCards` (:360). (3) `U.redraw` runs `clearList`, which skips `Keep` frames (the old and the new both carry `Keep`), so the canvas never shrinks and the saved `CanvasPosition` is restored. (4) The swap reads `CanvasPosition` first, destroys the old, shows the new, and clamps again after one frame (:257-262). No nil index. The only cost is cosmetic: after a sig change while Index is closed, the stale grid shows for about a second until the rebuild ends (before R6 the grid popped in empty). |
| R6-C3 Shop key has `\|D<day>` (UfoShop.luau:952) | OK | `U.now()` is the server time, so the day flip changes the key and the next State push redraws the Deal card. |
| R6-C5 `R.liveLoops = {}` in `R.cleanup` (UfoRun.luau:453) | OK | It runs after `R.jan.clean()`, which stops every `w` (the `jan.add` at :70). `R.stopLoops` already tolerates an empty list. Loops started with a custom `jan` are not in any other table. |
| R6-C6 help pill scale (`E.helpScale`, UfoEscape.luau:28-33, 280-288) | OK, one text residual (R7-C2) | The formula is `720*pk <= vpX - 2*(goW + 24k + 8)`, which is exactly "pill right edge 8 px left of GO". `E.goBtn` is nil on non-touch, so `pk = k` there. `E.goBtn` is cleared by `jan`. The floor `max(0.2, ...)` keeps `Size` positive. |

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R7-C1 | **HIGH** - **FIXED 9036b97** (Lune plugin_load_lint fails before, passes after; Studio UNVERIFIED) | UfoHelperUI.luau:32 (with UfoUIWindow.luau:29, 53, 56; UfoUI.luau:309; UfoClient.luau:34-36) | Any player. Walk to the Helper saucer and use its prompt (`U.open("Helper")`). Also: just join, because the plug-in fails at load. | R6-C1's fix (dbacbf5) changed the call to `U.window("Helper", "Helper", 560, 430, nil, {Horizontal = true})`. The signature is `U.window(name, title, w, h, iconImage, headCol, opts)` (UfoUIWindow.luau:29), so `{Horizontal = true}` lands in `headCol` (6th), and `opts` is nil. The R6 verifier wrote "the 7th arg" and the fixer put it 6th. `U.WINHEAD["Helper"]` is not set (UfoUI.luau:94-96), so `hc = headCol` = a plain table (UfoUIWindow.luau:53). `U.studBar(head, hc, ...)` (:56) then calls `col:Lerp(...)` on a table (UfoUI.luau:309): "attempt to call a nil value (method 'Lerp')". The error is thrown inside `U.window`, before `U.panels[name]` is set (UfoUIWindow.luau:185). So `buildPanel()` (UfoHelperUI.luau:78) throws, and `U.refresh.Helper` and the `onState` hook (:79-84) are never registered. `UfoClient` catches it with a pcall and prints only `[Game] client plug-in HelperUI failed` (UfoClient.luau:34-36). Result: `U.open("Helper")` falls into "unknown name = close all" (UfoUIWindow.luau:313), so the Helper prompt just closes any open window and shows nothing. The player can never upgrade the Helper or see or buy the paid **Faster Helper** pass (R$, live id 2043260323, UfoHelper.luau:205). It is a dead, paid-for feature. An orphan hidden `Helper` frame (and its UIScale in `winScale`) is left in `U.winGui`. No Lune or check.ps1 test loads UfoHelperUI, so CHECK PASS did not catch it. The 5 rows of layout tightening in the same commit are fine. | HIGH (every call quoted, no branch can skip it) |
| R7-C2 | LOW - **FIXED 9036b97** (touch: "RUN! Hold GO, steer with the stick"; Studio UNVERIFIED) | UfoEscape.luau:276-278 (+ :282) | A phone (touch only) kid, one of the first 10 escapes (`escapes < HINT_RUNS`) with `escapes == 0` (the very first escape). | `firstEscape` text = `"RUN! Hold GO to fly home - A / D to steer"` because `padOnly` is false on a phone. A touch kid has no A or D key. Steering is the thumbstick (UfoEscape.luau:119-121). The first-ever escape tells a phone player something false. R6-C6's pill is now about 303 px wide at 568x320 (pk 0.42), so this 41-character line also sits at the 14 px floor and can run a few px past the pill's ends (UNVERIFIED, width estimated). Fix idea: `local steer = padOnly and "left stick" or (UIS.TouchEnabled and not UIS.KeyboardEnabled and "the stick" or "A / D")`; a shorter touch line such as `"RUN! Hold GO to fly home!"` is also an option (short and sweet). | HIGH (text), LOW (spill) |

### Fix for R7-C1 (for the lead; this seat edits nothing)

- UfoHelperUI.luau:32 -> `U.window("Helper", "Helper", 560, 430, nil, nil, {Horizontal = true})` (icon, headCol, then opts).
- Add a test so it cannot return: a Lune check in `local/` that runs the real UfoHelperUI against the kit mock and asserts `U.panels.Helper ~= nil` and `U.refresh.Helper ~= nil`. Or add a lint that fails on any `U.window(` whose 6th argument is a table literal starting with `{` and containing `Horizontal`, `Footer`, `Bare` or `Frac`. All other `U.window` calls with opts (UfoHud.luau:1048, 1066; UfoIndex.luau:183; UfoStands.luau:442; UfoWheel.luau:49; UfoShop.luau:136) were checked: each puts opts 7th.
- After the fix, the R6-C1 check from the verifier still applies: roblox-ui-checker at 480x320 / 568x320 / 844x390 / 1080p, `passBtn` bottom <= frame bottom and >= 44 px tall. The rows end at y 328 of 366, and the window now scales whole (the `Horizontal` branch, UfoUI.luau:1338).

## Carried forward (still open at 5e62ed8, not re-argued)

| id | sev | where | note |
|---|---|---|---|
| R6-C4 | LOW | UfoShop.luau:986-993 | Gift list is not redrawn on player join / leave. No commit touched it. |
| R6-C7 | LOW | UfoEventFx.luau:379-381, 399-426 | An event A -> empty gap -> B leftover tween. Unchanged. |
| R6-C8 | LOW | UfoPetsPanel.luau:46-50, 338-343 | One shared 0.25 s gate on Equip. Unchanged. |
| R5-C1 residual, R4-C2, R4-C3 and the R2/R3 LOWs | LOW | see R5 C UI | Not touched by the two commits. |

## Checked and clean this round (new reading, with the reason)

| item | result |
|---|---|
| UfoWheel.luau (all 324 lines) | The spin loop, `WH.land` (its RenderStepped connection is always ended by `finish`), `refitWheel`, the paid cells and the Fx gate for a run (R3-C3-9) are consistent. No nil index. |
| UfoRebirth.luau (160) | `RB.bar` is nil-checked through `.Parent`; the "All Rebirths done" path returns before `RB.bar` is used. The Rebirthed Fx closes the window once. |
| UfoFreeRewards.luau (226) | The viewport animation's Heartbeat is disconnected on `Destroying`; the group look-up is guarded by `checking`. |
| UfoSocial.luau (638) | The hub's 1 s status loop ends with its strip. The slider's two UIS connections end on `track.Destroying`. The code boxes are cleared on CODE REDEEMED! (R5-C2 fix holds). Online / Codes windows are still unreachable. |
| UfoStands.luau (619) | The circle step, hum step, the scroller thumb and `U.buyUpgrade` (item order, cash check, 0.4 s guard) hold. The key redraw includes `ThrustGainMult`. |
| UfoHud.luau 855-1085 | The main button loop, level pill, top row, Daily footer and the Playtime footer: no nil index; the `Horizontal` windows (Daily, Gifts) pass opts 7th. |
| UfoUI.luau `U.fit` (1307-1350) | The `Horizontal` and `NOCLOSE` branch is the one the Helper fix meant to use. The `AbsoluteSize` re-fit handler cannot loop (`U.fit` never resizes the root). |
| `FindFirstChild` chains (hard check 7) | grep over every client UI file for `FindFirstChild(...)` followed by a member access finds none unguarded. |
| Owner removals | None of the files read draws or opens Quests, Mails, the pencil, a podium, a Money Boost row, a next-event timer, a UFO under-glow, wheel lights or overhead egg text. |

## For the lead, in order

1. R7-C1 (HIGH): one-argument fix in UfoHelperUI.luau:32, plus a test that loads the plug-in. Then the ui-checker run the R6 verifier asked for.
2. R7-C2 (LOW): fix with the next escape-file change.
