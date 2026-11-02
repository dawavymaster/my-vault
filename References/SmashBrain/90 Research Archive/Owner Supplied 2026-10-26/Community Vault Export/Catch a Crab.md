> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab 🦀

New game (started 2026-10-04). Swoozy Games (group 33045014). **Place 130687795450001, universe 10769369771.** Max players 8. Studio window title: "Catch A Crab [🦀] - Roblox Studio".
Only this game in the Catch a Crab chat - never touch [[Build a Nest]] or [[+1 Anime Awakening]].

- Brief: Catch a Crab - Claude Brief · Spec: 2026-10-04-catch-a-crab-design · Plan: 2026-10-04-catch-a-crab-plan
- Admins: owner 3744109040 + B13 352164159 (`C.Admins` in CrabConfig + SERVER_ADMINS in CrabServer).
- Files: `.tools/CatchACrab/` - `CrabConfig.luau` (ReplicatedStorage.CrabConfig: layout, zones, `C.CrabParts` crab shape), `CrabWorldBuilder.luau` (rebuilds Workspace.World).

## Map (v1, 2026-10-04)
- Hub: grass strip x -40..40, z -132..132, invisible spawn at (0, 0, 30), King Crab (Mythic, scale 5, gold crown) on a stepped rock at z -100 facing spawn.
- 8 plots: Plot1-4 on +x (z -96, -32, 32, 96), Plot5-8 on -x. Each = sand beach (40 deep x 56 wide, checker) + ocean (5 zones x 24 long) + hut/dock on the right side when facing the sea + owner sign at the back facing the hub.
- Zones (40 studs each, ocean x 80..280): Shallows (free), Rock Pools $150, Seaweed $1.5K, Shipwreck $15K, King's Rock $150K. Floors step down -1.0 / -1.6 / -2.2 / -2.8 / -3.4 (wading); one see-through water surface at y -0.2. Each zone 2-5 has a buoy rope, an invisible `Gate` wall and a price `Sign`.
- Rock dividers (8 wide, top 1.75) between plots, end wall at the far end of each ocean.
- Contract: `World.Plots.PlotN{Beach, SpawnPoint, OwnerSign{Board}, Hut{Counter}, Dock, Ocean{ZoneK{Floor, Gate, Sign}}}` attributes Index/Side; `World.Hub{Spawn, KingCrab}`.
- ~1,210 parts. Builder never touches Lighting (owner's Simulator preset). Sea = SmoothPlastic deep blue, 2048 wide.
- Published: v4 + v5 (2026-10-04 17:11 UTC), privacy Private, Max Players 8.

## Systems (v7, 2026-10-04)
- Files: `CrabConfig.luau` (layout, zones, crabs, rarities, buckets, `C.CrabParts` / `C.BucketParts` shapes, `C.Icons`, `C.PickCrab`, `C.ZoneOdds`, `C.PerSec`, `C.Short`), `CrabServer.luau` (ServerScriptService), `CrabClient.luau` (StarterPlayerScripts LocalScript) + ModuleScripts `UI` (`ClientUI.luau`, house-style kit, windows, prompts, fit) and `Crabs` (`ClientCrabs.luau`, drawing/walking/swing).
- Remotes `ReplicatedStorage.CrabRemotes`: Act (client->server: Hold, Grab, BuyZone, BuyBucket, Tut), Fx (server->client: Grab, Caught, Msg, Zone, Bucket, OpenHut), Crabs (server->owner: list of {id, kind, x, y, z}).
- Player attributes: Cash, PerSec, Bucket, Zones, Tut, BucketJson, IndexJson, Plot, Loaded. leaderstats "Cash/s".
- Plot attributes: Owner (UserId). Gate parts open per owned zone; price sign hides when the zone is open; prompts: OpenPrompt (zone signs), ShopPrompt (hut counter).
- Test hook `ServerStorage.CrabTest` (Studio only): selftest / get / cash n / give id / reset / act name ... / crabs / home. Selftest 23 checks.
- Economy (first pass, PaceBot later): zone crabs $1-8/s, $5-30, $25-160, $120-900, $600-10K; zones $150 / $1.5K / $15K / $150K; buckets 3/5/8/12/16/20 slots for $0/100/1K/10K/100K/1M; sell = 30 s of the crab's cash.
- Icons: outlined pictures (see [[Asset IDs]]), remake with `img/make_icons.py` after a model change.

## HUD + tutorial (v9)
- `ClientHud.luau` (ModuleScript CrabClient.Hud, called with U, Crabs, Act, Fx): left tiles, NEXT GOAL (ScreenGui CrabTop, TopbarSafeInsets), windows Index / Codes / Settings, confetti, tutorial (Tut 0 grab, 1 tap bucket, 2 fill + open Rock Pools, 9 done).
- Server: handlers Home / Code / Setting / Opened / Tut, per-action COOLDOWN table, profile Codes + Settings.Sfx, `C.Codes` + `C.CodeKey` in config. Selftest 27 checks.

## Crab stall (v10)
- World: `Plot.Stall` {StallCounter (SellPrompt), Tray, CustomerSpot, SaleSign} at plot frame (X -12, Z 28), counter facing the path (`C.Layout.Stall`).
- Server: profile `Stall` (crab ids, max `C.StallSlots` 6) + `Sold`; `fillStall`, `buyOne` (best-paying first, pays the crab's `Price`), `drawStall` (mini crabs on the tray), customer loop (`C.CustomerEvery` 8 s, one per stall, Workspace.Customers), `friendsOf` + `looks` cache. Player attribute `StallJson`. leaderstats `Cash`.
- Fx: Stocked, Sold (kind, price, name). Test hook: `stock`.

## Robux (v11)
- Prices + ids: [[Catch a Crab Robux]]. Client module `ClientShop.luau` (CrabClient.Shop). Server: `has`, `luckOf`, `multOf`, `slotsOf`, `customerEvery`, `grantProduct`, `giveGift`, `processReceipt`, `handlers.Robux` / `handlers.Gift`, Auto Catch loop. Player attributes: Slots, Luck, Mult, VIP, GoldenCrab, NoRandom, PassesJson, BoostsJson, StarterUntil; RS attribute ServerLuckUntil.

## Skill tree (v12)
- 20 skills in `C.Skills` (CrabConfig: Q/R hex coordinates, Parent, Stat, Cost). Server: `BuySkill` + effect helpers (luckOf, multOf, slotsOf, stallSlotsOf, walkSpeedOf, shinyChance, customerEvery). Client: `CrabClient.Skills` (ClientSkills.luau).
- Profile `Skills` (kept forever, also through rebirth). Shiny crabs: id "<Id>:Shiny", 2x price, base chance 2% once unlocked.
- Studio test hooks: CrabSkills gui attributes `TestOpen` (true/false) and `TestTip` (skill id).

## Rebirth + Index milestones (v17)
- `C.RebirthGoal(r) = 1M x 3^r`, `C.RebirthMult(r) = 1 + 0.5r`, `C.Beaches` (Name, Floors, Wet, Accent, Leaf), `C.IndexMilestones`, `C.IndexTotal = 30`. Server `handlers.Rebirth`, `applyBeach(plot, rebirths, name)`.
- Owner tutorial test: `FLAGS` store key "tt<userId>" (false = off); profile `Test = true` is never saved.

## Analytics (v28)
Funnels: Catch, Sell, Shop, Gift, Hut, Skills, Rebirth, Daily, Quest, Progress (+ onboarding). `funnel(p, name, step, stepName, session?)` in CrabServer: step 1 opens a new run. Full list at the top of the funnel function.

## Community
Discord: https://discord.gg/pXbaN3YQa (was usnCCgAfu) (game Social Link "Join our Discord!").

See also: Catch a Crab Hub (diagrams, timeline, gallery) · [[Swoozy HQ]]
