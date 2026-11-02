> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roll a Lumberjack

Swoozy Games' next game. Roll a Fisherman format + 3 changes: collectible trees with weather mutations and set bonuses, a log cabin that grows, and Lumberjack Games (Giant Redwood every 15 min + crosscut saw co-op).

- Place 116451001007692, universe 10769445920, group Swoozy Games 33045014 (same group as Build a Nest, so its uploaded icons + sounds load here). Studio window "Roll A Lumberjack[🪓]".
- Admins: owner 3744109040, B13 352164159 (C.Admins + SERVER_ADMINS).
- Plan (approved 2026-10-05): 2026-10-04-roll-a-lumberjack-plan. Published place v9 (Private): steps 1-5 + the owner's Roll a Fisher reference rework (roll station with 3 podiums + pity, per-tree collect pads, catalog-dressed R6 lumberjacks with chop/idle animation, top-band tutorial, reference loading screen, music 1840684208). Shop done (place v11). Step 8 retention + leaderboards + polish done, Games switched off (place v12). Owner fix list: loading hero, black silhouettes, stances, chops that hit, podium "?", badges, side buys, sliders (place v13, Max Players 6). Step 9: admin panel (owner + B13, both locks) + reviewer audit fixes. Next: 9 admin, 10 icon + thumbnails.
- Look rules from the owner's references: [[Reference Images]] (Roll a Lumberjack section). Outfits: `C.Outfits` (catalog ids) -> server templates ReplicatedStorage.LumberRigs -> `C.BuildRig(id, scale, silhouette)`.

## Files (`.tools/RollALumberjack/`)
- `LumberConfig.luau` -> ReplicatedStorage.LumberConfig: all data + pure math + blocky shapes (`C.JackParts(id, s)`, `C.TreeParts(key, s)`).
- `LumberServer.luau` -> ServerScriptService.LumberServer.
- `LumberClient.luau` -> StarterPlayerScripts.LumberClient with ModuleScripts `UI` (`LumberUI.luau`, the Catch a Crab UI kit + icon-pack table `U.ICON`), `World` (`LumberWorld.luau`, client-side looks), `Hud` (`LumberHud.luau`: left tiles `H.leftTile`, Rebirth window + shop), `Weather` (`LumberWeather.luau`), `Index` (`LumberIndex.luau`), `Games` (`LumberGames.luau`).
- `LumberWorldBuilder.luau`: rebuilds Workspace.World (run in Edit).
- `Install.luau`: the installer (serve .tools on 8766, run it in Edit; `WORLD = true` also rebuilds the map).

## How it works
- Clock (same in every server): Games at :00/:15/:30/:45 (2 min, server `startGames/endGames`, RS GamesLive/GamesEnds/GamesHP/GamesMax/NextGames/SawOn), weather at +7:30 (3 min, RS Weather/WeatherUntil/NextWeather). Studio hooks `games <secs>`, `weather <Id> <secs>`.
- Rebirth: cabin done + `C.RebirthCash(r)`; keeps best lumberjack + trees; tokens r; Rebirth Shop `C.Upgrades` (`C.UpgradeBonus`). Index: `C.IndexList` (71), milestones auto-applied (`addIndex`).
- Profile: Cash, Pile (cash waiting on the log pile), Jacks (slot i = lumberjack i, no gaps), Trees (12 tree keys like "Oak" / "Oak:Snowy" - rare trees are saved), Offer (podium), Rolls, Bought, Logs (this rebirth, builds the cabin), Rebirths, Index ("J:Id", "T:Id"), Tut, Onb.
- Chop loop (server, 10 Hz): per slot state idle / chop (FallAt = HP / speed) / grow (ReadyAt = Regrow). TIMBER pays `C.TimberCash` x multOf into the Pile, adds logs, sets tree attr FellAt; the client animates. Tree model attrs ChopStart / FallAt / Set / GrowAt; jack attrs Chopping / Set / Scale.
- Cabin: `cabinSpecs(rebirths)` in the server (logs, door, window, roof, chimney, porch); parts are created in order as logs arrive (client drops each in). Bigger after rebirth (W 20 + 4r, D 14 + 2r, up to r = 3).
- Slots = `C.SlotsFor(rebirths, cabinLevel)`: 3 + rebirths (max +3) + cabin pieces, max 12.
- Economy (tuned with a sim + PaceBot): tier Power 1/3/9/27/80/250/1000, Speed 1-2.5, Price 20/150/1K/6K/35K/200K/2M (x V 1/1.15/1.3 inside a tier). Trees: Oak $10 per TIMBER (6 HP) up to Rainbow $1,800 (20 HP). Rebirth $50K x 4^r with the cabin done.
- Test hook (Studio): `ServerStorage.LumberTest:Invoke(cmd, ...)`: selftest, pace <speed> <minutes> (PaceBot, writes ServerStorage.PaceLog), give <id>, tree <slot> <key>, logs <n>, cash <n>, collect, offline <secs>, speed <k>, reset, act <handler> ..., get.
- Analytics: onboarding Joined > FirstRoll > FirstJack > FirstTimber > FirstCollect > SecondJack > TutorialDone > CabinFloor1 > FirstRebirth. Recurring funnels: Roll (Rolled > Hired), Rebirth (Opened > Rebirthed), Games (Joined > Felled/TimeUp). Custom: Rolled (tier), TreeNew, Mutation, CabinPiece, IndexMilestone, Rebirth, Upgrade_*, FirstGames, SawCoop, RedwoodFelled/Failed, OfflineEarned, Opened*, ExploitBan. Economy: Timber / Offline / Games sources, Hire / Rebirth sinks.

Related: [[Ideas/Roll a Lumberjack]] · [[Roll a Lumberjack Starter Prompt]] · [[Build a Nest - Claude Playbook]] · [[Design Rules]] · [[Lessons Learned]] · [[Open Items]]

## Shop + spots (v11)
- `C.Passes` / `C.Products` (ids, prices, icons, Boost / CashMult / Weather), `C.BagCash(r)` = 8% of the rebirth goal, `C.DealOf(day)`, `C.SlotPrice(r, bought)`, `C.SlotsFor(r, bought, pass)`.
- Server: `grantProduct`, `giveGift` (+ GIFTS store, gift locks), `processReceipt` (once per PurchaseId, granted only after a save), `joinRobux` (UserOwnsGamePassAsync, PolicyService, waiting gifts), `handlers.Robux / Gift / UnlockSlot`, Auto Collect loop, bought weather (RS BoughtWeather / BoughtWeatherUntil). Shout topic LumberShout(_Studio).
- Client `LumberShop.luau`: Shop + Gift windows, thank-you card, rainbow chat, VIP tag, Get the Rest, boost timers, side offer, menu rainbow line.

- See also: Roll a Lumberjack Hub (diagrams, timeline, gallery) · [[Swoozy HQ]]
