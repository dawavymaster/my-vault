> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 4
area: C (client UI, HUD included)
date: 2026-10-23
seat: bug hunter (read-only, no code edited, Studio not touched)
---
# Bug Hunt R4 - Area C: client UI

Code root: `C:\Users\<user>\Notes\Roblox\.tools\UFOForEggs` (HEAD 1865442; working tree also has uncommitted AGENT_BRIEF.md, STATUS.md, UfoRun.luau, none of them UI).
Read first: `Bug Hunt R1 Verified.md`, `R2 Verified.md`, `R3 Verified.md`, `02 COMMON RULES.md`, `32 BUG HUNTER.md`, `03 BUG HUNT.md`. Diff read in full: `07a1373` (UfoUI, UfoWheel, UfoHatch, UfoPlot).
**Label for every row: UNVERIFIED (code trace plus hand arithmetic).** The Studio lock was not taken and nothing was run.

## Result: 0 HIGH, 0 MED, 3 LOW

No nil index, error path, stuck state, owner removal or growing leak found. 07a1373 has one small regression (R4-C1, LOW, from the C3-8 "Hey!" change). The other two rows are older code not filed before.

## Re-check of 07a1373

| piece | verdict | trace |
|---|---|---|
| C3-1 `U.root.AbsoluteSize` listener (UfoUI.luau:1350) | OK, no loop, no leak | `U.root` is `Size = fromScale(1,1)` of `U.gui` (UfoUI.luau:927). `U.fit` writes only window `Size` / `Position` / `UIScale`, the HUD `UIScale`s and the `onFit` callbacks (fitStick, placeRight, Pets fit, E.place); none of them touch `U.root`'s size, so the signal fires only on a real viewport / inset change. One permanent connection, as intended. It adds a second `U.fit` after every viewport change (cheap: one loop over the windows). A fit that lands inside a window's 0.18 s open tween leaves that tween ending on the old `Fit` target until the next fit (cosmetic, needs a resize in that exact window, not filed). |
| C3-2 Wheel `refitWheel` (UfoWheel.luau:56-63) | OK, one cosmetic note | One permanent `ViewportSize` connection. `k = min(1, fitR() / WH.R)`, so it only ever shrinks the area (never grows past build size). `UIScale` on `WheelArea` scales about the top centre (AnchorPoint 0.5, 0), so `pn.list.Position` = `AREA * k + PAD` lines up. `area.Interactable = false` and `list.ZIndex = 20` still hold. Cosmetic only: `fitR` assumes the window scale `U.winScaleFor`, but `U.fit` can drop the real scale to `WIN_MIN_SCALE` 0.7 when the frame is taller than the screen (UfoUI.luau:1322-1328), which gives MORE room than `fitR` assumed. So after a live shrink the wheel can be a bit smaller than it needs to be, with a dead band under the buttons. Nothing is cut off, so no bug. |
| C3-9 Wheel mode gate (UfoWheel.luau:263) | OK | `WH.land` still runs when the window is not opened (a Run), so `WH.spinning` clears in `finish`, the toast and the redraw still happen. No stuck state. |
| C3-3 `U.firstButton` / `Paid` (UfoUI.luau:1220-1241, 803; UfoHud.luau:1091) | OK | `U.robuxButton` sets `Paid` on every Robux button, `Skip All` sets it, and the Offline Robux row is caught by the Robux-icon scan. `best or Close or pbest` means a paid button is chosen only when there is no free button and no X. Offline (no X) gets Claim. The extra `GetDescendants` per candidate button only runs on a pad open or on a redraw that lost the selection (a 100-pet Sell grid is about 1,500 instances once per tap, fine). |
| C3-8 "Hey!" reopen (UfoPlot.luau:1226-1231) | **small regression, see R4-C1** | |
| R3-D2 Hatch owner check (UfoHatch.luau:485-492) | OK | `OwnerUserId` is set on every model made by `P.spawnModel` (UfoPlotServer.luau:873, number = `p.UserId`), eggs included. The tutorial egg, `helper-N` and `limited-` all use the same function. `UserId` (number) matches the attribute (number). A nil source still returns nil and `onReveal` runs. |
| R3-D1 client `AutoSold` (UfoPlot.luau:261) | OK | The server Fx table carries `AutoSold` (UfoPlotServer.luau:1422), and the tutorial egg is excluded server-side (:1409). The line "Auto-sold!" (:215) now reads the server answer only. |
| R3-E2 `U.toUtcMidnight` (UfoUI.luau:201) | OK | `U.now()` is `GetServerTimeNow`; `math.floor` keeps the `//` and `string.format("%d")` paths integer. |

