> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Build a Nest v2 (Racetrack-style) Implementation Plan

> Updated 2026-10-03: Mega Nest is cut. Personal nest only. Do not build the Mega Nest items in this 2026-10-02 plan.


> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans (the owner asked for it to be built now and wants to see the result, so it runs natively in this session). Steps use checkbox (`- [ ]`) syntax.

**Goal:** Turn Build a Nest into a "build piece by piece, cash per second" tycoon with birds: own plot, nest pieces stacked on a grid, collect cash, one obvious upgrade, a 5-minute restock shop, offline cash, rebirth that grows the plot, codes, and friend boost. A server-wide Mega Nest was in this plan and is cut. Personal nest only. Do not build it.

**Architecture:** 3 Roblox scripts, same as v1. `NestConfig` (shared numbers + pure math), `NestServer` (all state, saving, validation), `NestClient` (HUD, build/pickup mode, tutorial spotlight, visuals). The world builder (`NestWorldBuilder.luau`) keeps the 6-plot hub layout and adds a build grid, collect pad and UPGRADES sign spot per plot. State replicates through attributes (simple values) plus one JSON attribute per player for the nest grid/inventory. The client never decides anything.

**Tech Stack:** Luau, Roblox DataStoreService (UpdateAsync + session lock), Studio MCP for install/testing, house style (Studs, FredokaOne, Simulator Icon Pack).

**Spec:** Build a Nest - Racetrack-Style Spec (+ Reference Images Build a Racetrack)

## Global Constraints
- Copy the layout, not the theme: no chicken, cars or track. Birds and nests only.
- Always on screen: Nests, Home, Leaderboards (top) · Store, Rebirth, Codes (left) · Cash counter + "+10% cash per friend" (bottom left) · Build + Pickup (bottom middle).
- First reward under 30 s. One obvious next buy (the UPGRADES sign), not a menu.
- Rebirth keeps the nest (height) and best bird look; it expands the plot.
- Skip: combat, trading, voice chat. Server size 6 (6 plots).
- Kid copy: grade-3, one action per line. Honest numbers. No paid random items. Robux items say what you get.
- House style: square gradient tiles, dark outline, FredokaOne, faint studs, Simulator Icon Pack icons.
- Save: new store `BuildANest_Profiles_v2` (v1 was never published - no migration needed), session lock, UpdateAsync, a failed load kicks.

## Review Focus
1. Placing on a full cell or a cell outside the current grid size, or placing a piece you don't own → the server must refuse (test in selftest).
2. A rejoin after hours away → offline cash is capped (8 h) and lands in Pending, not lost (selftest: offline math).
3. Rebirth with too little cash, or at max size → refused. Rebirth keeps the grid and pieces (selftest).
4. The restock window rolling over while the shop is open → stock refreshes and the client updates (timer driven from a server attribute).
5. Phone taps in build mode → cells big enough to tap; the camera drag must not place a piece (only a quick tap places).

---

### Task 1: Config + pure math (NestConfig)
**Files:** rewrite `.tools/BuildANest/NestConfig.luau`
**Produces:** `C.Pieces` (array of {Id, Name, Price, Income, Height, Color, Neon?, StockMin, StockMax, Chance}), `C.PieceById`, `C.GridSize(rebirths)`, `C.MaxStack(rebirths)`, `C.RebirthCost(rebirths)`, `C.Multiplier(p: {Rebirths, FriendCount, Owns2x, Boost})`, `C.Income(grid, mult)`, `C.NestHeight(grid)`, `C.Offline(seconds, perSec)`, `C.RestockSeconds = 300`, `C.Codes`, `C.MegaGoal(players, fills)`.
- [ ] Write the numbers. 8 pieces: Twig $50 +$2/s · Straw $300 +$8/s · Mud $1.5K +$30/s · Leaf $8K +$120/s · Feather $50K +$600/s · Golden $400K +$4K/s · Crystal $3M +$30K/s · Rainbow $25M +$250K/s.
- [ ] Grid 3x3 → +1 per rebirth (max 6x6). Max stack 4 + 2 per rebirth. Rebirth cost $250K x 6^rebirths. +50% cash per rebirth. Friends +10% each.

### Task 2: Server (NestServer)
**Files:** rewrite `.tools/BuildANest/NestServer.luau`
**Consumes:** Task 1. **Produces:** remotes `NestNet.Action` (Collect, BuyPiece id, BuyNext, Place cellKey id, Pickup cellKey, Rebirth, Code text, Home), `NestNet.Fx`; player attributes Cash, Pending, PerSec, Rebirths, BestTier, Height, Friends, Collected, NestJson (inventory + grid); RS attributes MegaProgress/MegaGoal/BoostUntil/RestockAt/StockJson; Studio hook `ServerStorage.NestTest` (cash, act, selftest, get).
- [ ] Profiles (v2 store, lock, autosave, leave-save race fix from the v1 review).
- [ ] Income every second → Pending (with multiplier and friend boost). Mega Nest progress += income. CUT 2026-10-03: do not build Mega Nest. Fill → 2x for 60 s + golden egg rain.
- [ ] Collect via the pad touch + Action. First join starts with $100 Pending (the first collect is an instant jump).
- [ ] Offline: Pending += Offline(now - LastSeen, perSec), capped at 8 h.
- [ ] Shop: global restock every 300 s (per-player stock left per window). BuyNext = the cheapest piece you can't yet place many of (the UPGRADES sign's "one next buy").
- [ ] Place/Pickup with full validation. Rebuild the nest model: rings stacked per cell, birds sitting on the stack tops (1 + pieces/2, max 24), bird color = BestTier.
- [ ] Rebirth: cost check, grid +1, keep pieces, Cash/Pending = 0.
- [ ] Codes (one per player). Friend count on join/leave. Home teleport.
- [ ] UPGRADES sign (SurfaceGui updated by the server) + Collect sign.
- [ ] selftest: placement rules, offline cap, rebirth rules, income math.

### Task 3: World (NestWorldBuilder)
**Files:** modify `.tools/NestWorldBuilder.luau`
- [ ] Per plot: BuildArea (grid origin + max 6x6 cells), CollectPad, UpgradeSpot, Stand facing the nest. Remove the big plot tree (the nest is the hero now). Keep the hub. Mega Nest is cut 2026-10-03. Do not keep or build it.

### Task 4: Client (NestClient)
**Files:** rewrite `.tools/BuildANest/NestClient.luau`
- [ ] HUD layout per the Global Constraints. Panels: Nests (restock shop with timer + stock), Store (Robux: 2x Cash pass, Restock Now), Rebirth (cost, what you keep, what you get), Codes (textbox), Leaderboards (server players by $/s and height).
- [ ] Build mode: inventory bar, glowing cells, a quick tap places. Pickup mode: a tap takes the top piece back.
- [ ] Tutorial spotlight: dim everything except the target button + a big bottom sentence. Steps: Collect your cash → Buy at UPGRADES → Tap Build → Tap a glowing spot → done.
- [ ] Cash counts up, a "$+X" pop on collect, "$2/s" style per-second display.

### Task 5: Install, test, review, vault
- [ ] Install via the local http server. Run selftest. Play the first 30 s as a player and check it's under 30 s. Screenshots.
- [ ] Run the roblox-reviewer agent and fix Critical/High.
- [ ] Vault: the Build a Nest page, Changelog, Lessons.
