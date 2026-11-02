> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 2
area: D (plots, pets, hatch, pen, index, rebirth, fuse, sell, the 6 plots and multiplayer)
seat: hunter (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R2 D Plots (hunter, READ-ONLY)

Inputs: [[Bug Hunt R1 Verified]], `32 BUG HUNTER.md`, `02 COMMON RULES.md`. Tree = `.tools\UFOForEggs` at 05ab431.
**Method and labels.** Every verdict is a **code trace** (VERIFIED = traced to file:line, no live run). I ran `local\check.ps1`: **CHECK PASS** (Lune suites compile, config, math with door-to-pad P1..P6 173/107/72/72/107/173, sim, pen_active 37, petwalk, g1, penrect, stands, layout and the rest; selene 0 errors; luau-lsp 101 type warnings, not errors). Studio was **not** touched (no lock), so nothing here is "verified in play". The Studio selftests `P.g3Tests` and `F.selftests.Plot` need the Studio seat.

**Result: 0 HIGH, 0 MED new. 4 LOW. All four R1 fix commits re-checked: no regression found.**

## 1. Re-check of the four commits

| commit | what | verdict | evidence (file:line, trace) |
|---|---|---|---|
| cd4fd74 D1 | growing eggs survive a rejoin on a token or taken slot | OK (VERIFIED by trace) | `UfoPlotServer.luau:1028-1052` `P.restoreGrowing`: `usedAll` holds every restored pet slot, `top` starts at the max pet slot. An egg keeps a free slot, keeps a token, and a taken or bad slot gets `top + 1`. `Ready`, `Pos` and `Run` are untouched. Fill call at :2481. Two eggs wanting the same token: the 2nd is renumbered, harmless. A token egg with no free floor spot is not drawn (`P.placeModel` returns nil at :~889, `Pens.SlotN` missing) but stays Growing and auto-hatches. Nothing is lost. |
| cd4fd74 D2 | Active not trimmed before the pass checks | OK | `:113` `passBonus` falls back to `seenBonus` while `P.passesKnown[p]` is unset. `P.passesKnown` IS the core table (`:49`, `F.passesKnown`, set true at `UfoServer.luau:2011` just before `onPassesFns`). Plot's `onPasses` fn is inserted at index 1 (`:2307`), so `fitActive` runs on the real passes before Helper. |
| cd4fd74 D6 | offline credit after pass checks | OK | `:1579-1603`. `offlineJoin` stores `offlineDue[p]`, `passesReady` pays with `at` = the join time (no gain from waiting). `d.LastSeen` is only ticked when `P.seen[d]` (:2278, :2299), so a leave before `passesReady` keeps the old LastSeen and the next join pays the whole gap. The 60 s `task.delay` fallback is guarded by `profiles[p] == d`. `F.push` after the credit makes the client's `drawOffline` open the welcome window (`UfoPlot.luau:1228`). Double call: second `passesReady` has `at == nil`, so no second credit. |
| cd4fd74 B2 + e2b1894 | paid eggs skip the cap, Event Egg keeps its refund | OK | `:1000` and `:1417` give `iap-` ids no cap and not-a-run-egg. `:1966-1971`: `tx == "IAP"` and the product Kind is not `EventEgg` gives `iap-`. Event Egg stays `reward-` (refused at the cap, core refunds). Helper (`UfoHelper.luau:62`), `limited-` (`UfoEventServer:477/503`) and `freereward-` check or intend the cap themselves. R1 said a Helper egg obeys the cap through `addPendingEgg`; it does not (`helper-` counts as a run egg) but Helper checks `F.eggStorageFull` itself, so it is bounded. |
| cd4fd74 D4/D5 + a46aa06 | view fields + client | OK | `:2587-2591` `ActiveCost = P.activeCashCost(d)`, `ActiveNext = ActiveSlots + 1`, `ThrustGainMult = P.thrustMultOf`. Client: `UfoPetsPanel.luau:~306` reads `ActiveNext` with a table fallback. `UfoStands.luau:360` multiplies the gain, and the redraw key includes `ThrustGainMult`. |
| a46aa06 C1 | place click is not a pet tap | OK | `UfoPlace.luau:430-432` sets `U.placeUsedAt`. `UfoPetsPanel.luau:~660-675` records `downPlacing = ghostOn()` at InputBegan and skips if the ghost is on or a place happened within 0.5 s. The ghost ScreenGui name `UfoPlaceGhost` matches (`UfoPlace.luau:229`). Touch: `TouchTapInWorld` may fire after InputEnded, but `downPlacing` was captured at InputBegan while the ghost was on. |
| a46aa06 D3 | SizeX in sell / fuse numbers | OK | `UfoPetsPanel.luau:20`, `UfoFuse.luau:95` pass `SizeX`, same as the server (`UfoPlotServer.luau:216`, `UfoFuseServer.luau:44`). |
| cd94dec | hub spawn, friend boost push, end-state casts, gift ping, intent, 6 plots in config | OK | `P.toHub` (`UfoPlotServer.luau:~578-600`): plotless players get the hub `Spawn` (Neutral, Enabled, `UfoWorldBuilder.luau:1118`); `claim` failure moves them once (`toldNoPlot`), `release` and the leave path are guarded by `p.Parent`. `CAST` end states: the client `ENDS` set (`UfoRun.luau:2266`) drops the replica. `castInfo` is nil-safe for `run.launch == nil`. `F.friendSet` stale-gen guard and cap `0.5` = 5 friends of a 6-player server (`C.FRIEND_BOOST`). `F.claimGifts` re-checks `profiles[p] == d` after the yield and is one-at-a-time per player. |

## 2. The 6th plot (LANES 6): every place lanes and plots are indexed

| place | result |
|---|---|
| `UfoMath.laneX / plotCFrame / padPos / plotGateX / plotDoor` | formulas use `(i - (LANES+1)/2)`, so LANES 6 works. Plots +-51/+-153/+-255, pads +-14/+-42/+-70. `plotGateX` centres plots 3 and 4, mirrors 1-2 (+x) and 5-6 (-x). Lune `math` PASS, door-to-pad max 173 < `DOOR_TO_PAD_MAX` 200. |
| `UfoWorldBuilder.luau:1155, 1225, 1255` | pads and plots loop `W.LANES`; attrs `LaneIndex = PlotIndex = i`. |
| `UfoPlotServer` `scan / firstFree / claim / release / hubSpawn` | use `C.SLICE.Plots = 6` (not a literal 5). `P.firstFree(models, owners, 6)` takes the lowest free plot; a plotless 7th player goes to the hub spawn. No literal `5` left in plot or lane code (grep over all `Ufo*.luau`: only unrelated hits). |
| `F.padOf`, `UfoTrain`, `UfoClient` pad cache | match pad to plot by `LaneIndex`, nothing capped at 5. |
| `UfoRunPhases.luau:71, 191-226` | `lane = pad.LaneIndex`, `laneX = M.laneX(lane)`. See LOW R2-D1 for the soft-wall interaction. |
| Replicas (`R.castInfo`, `UfoRun.onCast`) | lane 1..6 through `M.padPos / M.laneX`; `ghostIndex` up to 255. |
| Pens | cell geometry is read from each plot's `Cells` attrs, not from the index. A rejoin on a different plot type (centre vs side start pen) re-homes animals (`P.rehomePen`) and eggs (`P.placeModel` `autoSpot`). |
| Creator Hub | `C.MAX_PLAYERS = 6` is documented as "NOT read by code". If the place's Max Players is still 5, plot 6 is never used. **ASSUMED owner step, not checkable here.** |

## 3. Findings (all LOW)

| id | sev | file:line | trigger | what goes wrong | conf |
|---|---|---|---|---|---|
| R2-D1 | LOW | `UfoRunPhases.luau:192-216` and `UfoSim.luau:62-70`, with `UfoConfig.luau:575` (`SOFT_WALL_FROM = 58`) and the pad x of lanes 1 and 6 (+-70) | Launch from plot 1 or 6 (outer pads, `|x| = 70`). Soft wall is the same as before the 6th lane, but the outer pads moved from +-60 to +-70. | (a) A scattered landing is clamped to `+-58`, so an outer-lane egg lands 12 studs inward of its lane (the first launch, unscattered, lands at 70). (b) `UfoSim` turns an outer-lane UFO inward at once (`over` = 12, about 36 deg/s) while inner lanes get 0. Outer-lane players feel a pull the others don't. Not a loss, no error. | 55 % (feel, ASSUMED) |
| R2-D2 | LOW | `UfoServer.luau:2011-2013` (`F.joinRobux`) with `UfoPlotServer.luau:113` (`passBonus`) and the late re-check `UfoServer.luau:~2017-2030` | The Roblox ownership call fails 3 times for ActivePlus2 or BiggerPen (outage), then succeeds at the 60 s re-check. | `passesKnown` is set true with the pass missing, so `fitActive` trims Active (saved) and the pen cap drops. The late re-check turns the pass back on but never re-equips. Income stays lower until Equip Best. Rare (needs an API outage) and it was the same before R1. The D2 fix only removed the common case. | 50 % |
| R2-D3 | LOW | `UfoFuse.luau:128-187` (`drawPicker` / `thumb`) | Own 100+ pets of one species and mutation, open Fuse and tap a slot. | One ViewportFrame plus one model clone per candidate card, all built at once and rebuilt on every `U.redraw`. A hitch on phones, no error. | 40 % |
| R2-D4 | LOW | `UfoServer.luau:1479` | Own 10 waiting eggs, tap Starter or Pack. | The pre-prompt check `F.eggStorageFull` refuses the sale ("storage full") although the grant now succeeds over the cap (B2). Only the race case is protected now; the normal case still blocks a paying player. UX only, and arguably safer. Owner call. | 80 % |

## 4. Hard checks (area D, round 2)

1. Connections: the new `PlayerAdded` (`UfoPlotServer.luau:2309`) lives for the session on purpose. `charConn` is disconnected on leave. The `UfoPetsPanel` `UIS.InputBegan/Ended` pair is session-long, as before.
2. Remotes: Equip, EquipBest, BuyActive, SellAnimals (`C.SELL.MAX_LIST`, the bad list is dropped whole), Fuse (list of exactly 3 distinct valid ids, boolean flag), Rebirth, ClaimIndex (known mutation and species only), HatchWant, CollectOffline all check type and range and have cooldowns plus the 60/s burst cap. No yields in the handlers.
3. Yields: the only new yield in the area is none (`passesReady` and `offlineJoin` do not yield). `P.claimGifts` re-checks after `GetAsync`.
4. Player-keyed tables: `P.offlineDue` (strong table, cleared in `onLeaveFns`). One hole: if the player leaves in the gap between `profiles[p] = d` and `onJoinFns` nothing clears it (it is only the 60 s closure that skips). Marginal, tiny, not listed as a finding. `P.passesKnown` is weak-keyed.
5. Shown numbers: sell, fuse, pets panel, Active price, Thrust card now match the server. I found no other client-side `M.income` call without `SizeX` (only `UfoIndex` previews, by design).
6. State exits: `P.place` restores the egg on a failed pcall; `P.hatch` leaves eggs Growing at the collection cap; fuse and rebirth are one atomic step with no yield; Rebirth `canRebirth` refuses mid-run.
7. FindFirstChild: new code (`hubSpawn`, `toHub`, `restoreGrowing`) nil-checks everything.

## 5. Checked and fine (no finding)

- Fuse server: ids distinct and owned, same species and mutation, Active refused unless `unequip`, result size = smallest tier + 1 (can only lower value), zone = the cheapest input zone, slot = lowest input slot (free by construction), `Egg = "fuse-..."` never collides with `ClaimedEggs`.
- Rebirth: count first, then resets, no yield; `RESET_UPGRADES` = Thrust and Flight stands only; pets, pen, Index, UFOs kept; `MAX = 40` clamps both multipliers.
- Index claim: flag set before pay, per-card gate, "CLAIM ALL" and per-tab paths agree.
- Sell: animal leaves `Animals` and `Active` before cash; the same id twice pays once; the price comes from `P.value` (same as the shown number).
- Tutorial egg: `TutReward` only after a successful add. A full pending list at that moment would never be retried (H.Tut returns early once finished), but a tutorial-end player cannot hold 10 eggs. Not reachable.
