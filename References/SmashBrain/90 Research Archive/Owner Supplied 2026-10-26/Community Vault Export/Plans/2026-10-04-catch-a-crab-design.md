> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Catch a Crab 🦀 - Design Spec (2026-10-04)

Status: **waiting for owner review**. Brief: Catch a Crab - Claude Brief. Request: 2026-10-04.
Group: Swoozy Games. Place/universe id: not made yet. Max players: **8**. Only this game - never touch Build a Nest or +1 Anime Awakening.

**Fantasy:** I grab crabs off the beach and the rarest one fills my bucket with cash.

## 1. Map
- **Hub island** in the middle: spawn (invisible, flush), 3 leaderboards, and the giant **King Crab** (Mythic) on a rock - visible from spawn and from every plot. It is a real crab you can catch in Zone 5.
- **8 plots** around the hub like an octagon, each a small slice that faces out to sea. Plot ~56 studs wide:
  - **Beach** (~56 x 36): sand, your owner sign, a path from the hub.
  - **Hut + dock** off to one side of the beach (same spot on every plot): the shop for buckets and gear. Walk onto the dock, the prompt opens the Hut Shop.
  - **Ocean** (~56 x 120) straight out from the beach, split into **5 zones** by buoy ropes: Shallows, Rock Pools, Seaweed, Shipwreck, King's Rock. The water gets deeper and the crabs rarer the further you go.
- Water: the player **wades** (walks on the sea floor, water up to the waist), never swims. Water surface = see-through, non-collide, no shadow; floor steps down gently.
- Plots are split by reef/rock walls so oceans never merge. Zone ropes are a gate until bought (buoy gate + price sign; buy with cash at the rope).
- Builder: `.tools/CatchACrab/CrabWorldBuilder.luau` rebuilds `Workspace.World` from one plot function (like NestWorldBuilder). Studs look, no overlaps, `MapAudit.luau` after every build.

## 2. Core loop (first cash under 10 s)
1. Spawn -> walk 3 s to your beach -> crabs in the Shallows right at the water's edge.
2. Walk up to a crab, **E / tap "GRAB"**.
3. **Grab animation (~0.8 s total):** bucket swings from your back to your hand (0.25 s), the crab hops in (0.3 s), bucket swings back (0.25 s). You can keep walking during it. Rare+ crabs need a short hold (fill ring 0.5-1.5 s); Epic+ scuttle away a little when you get close.
4. Cash ticks from the bucket every second. Crabs poke out of the bucket on your back (best 3 shown).
5. Walk further out (buy the next zone) for bigger crabs.
- **Bucket full:** a better crab swaps out your weakest (sold for cash); a worse crab is sold straight away with a "+$" pop. "KEEP BEST" in the bucket menu. Never stuck.

## 3. Crabs
- Rarities: Common, Uncommon, Rare, Epic, Legendary, Mythic + one **Secret** (1 in 1,000,000). Each zone has its own list; each beach (rebirth) has a new set of ~10.
- Built from parts in code (blocky, faint studs), one shape source for the world crab, bucket crab and Index icon (ViewportFrame). Each crab its own silhouette (claw size, shell shape, eyes on stalks...).
- Money: $/s per crab, steps of about 4-10x between zones and beaches (Lessons: no big jumps).
- Odds shown in the Index (with your luck). Paid luck is blocked for PolicyService-restricted players.

## 4. Spawning + security
- **Crabs are per player**: the server keeps each player's crab list (id, kind, zone, spawn point, seed). Up to ~6 per opened zone, respawn 3-5 s after a grab. The client draws them and wanders them inside a small radius from the seed.
- `Grab(crabId)`: server checks the crab exists and is yours, the zone is opened, you're within (wander radius + 10) studs, cooldown 0.4 s, hold time for Rare+. Then it adds the crab. Client never sends money, kind or zone.
- Every remote: type checks, rate limit, ownership. Admin powers: `C.Admins` + `SERVER_ADMINS` (two locks), owner 3744109040 (+ B13 352164159 if you want, ask).

## 5. Hut Shop (cash, on the dock)
- **Buckets:** Sand Pail (3) -> Tin (5) -> Wooden (8) -> Rope (12) -> Golden (16) -> Treasure Chest (20). Slots + offline hours grow with tier. Model on your back changes.
- **Gloves:** shorter hold time on rare crabs.
- **Flippers:** wade faster.
- **Bait (cash):** 5 min of 1.5x luck - the free version of Lucky Bait.

## 6. Rebirth
- Needs all 5 zones open + a cash goal. Shown as 0-100% on the rebirth tile.
- **Keeps:** bucket tier, gloves/flippers, your best crab (it stays in the bucket), Index, passes.
- **Resets:** cash, zones, other crabs.
- **Gives:** next beach look + crab set (Sunny Shore -> Coral Cove -> Frosty Bay -> Lava Lagoon -> Candy Coast ...), cash x multiplier, **Shell Tokens** for the Upgrade Shop (luck, cash, walk speed, grab speed, offline).
- Robux rebirth skip only once the free rebirth is obvious (later).

