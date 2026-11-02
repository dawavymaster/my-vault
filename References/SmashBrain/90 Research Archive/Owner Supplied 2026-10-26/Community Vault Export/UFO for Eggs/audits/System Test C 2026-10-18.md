> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# System Test C 2026-10-18 (data, multiplayer, exploits)

Studio: Ufo For Eggs (placeId 119930753740257), Edit install 55 files, Play server session. Lock taken and released by seat system-test-c.

## 1. Saves
- Selftest: PASS 592 in a fresh Play session (VERIFIED Studio). First run after reinstall showed 7 FAILs (Plot BiggerPen / Active / gift row); not reproduced on the fresh session that followed. Cause not found: UNVERIFIED.
- Selftest FAIL fixed: "rewards: quest claims only when done" compared only Coins/Gems/Items, which missed the Buy5 Boost reward (trainer-removal change). Snapshot now the whole profile. Code: UfoRewardsServer.luau (F.selftests.Rewards).
- Migration fixture added: UfoPlotServer.luau P.petTests. Old-shape save with TrainLv/TrainSec/Training, pre-weight animals, Weight "heavy", Gender "X", NaN FlightSpeed. Fill gives valid values, keeps upgrade levels, is idempotent. VERIFIED (selftest PASS 592 includes it).
- Save-size guard: `vis savefill` sets SaveFull=true, `savefill:off` clears it. VERIFIED Studio.
- Rejoin persistence (stop Play, Play again): animals kept with Weight and Gender (6 animals, identical values), Thrust 15, Tut 11, 7 pending eggs kept; coins 47,108 to 191,377 (offline income on join). VERIFIED Studio. Egg positions and placed-egg positions NOT compared. Index, quests, wheel timer, tokens, passes and gift credits NOT compared: UNVERIFIED.
- BindToClose: code order reviewed (UfoServer.luau, leaveSave then wait closeWait). Real server shutdown not simulated: ASSUMED.

## 2. Multiplayer
- Not run. The MCP exposes one Studio datamodel (Edit / Server / Client of one player). No Test > Clients and Servers session and no server bridge with 2-3 players. Plot assignment, cross-plot placement, trading/gifting, leaderboards, guardian targeting and leave/rejoin plot release: UNVERIFIED.

## 3. Exploits
- Act fuzz (local/system_test_c_fuzz.luau, run in Play via ServerStorage.UfoTest "act"): 1196 calls over 52 kinds (every Act handler, junk kinds, "", "__index", "constructor"), with bad types, NaN, inf, 1e308, 2^53, tables, foreign user ids. 0 errors escaped, 0 findings: Coins, Gems and Xp never negative or NaN. FUZZ PASS (VERIFIED Studio).
- Not covered: real remote burst (the seam calls handlers directly, bypassing the 60/s limit and cooldowns), unknown-kind drop through the remote (UnknownAct path), and auto-ban thresholds on the live server (Studio records only). Admin junk recorded "anti-cheat 1 admin command as a non-admin" (Studio, no ban). UNVERIFIED for the live remote path.

## Changes
- UfoRewardsServer.luau: selftest snapshot (see above).
- UfoPlotServer.luau: migration fixture (P.petTests only, other seat's penclear hunk not staged).
- local/system_test_c_fuzz.luau: new Act fuzz script.

## Open
- Multiplayer (2-3 clients) and remote-level exploit checks need a multi-client Studio run.
- Unexplained 7 FAILs on the first selftest after reinstall (see Saves).