## Findings

| # | Sev | File:line | Trigger (exact steps) | What goes wrong | Confidence |
|---|---|---|---|---|---|
| R4-C1 | LOW | UfoPlot.luau:1122-1129 and 1226-1231; UfoUIWindow.luau:370-374 | Join with offline cash. In "Hey!" tap Claim. `onClaim` runs `collectOffline` (fires `CollectOffline`) and then `U.open(nil)` at once, with `OfflineCash` still above 0 in `U.S`. Any State push that was already on its way (the server pushes at up to 4 Hz on any change) lands before the claim State. Or: tap the dark area outside "Hey!". The dim's tap calls `U.open(nil)` with no `U.NOCLOSE` check. | R3-C3-8 dropped the `offShown` latch, so `drawOffline` (every State push and every mode change) re-runs `U.open("Offline")` whenever `cash > 0`, Lobby and `openName == nil`. In the claim race the window pops back for about one round trip until the cash-0 State closes it again, with a second Pop sound and a second `Opened` Act. The dim tap closes the "no X" window, and it comes back at the next State push, which can be seconds later while the kid is placing an egg. No money is lost or doubled: the server `CollectOffline` cooldown is 1 s (UfoPlotServer.luau:1651) and the cash is 0 after the first claim. Only the second tap on the reopened window would replay the coin burst and sound from stale cash. | Medium (the claim race needs a push inside the round trip; the dim tap path is certain) |
| R4-C2 | LOW (perf) | UfoPlace.luau:374 (`step`, bound to `RenderStepped` at :502) with :170-183 (`Place.boxes`) and :185-189 (`Place.env`) | Tap PLACE EGG and leave the ghost on (a kid can take a long time to pick a spot; also the tutorial's "Place your egg!" step). | `step` calls `Place.env` every frame. `Place.boxes` runs `plot:GetDescendants()` and filters by name each time, so a table the size of the whole plot (fence, pens, signs, decor; ASSUMED a few hundred to a couple of thousand instances) is built and thrown away 60 times a second while the ghost shows. When the aim is off the pen and no `lastGood` exists, `nearestValid` (a 2-stud sweep of every open cell against every box and egg) also runs every frame. Not a leak: it stops with `G.stop`. It is a steady GC and CPU cost on phones for as long as the ghost is up. Fix idea: build `env.rects` / `env.boxes` once in `G.start` (plot geometry does not change while placing) and rebuild it only on a `deps.open()` change or a 1 s timer; only `eggs` needs a per-frame refresh. | Medium (cost is estimated, not profiled) |
| R4-C3 | LOW | UfoUI.luau:1133-1141 (`U.toast`) | Two real events with the same text inside 4 s: for example two wheel spins won with the same prize ("You got +$500!"), or two quick sells of the same value ("Sold 1 pet for $X"), or Mega +9 bought twice. | `toastSeen[text]` suppresses an identical toast for 4 s (the 2026-10-19 "one state gives one line" fix). The second real event shows no toast at all. The sound and the numbers still update, so nothing is lost; it is only a missing confirmation line. Normal wheel spins are further apart than 4 s (`SPIN_SECONDS` plus the 3 s client lock), so this needs fast repeat actions. | Medium (rare) |

## Corner checklist (R4)

| Corner | Result |
|---|---|
| Windows opened during a run | Still no reachable path. Fx "Wheel" is now gated (C3-9). The Offline reopen is gated on `U.mode == "Lobby"`, and the HUD mode handler closes every window when the mode leaves Lobby (UfoHud.luau:1961-1965). Stand, Fuse and FreeRewards circles check `busy()` (run state, training). |
| Offline "Hey!" vs other windows | A stand circle, Shop or Pets window sets `openName`, so the reopen waits. Leaving the circle runs `U.open(nil)` only when the circle's own window is still the open one (UfoStands.luau:569), so a "Hey!" that replaced it stays. Fine. |
| Rotate phone / resize | Re-fit paths all hooked (C3-1, Wheel, `fitStick` Position hook, `fitLeft` / `fitTop` size hooks). Same as R3. |
| Connections | Every `:Connect` in UfoUI, UfoUIWindow, UfoWheel, UfoPlace, UfoVip, UfoStands, UfoFuse, UfoFreeRewards is either per-instance (dies with it), cleaned (`G.stop` disconnects `conns`; the prompt handler disconnects c0-c3), or session-long on purpose. The new C3-1 and C3-2 listeners are session-long and single. |
| Loops | Every `while true` in the client UI files has either session life or an instance exit (`head.Parent` in Online, `l.Parent` in `TS.push`). No loop without a wait. |
| Nil checks | No `FindFirstChild(...)` result used without a guard in UfoPlace, UfoHatch, UfoPlot (offline / banner), UfoStands, UfoFuse, UfoFreeRewards, UfoVip, UfoClient (guide, tutorial). `U.S.<table>[...]` reads all have an `or {}` or a type guard (grep of every `U.S.X.Y` form: only `UfoUI.luau:788` and `UfoInventory.luau:28`, both guarded by the line before). |
| Numbers shown | Index CLAIM ALL uses `I.reward` per found-unclaimed species, the same rule the server pays. Rebirth bar uses `RebirthNeed` / `Thrust` from State. Daily and Playtime footers use `U.now()` (server clock). `U.hms` / `U.dhm` floor and clamp at 0; they would throw only on `math.huge` (no caller passes it). |
| Owner removals | None of the client files draws or opens Quests, Mails, the pencil, a podium, the Money Boost row, a next-event timer, the UFO under-glow, overhead egg text or wheel lights. The "Online" window still exists in UfoSocial but nothing opens it and the server refuses its claim (R2-E4). |
| Gamepad | `firstButton` / `Paid` correct. R3 C3-4 (cursor jumps to the first button after a redraw) and C3-5 (B does not close the Pets panel or a reveal) are not changed by 07a1373; still open, not re-argued. |

## Still open from earlier rounds (not changed, not re-argued)

R2 C2-2 (`toastSeen` never pruned, UfoUI.luau:1133), R2 C2-3 (`livePrice` never reset on a failed lookup), R2 C2-6 (plug-in yield before the State hookup), R3 C3-4, C3-5, C3-6 (HUD grid at 480x320 shrinks to about 0.39 of design because the income tag added 26 design px), C3-7 residual (Index short line width, needs ui-checker), C3-10 (`U.whole` past 1e18), C3-11 (Run text sizes frozen at build).

## Not covered

- Real device rendering and measured text widths: the roblox-ui-checker was not run, so every layout number above is hand arithmetic.
- UfoShop (reveal paths), UfoTrade, UfoHelperUI, UfoTrain and UfoEventFx bodies were skimmed for loops and connections only, not read line by line this round.
- Server halves of every Act (areas B, D, E).

## Fix table (suggested owners, for the verifier / fixers)

| group | files | rows |
|---|---|---|
| Plot client | UfoPlot.luau (`claimedAt` guard: skip the reopen for about 2 s after a claim tap, or until `OfflineCash` changes); UfoUIWindow.luau:370 (dim tap ignores `U.NOCLOSE[U.openName]`) | R4-C1 |
| Place | UfoPlace.luau (cache `rects` / `boxes` for the life of one ghost session) | R4-C2 |
| UI kit | UfoUI.luau (`U.toast`: let a repeat through after about 1.5 s, or key the dedupe on text plus a caller flag) | R4-C3 |