## 7. Robux (managed pricing OFF, prices in `C.Robux`, thank-you card after every buy)
Passes (each also giftable, rainbow global chat line only for pass buys/gifts):
| Pass | R$ |
|---|---|
| Auto Catch (grabs the best crab near you every few s) | 149 |
| Bigger Bucket (+4 slots) | 99 |
| 2x Luck | 99 |
| 2x Cash | 149 |
| Fast Feet | 99 |
| VIP (+25% cash, 2x daily, rainbow tag) | 249 |

Small buys (dev products):
| Product | R$ |
|---|---|
| Free 2x Cash (rewarded ad) | 5 |
| 2x Cash 15 min | 6 |
| Lucky Bait 15 min (2x luck) | 9 |
| Super Bait 15 min (5x luck) | 19 |
| Daily Deal (real daily rotation) | 15 |
| Get the Rest (small gaps only, after tapping Buy) | 19 |
| Tiny Cash (grows with income) | 23 |
| Claim Offline x3 | 25 |
| Server Luck 15 min | 36 |
| Starter Pack (first 24 h, once: Rare crab + Lucky Bait + cash) | 36 |
| Golden Crab (one exclusive crab, not random) | 99 |
- No buy prompt before the first crab and first zone. Real odds, real timers, no fake limited offers.

## 8. Retention
- **Tutorial** (spotlight + bobbing arrow, one big line, Tap/Click wording): grab a crab -> see cash -> grab 4 more -> open the Rock Pools -> "Have fun!" confetti. Every step has a line for the unlucky case.
- Daily rewards (7 days, day 7 shown from day 1), Playtime gifts (12 cards, exclusive crab last), Daily quests (3 + all-done bonus).
- **Crab Index** with milestones 10/25/50/75/100% (mutations count; cosmetic at 50%, exclusive crab at 100%).
- **Tide weather** (same in every server, clock based, 15 min cycle, 3 min event): Low Tide (more Rare spawns), Storm (Shocked x3), Full Moon (Glowing x2), Rainbow (Rainbow x5). Crabs **caught** during an event can be mutated. Paid weather products later if wanted.
- Offline cash (bucket tier sets the hours). Friend boost + invite. Admin Abuse Saturday 18:00 UTC (3x luck + cash rain). Admin panel (messages, boosts, weather).
- One badge: Welcome.

## 9. Analytics
- Onboarding funnel: Joined, ReachedBeach, FirstGrab, FirstCash, FiveCrabs, FirstZone, TutorialDone, FirstBucket, FirstRebirth.
- Recurring funnels (10): Catch, Zone, Shop, Starter, Rebirth, Quest, Daily, Boost, Gift, Index.
- Economy events on every source (crab cash, sells, rewards, packs) and sink (zones, buckets, gear, bait).
- Custom events: RareCatch (by rarity), Mutation, WeatherSeen, IndexOpened, HutOpened, AdWatched, OfflineClaimed.

## 10. Code + tools
- `.tools/CatchACrab/`: `CrabConfig.luau` (shared ModuleScript), `CrabServer.luau`, client split from day one into `CrabClient.luau` + ModuleScripts (`UI`, `Windows`, `Crabs`, `Tutorial`, `Shop`, `Fx`) - stay under 200k chars and 200 locals.
- Saves: DataStore `CatchACrab_v1`, Studio `CatchACrab_Studio_v1`; MemoryStore/Messaging names get `_Studio` in Studio. Session lock, autosave 60 s, BindToClose.
- Test hook `ServerStorage.CrabTest` (Studio only): selftest / give / cash / act / reset / weather / clock. Selftest must pass before every publish. PaceBot copy for crab pace.
- Devices: PC, iphone_14, iphone_16_pro_max, ipad_9th_generation. Nothing under the top bar or joystick; phone windows ~90% wide.
- Install: serve `.tools` on 8766, Edit mode, HttpEnabled on -> GetAsync -> loadstring check -> .Source -> HttpEnabled off. Save + publish with SaveStudio.ps1, check saved-versions + privacy.

## 11. Build order (publish after each)
1. Map: hub, 8 plots, hut/dock, ocean zones (no scripts). Screenshots.
2. Core: crabs, grab + bucket animation, cash, zones, save/rejoin, selftest.
3. HUD + Hut Shop + tutorial.
4. Robux products/passes (Creator Hub) + thank-you card.
5. Rebirth + Upgrade Shop + Index.
6. Daily / playtime / quests / offline.
7. Tide weather + mutations + admin panel + Saturday event.
8. Analytics pass, phone/iPad pass, thumbnails + icon.

## Open questions
- Add B13 (352164159) as admin here too?
