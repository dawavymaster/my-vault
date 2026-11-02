> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 4
seat: bug hunter A + B (Opus, READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R4 - Areas A (run, guardians) and B (data, money, saves)

Code at HEAD 1865442. The working tree differs only in AGENT_BRIEF.md, STATUS.md, UfoHud.luau (1 line, area C) and UfoRun.luau (whitespace only, `git diff -w` is empty).
Read first: R1, R2 and R3 Verified, plus R3 A Run and R3 B Data. Nothing below repeats a row from those files.
**Labels:** code trace, plus one local run: `local\check.ps1` = **CHECK PASS** on this tree (luau-lsp shows 107 type warnings; those are not new). No Studio run (I don't hold the lock). The Roblox retry rule in R4-B1 comes from the Roblox docs (create.roblox.com "Developer products": NotProcessedYet "tries again next time the user joins the game"; the MarketplaceService page lists no in-session retry).

**Result: 0 HIGH, 1 MED (rare), 3 LOW (1 routed to area D).**

## Re-check of adcdb10 (R3-A1 chase cam, R3-A-pad)

| item | verdict | evidence |
|---|---|---|
| A1 `camPos = R.clearCam(st.pos, camPos)` | OK, no regression | UfoEscape.luau:619. `R` = `U.ufoRun` (:91), and `R.clearCam(focus, want)` exists (UfoRun.luau:174). It skips players, `R.ufo`, the egg, the guardian, Runtime and see-through / non-colliding parts. Its floor of 4 studs keeps the camera off the UFO. The launch arch at z -62 can only be between the UFO and the camera for the last ~2 studs before the gate (distance 60) ends the escape. Leftover: R4-A1 (LOW, PLAUSIBLE). |
| A-pad flags off at Launching, back on through the janitor | OK, no regression | UfoRunPhases.luau:340-354. The restore closure is added last, so the janitor (LIFO) runs it first: flags back, then unseat, then the UFO is destroyed (it was added at :96). No server code raycasts or touches `run.ufo` after Launching (grep `run.ufo`: only :85-95 and :340-344). The seat weld is made at :112 before Launching, so turning off CanTouch / CanCollide on the Seat doesn't unseat anyone (`Seated` aborts only in Boarding / Timing, :115). The parked display UFO is a separate clone with its own flags (UfoRunCarry.luau:207-210). The selftest (UfoRunTests.luau:170-176) checks it. |

## Re-check of 1865442 (area A/B hunks)

| item | verdict | evidence |
|---|---|---|
| B1 PassSeen on success + in `F.passOn` + fill whitelist | OK | UfoServer.luau:96, :2002-2006, UfoPlotServer.luau:2407. The only readers are `P.seenBonus` (size passes) and the all-tries-failed fallback (:2012). Nothing else treats PassSeen as ownership. The fill keeps only keys that exist in `C.Passes`. |
| B2 timed-out wait (`passesReady(p, d, true)`) | OK | UfoPlotServer.luau:1616-1637. passesKnown stays nil and no refit happens. The credit is paid once (offlineDue is cleared), and the real `F.onPassesFns` later sets known and refits. As ruled, the credit uses the rate known at the timeout. |
| B3 / E3 `gone()` + "New week!" toasts | OK | UfoEventServer.luau:476-485. There is no yield between the last `gone()` and `F.addPendingEgg`, so a leave save that starts after it already holds the egg. `undo()` gives the stock back and removes the marker. Every toast now matches its cause. |
| B4 Skip Rebirth "later" -> NotProcessedYet | **REGRESSION in behaviour, see R4-B1** | Nothing re-runs the receipt this session. |
| B5 `d.Leaving or F.closing` -> NOT | OK | UfoServer.luau:1692. A same-server rejoin that reuses the leftover profile clears `Leaving` (F.loadFor :343), so a reused profile is not stuck refusing receipts. A "lost" save sets Leaving and kicks the player, which is correct. |
| E1 egg-reward pre-check + `got == ""` backup | OK | UfoRewardsServer.luau:144-182, UfoSocialServer.luau:144-150. `F.give` (core UfoServer.luau:919 + Plot wrap UfoPlotServer.luau:1998-2046) returns "" only when nothing at all was granted: every branch that changes data adds text, and `addBoost` is true for every configured kind. So the unmark can't duplicate anything. Daily day 7 with the skin owned and a full storage leads to the Fallback egg being refused, then "" -> unmarked, which is right. |
| D1 / D3 server AutoSold | OK for the flag (area D leftover: R4-D1, routed) | UfoPlotServer.luau:1399-1425. `P.sell` (no skip rules) sells every id in `autoSell`, so `AutoSold = true` is always followed by a sale. |

## Findings

| # | Sev | File:line | Trigger (step by step) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R4-B1 | MED (rare, paid) | UfoRebirthServer.luau:93-95 (`F.toast "Your Rebirth comes after this flight!"; return false, "later"`) + UfoServer.luau:1717 (`return NOT`). Nothing queues the receipt in this server (grep `"later"`: only these 3 lines). | 1. Idle, the player taps Skip Rebirth (R$129-3999); `canBuy` passes. 2. The receipt reaches the server while the run state is not Idle / Training (boards while the dialog is up; a late delivery). 3. The flight ends. | Roblox re-calls ProcessReceipt only on a **rejoin** (Roblox docs), not "after the flight". So the toast's promise is false, and the Robux are gone with no rebirth for the rest of the session. Worse: (a) if they buy Skip Rebirth again (now Idle; `canBuy` allows it) or rebirth the normal way, the band moves on, and at the next join the old receipt fails `bandOk` (:87-90). `productRefused` then pays `max(5, Price/2)` minutes of income, so the purchase the R3 fix meant to save is eaten anyway. (b) If Roblox also redelivers pending receipts on the next purchase (community behaviour, ASSUMED), both receipts run back to back: one rebirth, plus one income refund for a paid rebirth. Fix (UfoServer core, small): on `why == "later"` store `info` in `F.laterReceipts[p]` (cleared on leave) and re-run `F.processReceipt(info)` when the run reaches Idle (a hook in `F.transition` to Idle, or a 1 s check). It grants, sets `d.Receipts[pid]` and saves; Roblox's own redelivery at the next join then hits `d.Receipts` and returns Granted. Toast: keep the line, since it becomes true. Test: selftest after R3-B4: Boarding then NOT; then `F.transition` to Idle (or call the hook), and `Rebirths == r0 + 1` with `d.Receipts["st-later"] == true`, no refund. | HIGH that there's no in-session retry (docs + grep). How often it fires: LOW (needs the receipt mid-run). |
| R4-B2 | LOW (rare) | UfoServer.luau:1513-1522 (gift credit: spent at :1515, re-added at :1519 only in memory after `F.giveGift`'s yields) | 1. The player owns a gift credit (from a gift race) and taps Gift. 2. `F.giveGift` yields (target save `F.save(target)`, `UserOwnsGamePassAsync`, `storeGift`). 3. The buyer leaves during the yield: the release save snapshots the profile with the credit already taken. 4. `giveGift` then fails (the DataStore store fails, so it returns false). | Line 1519 gives the credit back to a profile that is already Leaving (`F.save` refuses at :414), so the credit is lost for good. The gift was not sent. Needs a DataStore failure plus a leave in the same second. Fix: before the re-add, `if bd.Leaving or F.closing or profiles[p] ~= bd then warn + F.custom("GiftCreditLost") end`. Or better, spend the credit only after `giveGift` returns true, and use `giftLock` / `pendingGift` (already set at :1516) as the double-tap guard. | HIGH (code); hit rate very LOW |
| R4-A1 | LOW (cosmetic) | UfoEscape.luau:619 (new in adcdb10) with UfoRun.luau:174-194 (`R.clearCam`: first opaque, colliding hit, then `focus + dir * max(4, hit - 2)`, recomputed every frame with no hysteresis) | Escape near a wall (lanes 1/6 at x +-70, or wall-side scatter landings). The camera swings outward at yaw, so its ray crosses wall-foot / wall-top props (UfoWorldBuilder "~26 studs along both wall feet and ~80 along the wall tops") or the arch pillars near the gate. | Each prop the ray crosses snaps the wanted spot from 24-38 studs in to as little as 4 studs, then back out once it clears. `camTo` with tau 0.12 smooths it over ~0.1-0.2 s, so it reads as a quick zoom-pump past each prop instead of the R3 "wall fills the view". It is a trade, not a break. Fix if the Studio look shows it: the R3 option B (`camPos = Vector3.new(math.clamp(camPos.X, -78, 78), camPos.Y, camPos.Z)` before clearCam), or keep clearCam but ease back out slowly (only shorten fast; lengthen at about 1/4 of the speed). | PLAUSIBLE: prop heights vs the flight band (ALTITUDE_MIN 18) not measured; Studio look UNVERIFIED |

## Routed outside A/B (area D, Plot server)

| # | Sev | File:line | Trigger | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R4-D1 | LOW | UfoPlotServer.luau:1390-1391 (`if activeCount < activeMax then d.Active[aid] = true` runs BEFORE `autoSold` is decided at :1397-1399) + :1426 (the sell happens after the loop) | 1. AutoSell Common on, pen has 1 free Active slot. 2. CLAIM ALL with 2 ready eggs: a Normal Common first (by slot), then a Golden one. | The Common takes the free slot and is marked Active. The Golden then finds the pen full, gets "Pen full! X is resting in Pets." and goes to Pets. After the loop the Common is sold, so the slot is free, but the Golden stays inactive (no refit after the sell). Pre-existing, and not changed by 1865442. Fix: `if not autoSold and P.activeCount(d) < P.activeMax(d) then d.Active[aid] = true end`, which means moving the `keep` / `autoSold` lines above :1391. | HIGH (code) |

## Corners checked (no new bug)
- **Guardian loop** (UfoGuardianServer.luau:116-175): `active[p]` is cleared on leave, on stop, on catch / give-up, and whenever the run record changes. Every step is pcall'd. The Emerge phase never steps or catches. The shield keys on Escapes (R1 A3) and still holds.
- **Escape packets** (UfoRunPhases.luau:443-470, UfoSim.luau:111-160, 676-683): the buffer length is checked, non-finite fields are dropped in unpack, seq is monotonic, rate is capped per second, there is a speed / altitude / corridor / backward / step / total-distance budget, and a too-fast gate crossing fails "Invalid". Nothing new.
- **End states and the watchdog** (UfoRunServer.luau:386-445, 640-683): every end state has a timer plus a 10 s watchdog `forceIdle`. HomeStuck covers a missed gate. `R.leave` is idempotent, and every Player table is cleared at :629-630.
- **Podium** (owner removal): UfoRunPodium still installs, but `Pod.model()` finds no `World.Leaderboards.Podium` (removed in the world builder, UfoWorldBuilder.luau:2872), so it does nothing. Not shown, so the rule is not broken.
- **Money sinks**: `F.add` / `F.spend` refuse NaN / inf / negatives. The Upgrade, UfoTier, Active slot and Helper buys all spend before they grant, with no yield in between. `itemPick` rejects NaN / out-of-range k.
- **OfflineX3 vs free collect**: if the free collect empties `OfflineCash` while the x3 prompt is open, the receipt goes through the refund path. That is the documented refund contract, not a loss.
- **Gifts** (UfoServer.luau:1278-1534): an in-server target that is Leaving goes to `storeGift`, and the next join's `claimGifts` dedupes against `d.Passes`. No double grant.
