> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 5
seat: bug hunter A + B (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R5 - Areas A (run, guardians) and B (data, money, saves)

Code at HEAD `ed2ada5`. The working tree differs only in AGENT_BRIEF.md, STATUS.md and UfoRun.luau (whitespace only: `git diff -w` shows only the two .md files).
Read first: R1-R4 Verified and R4 AB. Nothing below repeats a row from those files.
**Labels:** every verdict is a code trace (file:line). No Studio run (I don't hold the lock), no Lune run, `check.ps1` not run, nothing edited.

**Result: 0 HIGH, 1 MED (paid, PLAUSIBLE), 3 LOW.** 0b82da5 B1 holds: it can't fire twice, and it can't fire after the player leaves.

## Re-check of 0b82da5 (R4-B1 later-receipt replay, R4-B2, R4-D1)

| item | verdict | evidence |
|---|---|---|
| B1: can the replay grant **twice**? | **OK, no** | Every replay goes through `F.processReceipt` (UfoServer.luau:1761-1774). It runs one at a time per UserId (`receiptBusy`), and `receiptCore` sets `d.Receipts[pid] = true` (:1747) before the save yields (:1756). So these all hit the "already in Receipts" branch (:1709-1712), which only saves: overlapping 1 s threads, Roblox's own in-session call, and the redelivery at the next join. A failed save keeps the grant and the marker in memory, so the next tick just saves again. `SkipRebirth` has no yield between its state check and `doRebirth` (UfoRebirthServer.luau:91-96, 56-79). |
| B1: can it fire **after the player leaves**? | **OK, no** | `F.leaveSave` sets `d.Leaving = true` (:2379) before the release save yields, and `receiptCore` returns NOT while Leaving (:1708). `F.laterReceipts[p]` is cleared at :2411, in the same frame as `profiles[p] = nil` (:2412). A queue insert can't land after that: from the Leaving check (:1708) to the insert (:1735) nothing yields, because `bandOk`, `runState` and `F.toast` don't yield. One window is left: the onLeave plug-ins run (:2378) before `Leaving` is set, and `R.leave` makes the run Idle. If a later onLeave fn yields, a tick could replay the receipt then. ASSUMED: by that time `Players:GetPlayerByUserId` returns nil, so the result is NOT. Even if it granted, the release save would write the grant and `d.Receipts`, and the next join would answer Granted. That is a correct grant, not a dupe. |
| B1: queue cleared on every path | OK | Granted removes it (:1782). Leave clears it (:2411). A re-refusal (the player boards while the thread waits on `receiptBusy`) writes the same `info` back into the same list (:1735-1736). Leftovers: R5-B2 and R5-B3 (LOW). |
| B1 selftest | OK (Studio-only side effects) | UfoRebirthServer.luau:282-298. While it waits (up to about 4.3 s, :293-294), it stubs `F.runState`, `F.save` and `F.toast` for every player in the Studio server. It also leaves `st-later` in `d.Receipts`, `ReceiptList` and `ReceiptPost` (R3 did the same). Not player-facing. |
| B2 `F.giftCreditBack` | OK | UfoServer.luau:1499-1507. It checks the same three conditions the verifier asked for (`bd.Leaving`, `F.closing`, `profiles[p] ~= bd`). The in-session path is unchanged. |
| D1 auto-sold never takes the slot, `cnt -= #autoSell` | OK | UfoPlotServer.luau:1384, 1399-1404. `autoSell` is an array (:1427), so `#` is right. `P.sell` after the loop (:1429) sells every id, so for one frame the collection can go over `C.ANIMALS.CAP` by at most the number sold. |

## Re-check of ed2ada5 (client, areas C/D/E; read for regressions only)

| item | verdict | evidence |
|---|---|---|
| OfflineCash zeroed on claim (R4-DE-1) | OK, LOW leftover R5-C1 (routed) | UfoPlot.luau:1121-1124. |
| Dim ignores no-X windows (R4-C1) | OK | UfoUIWindow.luau:371. `dimTaps` is skipped too, so the Gift icon can't replace Hey!. |
| `U.eggFull` / `U.eggRefused` (R4-DE-2) | OK, matches the server | UfoUI.luau:1641-1656 compared with UfoRewardsServer.luau:146-151, 159, 163, 177, 180. An owned skin plus a Fallback egg (Daily) is refused on both sides. A skin that isn't owned and storage that is full lets the claim through, and the server grants the skin. Same cap key (`C.RUN.PENDING_EGG_CAP`). |
| Code text kept (R4-DE-3) | OK | UfoSocial.luau:151, 214. |
| Playtime Skip All `Paid` attribute (C3-3) | OK | UfoHud.luau:1091. |
| 1 s Hey! poll (C3-8) | OK | UfoPlot.luau:1269-1275. It opens only in Lobby with no window open, and it stays closed once `OfflineCash` is 0. |

## Findings

| # | Sev | File:line | Trigger (step by step) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R5-B1 | MED (paid) | UfoPlotServer.luau:2071-2073 (`SkipPen`: `pr.Level ~= lv + 1` -> `return false`), with UfoPlot.luau:562-569 (the Robux button sits beside the green Cash button on the same pen sign) and :424-431 (Cash tap -> Act `Upgrade PenCapacity`). Sibling with a lower hit rate: `StatStep` (:2101-2112, a band edge via `C.stepProduct(id, lv) == key`) beside the stand's green button. | 1. At the pen sign with enough Cash for the next level, the player taps the Robux half (SkipPen<L+1>). `canBuy` passes (:2147-2151), and the server sends `PromptProductPurchase`. 2. Before the Roblox dialog appears (one round trip plus the dialog animation), they also tap the green Cash half. `Upgrade` moves PenCapacity to L+1. 3. They buy in the dialog. | The receipt is for level L+1, but the pen is now L+1, so the grant needs L+2 and refuses. `F.productRefused` (UfoServer.luau:1593-1608) pays `max(5, Price/2)` minutes of income and records the receipt. The player paid Robux for "Bigger Pens!" and gets Cash, with a "You got $X instead!" toast. SkipActive had exactly this race and was fixed to grant the next slot whatever the Slot number says (comment at :2063-2064, "Robux is always honoured"). SkipPen and StatStep never got the same fix. Fix (Plot server): in `SkipPen`, grant `lv + 1` whenever it isn't max (drop the `pr.Level == lv + 1` test from the grant, and keep it in `canBuy` as a UI hint). Do the same in `StatStep`: grant the stand's next unowned item when `P.nextOf` exists, and keep the band check in `canBuy` only. Test: selftest with PenCapacity already at L+1 and a receipt for the stale key SkipPen<L+1>: the pen goes to L+2, `productRefused` isn't called, and `d.Receipts` is set. | HIGH (code). Reachability PLAUSIBLE: it needs a Cash tap in the gap before the dialog covers the sign. ASSUMED: the open Roblox dialog blocks taps on the in-world SurfaceGui. |
| R5-B2 | LOW | UfoServer.luau:1776-1791 (`F.retryLater` with no in-flight guard; the 1 s loop spawns one per player every tick) | 1. A Skip Rebirth receipt is queued mid-run. 2. Back at Idle, the replay grants it, and `F.save` (:1756) takes S seconds (normal 0.2-1 s; a throttled or slow DataStore takes several). 3. One new `retryLater` thread is spawned each second until the first returns. | Each extra thread waits on `receiptBusy`, then takes the "already in Receipts" branch, which runs one more `F.save` (:1710). That is about S wasted saves per replay. During a DataStore outage, the queued receipt keeps one save attempt going back to back for the whole outage, on top of autosave. No double grant; it costs write budget. Fix: `F.retryBusy[p]`. Skip the tick while one is in flight, set it at the top of `retryLater`, clear it at the end (and on leave). | HIGH (code); impact LOW |
| R5-B3 | LOW (very rare, paid) | UfoServer.luau:1776-1791 with UfoRebirthServer.luau:81 (`H.Rebirth`) and :86-92 (`bandOk`) | 1. A Skip Rebirth (band k) is queued mid-run. 2. The player already has the Thrust for a normal rebirth, and taps Rebirth the moment the run turns Idle, before the next 1 s tick. | `H.Rebirth` runs first: the band moves to k+1. The replay then fails `bandOk` and takes the refund path (income minutes), when the paid skip should have been the rebirth. The window is at most about 1 s plus any `receiptBusy` wait. Fix: `H.Rebirth` refuses (toast "Your Rebirth is on its way!") while `F.laterReceipts[p]` is not empty, or calls `F.retryLater(p)` first and returns if it granted. | HIGH (code); hit rate very LOW |

## Routed outside A/B (area C/D client, UfoPlot.luau)

| # | Sev | File:line | Trigger | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R5-C1 | LOW (cosmetic) | UfoPlot.luau:1123 (the prediction lasts only until the next State), :1347 (`onState -> drawOffline`), :1230-1231 (reopen) | 1. Join with offline cash. Hey! opens while the join pushes are still arriving (passes known, plot claim, onboarding; State is change-driven, UfoServer.luau:1021-1026). 2. Tap Claim. 3. A State the server sent before it handled `CollectOffline` arrives after the tap. | `U.S = s` puts back the old `OfflineCash > 0`, so `drawOffline` reopens Hey! with the old number. About 0.25 s later the post-collect push (`PUSH_MIN_GAP`) sets it to 0 and :1233 closes it again, so the card flickers. A second Claim tap inside that gap plays `collectFx` "+$X" again, but the server pays nothing (UfoPlotServer.luau:1642-1644). Fix: remember `U.offlineClaimedAt = os.clock()` in `collectOffline`, and have `drawOffline` and the poll skip the reopen for about 2 s after a claim. | PLAUSIBLE: needs a push in flight during the tap; most likely in the first seconds after join |

## Corners checked (no new bug)
- **Run start** (UfoRunPhases.luau:50-121): Board re-checks the state, the profile, the cooldown, the pending cap, the seat, the pad distance and the white line. The record is made before the transition. The janitor unseats before the UFO is destroyed. Seated, Died and CharacterRemoving all end the run.
- **Timing** (:135-183): `submitted` is set first, "early" resets it, and a timeout resolves as WEAK. A stale or replayed id is only logged.
- **Run eggs at the cap** (UfoPlotServer.luau:1031-1035): run eggs (capped at boarding) and `iap-` eggs skip `PENDING_EGG_CAP`. So a Daily or gift egg landing during a flight can't make the run's own egg "lost".
- **ClaimGifts product** (UfoRewardsServer.luau:209-224): eggs go in with tx `IAP`, so they get `iap-` ids that skip the cap. Each egg has its own GUID id, so several egg gifts in one purchase don't collide (UfoPlotServer.luau:2018).
- **Other live product kinds**: `ThrustMult` (Robux-only ladder; `canBuy` refuses a stale tier before the prompt), `SkipHatch` / `GrowAll` (an egg that finished on its own -> another target or the refund contract), `Skin` (owned -> refund), `CashPack`, `Deal` (once per UTC day). None has a Cash path that can race an open prompt like R5-B1.
- **UFO tiers / skins** (UfoTrainServer.luau:46-95): spend before grant with no yield, levels validated as integers in range, skins checked for ownership.
- **Guardian / carry tables** (UfoGuardianServer.luau:64-175, UfoRunCarry.luau:189-248): `active[p]` is cleared on leave, stop, catch and give-up. The parked tables are cleared in unpark.
- **Watchdog** (UfoRunServer.luau:640-686): unchanged since R4. Every end state is covered.
