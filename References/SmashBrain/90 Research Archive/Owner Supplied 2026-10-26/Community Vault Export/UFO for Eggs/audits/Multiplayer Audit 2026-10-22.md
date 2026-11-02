> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Multiplayer Audit 2026-10-22 (read-only, code reading only, nothing run in Studio)

Scope: `.tools\UFOForEggs` (UfoPlotServer, UfoRunServer / Phases / Carry, UfoGuardianServer, UfoRun, UfoPlot, UfoServer gifts + Friend Boost, UfoEventServer, UfoSocialServer, UfoVip). Security skill rules applied (server decides, client only draws).
All findings are UNVERIFIED in a 2-client Studio session unless stated.

Overall: the design is per player almost everywhere (runs, ghosts, guardians, parked UFOs, Fx are keyed by Player and sent with FireClient). Plot claim and release is synchronous (no yield between check and set), so two simultaneous joins cannot take one plot. The issues below are the gaps.

## Ranked findings

| # | Severity | Scenario | File:line | Fix |
|---|---|---|---|---|
| 1 | FIXED 2026-10-22 (P.hubSpawn/P.toHub: hub RespawnLocation on join, claim failure, release; plotless respawn moved to hub; selftest rows) - was MED-HIGH | Every plot "Spawn" is a Neutral, Enabled SpawnLocation. A player with no `RespawnLocation` (a 6th player when all plots are taken, or any character that spawns before the plot claim finishes) gets a RANDOM neutral spawn: can appear inside another player's pen. A plotless player also keeps respawning there. | UfoWorldBuilder.luau:1344-1346 (Neutral/Enabled), UfoPlotServer.luau:631-645 (claim fails, no fallback), :651 (release sets RespawnLocation nil) | In `P.claim` failure and `P.release`, set `p.RespawnLocation` to `World.SafeArea.Spawn` (hub). Or set the plot Spawn `Enabled = false` while unowned and true on `P.apply`. Hub spawn should stay the only unclaimed option. |
| 2 | FIXED 2026-10-22 (F.friendSet pushes on change; selftest) - was MED | Friend Boost pill goes stale. `F.friendRefresh` updates `F.friendN` for everyone on every join/leave but never calls `F.push`, so friends already in the server keep "Friend Boost +0%" (State.FriendBoost) until some unrelated push. Income itself is right (P.mult reads friendMult each tick). | UfoServer.luau:746-753 (no push), :886 (view field), UfoHud.luau:1301 | After a count changes in `friendRefresh`, `F.push(q)` when `F.friendN[q]` differs from the old value. |
| 3 | FIXED 2026-10-22 config side (C.SLICE.Plots = 6, C.MAX_PLAYERS = 6); Plot6 + 6th pad = world-builder TODO - was MED | Seat size vs plots mismatch: `C.SLICE.Plots = 5`, `C.MAX_PLAYERS = 5` (comment says Creator Hub, not read by code), but DECISIONS.md:51 and CONTRACT.md say 6 plots / Server Size 6. If Creator Hub is set to 6, player 6 has no plot: "Claim a plot first!" on every Board, income still runs (no plot needed), one-time toast only. | UfoConfig.luau:483, :1602; UfoPlotServer.luau:640-643 (toast once, `P.toldNoPlot`); UfoPlotServer.luau:2150-2170 (income needs no plot) | Owner to confirm Server Size 5 in Creator Hub. Optional: repeat the toast on Board refusal, and pause the 1 Hz income and offline credit for plotless players so a slot cannot be used as an AFK farm. |
| 4 | FIXED 2026-10-22 (CAST += Succeeded/Failed/Aborted/Delivering; selftest) - was LOW-MED | Other players' escape replica stays frozen after success or catch. Server only casts Boarding / Launching / Escaping / Idle (`CAST`); the client's `ENDS` set lists Succeeded / Failed / Delivering but those are never sent. The replica sits still at its last ghost position for the Delivering / Failed hold (about 2 s, up to END_HOLD) until the Idle cast. Late joiners (`F.runSnapshot`) also receive that stale Escaping state. | UfoRunServer.luau:26 (`CAST`), :166; UfoRun.luau:2265 (ENDS) | Add Succeeded, Failed, Aborted to `CAST` (client already drops them), or have `R.cast` send "Idle" when leaving Escaping. |
| 5 | FIXED 2026-10-22 (MessagingService UfoGiftWaiting ping -> F.claimGifts; fallback next join; buyer told; selftest) - was LOW | Gifts to a player who is online in ANOTHER server are only stored; they are read once at join (`GIFTS:GetAsync`). The recipient gets the pass only on the next join, no live message cross-server. | UfoServer.luau:1285-1286 (store), :1785-1806 (join read) | Acceptable; or poll Gifts_v1 every 60 s for online players, or add MessagingService "GiftWaiting" for that userId. Tell the buyer "they get it next time they join" in the thank-you text. |
| 6 | FIXED 2026-10-22 (storeIntent UpdateAsync never overwrites another target's open intent < 1 h; selftest) - was LOW | Gift intent key is `b<buyerId>:<passKey>`. After `C.GIFT_PENDING_S` (60 s) a buyer can open a second gift prompt for the same pass to a different player while the first receipt is unprocessed; the second `storeIntent` overwrites the first target, so the first receipt could credit the wrong person. | UfoServer.luau:1209-1212, :1325-1346 | Key intents by PurchaseId-free pair `b<buyer>:<key>:<toId>`, or refuse a new gift of the same pass while an intent for that pass exists. |
| 7 | LOW | Pen-gate, Equip Best pad hide: client cache is built once per plot and only rebuilt when a cached part leaves. With StreamingEnabled ON (currently held OFF, `H.STREAMING = false`) pad parts streaming in later on other plots would stay visible. A freshly built or re-dressed plot shows other players' pads for up to 1 s (1 Hz loop). | UfoPlot.luau:299-338 | Fine while streaming is OFF. If streaming is turned on, also hook `plot.DescendantAdded` for names in `EQ_NAMES`. |
| 8 | LOW | `Resync` (cooldown 2 s, client can send) re-sends `RunCasts`; for an Escaping cast `onCast` clears `g.buf`, so the other UFO hitches / snaps to its hover position once per Resync. | UfoRunServer.luau:559-564; UfoRun.luau:2280 (`table.clear(g.buf)`) | Skip `table.clear` when `g.state` is already Escaping with the same `startAt`. |
| 9 | FIXED 2026-10-22 (refresh generation, stale result ignored; 1 retry) - was LOW | Friend count race: two overlapping `friendRefresh` calls (several joins in a row) yield on `IsFriendsWith`; an older, lower count can be written last. One failed `IsFriendsWith` silently drops a friend until the next refresh. | UfoServer.luau:735-753 | Add a refresh generation counter; ignore stale results. Retry a failed call once. |
| 10 | LOW | Limited animal "Left" count is per server and polled every 60 s (`POLL_S`): two servers can both show "5 left" while 1 remains. The claim itself is safe (sharded UpdateAsync plus per-user marker). A crash between stock take and marker write can burn one unit (documented, accepted). | UfoEventServer.luau:431-453, :394-410 | None needed. Optionally poll faster when `Left <= 10`. |
| 11 | INFO | Trade is OFF (`C.Features.Trade = false`), so there is no live trade code path. Not audited for dupes. Audit UfoTradeServer before turning it on (two-sided confirm, item ownership recheck at confirm, profile save order). | UfoConfig.luau:447 | Audit at the gate. |
| 12 | INFO (Studio only) | Test hook `ServerStorage.UfoTest` always acts on `Players:GetPlayers()[1]`; `selftest` swaps that player's profile and sets the server-wide `ServerLuckUntil` to 0 for the duration. In a 2-client test it hits the wrong seat and briefly clears Server Luck for both. | UfoServer.luau:2248-2250, :2095, :2242 | Studio-only. Run selftests with ONE client connected, or let the hook take a userId. |

## Checked and fine (no action)
- Plot assign / release: `P.claim` / `P.release` have no yield between check and set; `firstFree` picks lowest free; a leaver's models, `RespawnLocation`, `PlotIndex` attr and `OwnerUserId` are cleared (`P.dress`). A waiting player is claimed by the 10 s scan (`P.scan`) or on the PlotBase added signal.
- Lanes: lane = the plot's pad `LaneIndex` (one pad per plot), so two launches cannot share a lane; lane spacing 40 vs `SCATTER.LATERAL = 30` keeps eggs/landings apart (landX clamp inside corridor).
- Guardian: `active[p]` keyed by Player; `escapeSample(p)` uses that player's server position; Snap goes only to that player (`snapR:FireClient(p)`); other players never see guardians (DECISIONS).
- Ghost buffer: indexes are unique per player (`R.ghostIndex`), freed at Idle and on leave; client drops them on Idle / Gone / PlayerRemoving.
- Fx "Hatch", "Planted", "Cash", "Wheel", "Fused", "Rebirthed" are FireClient to the owner. Only Shout (Epic+ hatch, gifts), Toast (Server Luck purchase) and Event go to everyone, by design.
- Carried-egg overhead tag: server creates CarryTag with `Enabled = false` (UfoRunCarry.luau:99), plus a client hide on every character (UfoRun.luau:2352).
- Equip Best pads of other plots: hidden client-side (UfoPlot.luau:299); the pad trigger only reads MY plot's pad.
- Ownership: PlaceEgg checks `P.ownerOf[i] == p` in `viaPrompt`; the Sell stall is a shared hub prompt that only opens the caller's own window.
- Server Luck: stored on ReplicatedStorage attr of THIS server only (not cross-server), stacks time for repeat buyers; buyer's name shown to everyone.
- Event schedule: derived from `F.now()` so every server shows the same event; `E.forced` is set only by Studio test commands.
- Leaderboards: per-player writes (only when changed, every 2 min and on leave), top 10 read every minute, own rank from top 100 per player via attributes (no shared global).
- Gifts: gift lock per (target, pass), same-server gift-race refund works, offline gift stored then "give, save, remove" on join.

## 2-client Studio test script (for the Studio seat)
Needs: Test > Local Server, 2 players (A, B). Stop Play when done. Studio lock rules apply. Do NOT run `selftest` during this (finding 12).

1. Join A, then B. Expect: A on Plot 1, B on Plot 2, each spawns inside their own start pen facing out (read Player attr PlotIndex on each).
2. B leaves, join B again. Expect: B gets a free plot, A's pen unchanged. Then, if possible, run 5 clients and add a 6th: confirm where the 6th spawns (finding 1) and what the toast says.
3. On A and B, look at the other plot: no EQUIP BEST pad, rails, posts or label visible within 1 s of load (finding 7). Own pad works: stand on it, toast shows.
4. Both players board and launch within 1 s of each other (Board on each). Expect: each sees own UFO fly from own pad, and the other player's replica in the other lane with a head-shot tag. Neither replica jumps lanes.
5. During both escapes, check guardian: A sees only A's guardian; chase on A does not affect B. Let A get caught, B succeed. Watch the other UFO at the moment the run ends: does it freeze for about 2 s (finding 4)?
6. B joins WHILE A is mid-escape. Expect: B sees A's replica (RunCasts snapshot) moving soon; not frozen at the start position.
7. A and B hatch eggs at the same time. Expect: only the owner sees the hatch popup and "Hatching!" label; the other sees "Ready!" tags; Epic+ shout appears for both.
8. Friends test: A and B friends on Roblox. Expect Friend Boost +10% pill on BOTH after B joins (finding 2: A's pill may not update). Check cash/s on both rises x1.1. B leaves: A's pill returns to +0%.
9. Settings: A turns "Show Others' Animals" off. Expect A sees none of B's pets, B still sees A's.
10. Gift: A buys a gift pass for B (Studio test purchase or `F.pendingGift` verb). Expect B gets the pass live and both see the Shout. Repeat with B not in the server: stored, claimed on B's next join.
11. Events: Studio `event` test cmd `Hatch2x` (as player 1 only): both clients show the banner and same end time. Join a third client late: banner appears at join.
12. Limited animal: both A and B reach the egg count, claim the limited animal at the same time with stock set to 1 (`C.RETENTION.LIMITED.STOCK`): exactly one gets it, the other sees "Sold out!".
13. Leaderboards: A earns cash/s; after 2 min the boards show A and B; both leave and rejoin: values persist, own rank row shows.
14. Quit B in the middle of a run (stop client). Expect: A's view shows B's replica removed (Gone), B's plot turns free and `Parked_<uid>` / `UFO_<uid>` models are gone from `workspace.Runtime`.

## Fix pass 2026-10-22 (server coder)
Rows 1, 2, 3 (config), 4, 5, 6, 9 FIXED (CHECK PASS; Studio UNVERIFIED). Not done: 7 (fine while streaming off), 8 (client UfoRun, not this seat), 10-12 (no action / Studio only). Row 3 extra (pause income for plotless players) not needed once Plot6 exists.

### World builder TODO for the 6th plot (UfoWorldBuilder + C.WORLD; not edited here)
1. `C.WORLD.LANES = 6` (builds Plot6 + Pad6; `M.laneX` / `M.plotCFrame` re-centre: no middle plot any more).
2. `LANE_SPACING` 30 -> 28 (or `CORRIDOR_HALF_WIDTH` >= 84): pads at +-14/42/70, outer pad edge 78 < 80.
3. `HUB_HALF_WIDTH` 258 -> >= 309 (plot centres +-51/153/255, outer max pen edge 303 + 6) and move the hub side walls / Backdrop terraces / leaderboard + Showcase spots out to match; or drop `PLOT_SPACING` (needs >= PEN_W + 6 = 102, so widening is the only way).
4. Plot6 like the others: tag `PlotBase`, attr `PlotIndex = 6`, `Spawn` SpawnLocation (Neutral, Enabled, in the start pen facing -Z), Cells, HatchSpot prompt, OwnerSign, nameplate, EQUIP BEST pad, chevrons `Chevrons.Plot6`, StartLine `Pad6` with `LaneIndex = 6`; Persistent streaming like Plot1..5.
5. local/run_tests.luau world checks: `mid = (LANES + 1) / 2` is 3.5 with 6 lanes - the "middle gate -> pad" and "gate inner side" checks need the two centre plots (3, 4) instead.
6. Then map checker + UI views from Plot1 and Plot6 spawns; `C.WORLD` comment block says 5 plots - update.

## V97 Studio run 2026-10-22 (world seat, Server & Clients, up to 7 clients)
- Row 3 world TODO DONE: C.WORLD.LANES 6, LANE_SPACING 28, HUB_HALF_WIDTH 309, Plot6 + Pad6 built; run_tests centre-plot checks use plots 3 / 4.
- Step 1 PASS: A Plot1 (-231,84), B Plot2 (-129,84), both facing -Z, RespawnLocation = own Plot Spawn.
- Step 2 PASS: A left, new clients took Plot1 (lowest free) then Plot3..6; 7th player (no plot) spawned at the hub SafeArea.Spawn (0,34) (row 1 VERIFIED). Plot6 claimed by player 6.
- Step 3 PASS: other plots' Equip pads LTM 1 + label hidden, own pad shown, on both clients (incl. Plot6).
- Step 4 PASS: both boarded together; each sees own UFO in own lane and the other's replica in its lane (x -70 / -42), no lane jumps.
- Step 5 PASS: each client sees only its own guardian. Tutorial run 1 cannot be caught (by design, TUT shield); run 2: A caught, B's view dropped A's replica at Failed with no ~2 s freeze (row 4 VERIFIED).
- Step 6 PASS: player 8 joined while player 4 hovered mid-escape: replica shown at once, moved when 4 held GO.
- Step 9 PASS: ShowOtherPets off -> 0 of 4 other animals visible; another client still saw them.
- Step 11 PASS: forced Hatch2x 5 min -> both clients "2x Hatch! 4:55" (same end time). Late-join banner UNVERIFIED.
- Step 13 PARTIAL: boards fill with all players (Studio names "..."); rejoin persistence UNVERIFIED.
- Step 14 PASS: A kicked mid-escape -> UFO_-1 / egg models gone from Runtime, Plot1 OwnerUserId 0, replica gone on B.
- Step 8 Friend Boost: UNVERIFIED (needs real Roblox friends).
- Steps 7 (simultaneous hatch), 10 (gift), 12 (limited stock race): UNVERIFIED (not run this turn).
