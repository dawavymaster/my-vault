---
title: "Dropper Game"
created: 2026-11-04
type: design
status: active
tags:
  - dropper
  - tycoon
  - luau
  - project
---

# Dropper Game

## TL;DR
- Standalone dropper / tycoon-lite game (separate from Driftwrights). Code in `Projects/Dropper/src`, Rojo file `Projects/Dropper/default.project.json`.
- The server owns everything: drop timer, ball value, arrival time, currency, purchases. Balls are **logical on the server** and **pooled visual parts on the client**.
- 3 Services (Data, Plot, Dropper) + 2 Controllers (Ball, Shop). Reuses vault `Maid`, `Logger`, `ErrorCodes` and both `Runtime` scripts.
- Built and playtested in Studio `Place1` on 2026-11-04 (4 plots, shop, floating text, upgrades, caps, unlocks, rate limit).
- Space Mining factory layer (§8): Combiner Forge (merge queue), Overclock & Heat, Splitter → Credits / Research Data.

## 1. Instance Hierarchy
```
ReplicatedStorage
  DropperConfig (ModuleScript)    upgrade catalog + all balance math (shared)
  DropperRemotes (ModuleScript)   remote registry
  DroneConfig (ModuleScript)      drone rarities, odds, boosts, boost math (shared)
  Maid, Logger, ErrorCodes        vault shared modules (src/shared)
  DropperNet (Folder, runtime)    BuyUpgrade, PurchaseResearchNode, GetResearchTree, Rebirth, EquipDrone, GetDrones,
                                  SalvageDrones, LevelUpDrone (RemoteFunctions)
                                  BallsSpawned, OreRouted, Overclock, DronesChanged, HeatOre, OreOvercharged (RemoteEvents)
ServerScriptService
  Runtime (Script)                loads Services: Init() all, then Start()
  OrePool (ModuleScript)          pooled server ore records + state machine (not a Service)
  Services (Folder)
    DataService                   only DataStore user: session lock, retry, autosave, BindToClose
    PlotService                   assigns tagged plots, owner sign, spawns character on plot
    DropperService                game loop, leaderstats, purchases, factory wiring
    ForgeService                  Combiner Forge: per-plot FIFO ring buffer, time-sliced merge thread
    HeatService                   Overclock intent, per-plot Heat, fixed 10 Hz tick, overheat halt
    SplitterService               tier routing to Path A / B, delayed rewards, OreRouted batches
    ResearchService               Research Tech Tree: prerequisites, RD purchase, effects, HasResearch / CanRebirth
    RebirthService                Rebirth: Supernova gate + Currency cost, reset run, permanent ore value bonus
    LaserService                  Overcharge Laser: grants the Tool each spawn, validates HeatOre, fires OreOvercharged
    DroneService                  Mining Drones: Drone Pod hatch (gacha), equip (max 3), salvage -> Scrap, level up, boosts
StarterPlayer.StarterPlayerScripts
  Runtime (LocalScript)           loads Controllers
  Controllers (Folder)
    BallController                pooled balls + routed ores, "+N" / "+N RD" floating text
    ShopController                currency counter, shop panel, buy requests
    FactoryController             Research Data counter, Heat bar, hold-to-Overclock button (V / R2)
    ResearchController            Research Terminal panel: node cards + connector lines (R / gamepad X)
    RebirthController             REBIRTH button (after Supernova Protocol) + confirm dialog
    DroneController               equipped drones follow every player (pooled anchored parts, lerped)
    DroneInventoryController      DRONES (G) hangar: cards, EQUIP/UNEQUIP, LV UP, SCRAP select + batch SALVAGE
    DrillController               owner-only "Unlock Drill #n" prompts on locked drill pads
    LaserController               laser tool: beam, camera raycast to DropID, 5 Hz HeatOre sends
StarterGui                        empty: UI is built by ShopController
  (runtime) DropperUI > Currency, ShopButton, Shop > List > Row_<Id>, Toast
Workspace
  Plots (Folder)
    Plot1..PlotN (Model, tag "DropperPlot", ModelStreamingMode Atomic)
      Base · Conveyor (Part > Attachments BeltStart, BeltEnd)
      DrillSlots (Folder) > DrillSlot_1..4 (Model, attr SlotIndex/Owned): Pad · Drill (Body > DropPoint) · Rail (2-4: RailStart, RailEnd)
      CollectZone (= Splitter Node) · Forge · PathA + CargoPod · PathB + ResearchTerminal
      Sign (SurfaceGui > TextLabel "Owner") · Spawn
  ClientBalls (Folder, client only)   ball pool
```

## 2. How a Ball Works
```mermaid
flowchart LR
  T[Heartbeat: now >= nextDropAt] --> S{Belt has room?<br/>entry gap = spacing / speed}
  S -- no --> X[Drop skipped: belt saturated]
  S -- yes --> B[Server: ball = value, arriveAt]
  B --> E[Batch BallsSpawned to clients every 0.1 s]
  E --> C[Client: pooled part falls to BeltStart, slides to BeltEnd]
  B --> A[Server: now >= arriveAt -> currency += value]
  C --> F[Client: back to pool + "+value" popup]
```
- Throughput = `min(1 / dropInterval × (1 + extraChance), beltSpeed / BALL_SPACING)`. Conveyor Speed raises the second cap, so it really does increase balls per minute.
- No physics on the server and no `Touched`. Exploiters cannot touch the collector, spoof values or speed up balls. See [[Tycoon Plots and Droppers End to End]] §1 and §7 for why ("the dropper trap").

## 3. Map Setup (Studio)
**Automatic:** open the Command Bar (View > Command Bar), paste `Projects/Dropper/tools/BuildPlots.luau` and press Enter. It builds 4 plots at z = 70.

**Manual, per plot:**
1. Make a Model `Plot1` in a `Workspace.Plots` folder. In the Tag Editor give it the tag `DropperPlot`. Set `ModelStreamingMode = Atomic`.
2. Make a Folder `DrillSlots` with Models `DrillSlot_1..4`.
   - Each slot has a Part `Pad` and a Model `Drill` with an Attachment `DropPoint`.
   - Slots 2–4 also need a Part `Rail` with Attachments `RailStart` and `RailEnd`, where `RailEnd` sits at BeltStart.
   - Legacy option: a single Model `Dropper` with a `DropPoint` still works as slot 1.
3. Make a Part `Conveyor` (e.g. 4 × 1 × 24). Add an Attachment `BeltStart` on its top face below the DropPoint and an Attachment `BeltEnd` on the top face at the far end.
4. Make a Part `CollectZone` just past BeltEnd (it is decoration only; the server collects by time).
5. Optional: a Part `Spawn` (the owner teleports here) and a Part `Sign` with SurfaceGui > TextLabel named `Owner`.
6. Copy the plot for more players. Set Game Settings > Places > Max Players to the plot count (+1–2 visitors).
7. To save data: publish the place, then Game Settings > Security > **Enable Studio Access to API Services**. Unpublished, Studio uses an unsaved profile (warning `DATA_201`).

**Code:** `rojo serve Projects/Dropper/default.project.json`, or copy each file into the location in §1 (ModuleScripts; `Runtime` files are a Script / LocalScript).

## 4. Upgrades and Balancing
Cost = `floor(baseCost × growth ^ level)` ([[Pricing Curves and Upgrade Costs]]: exponential cost on capped tracks).

| Upgrade | Effect per level | Cap | Base cost | Growth | Unlock |
|---|---|---|---|---|---|
| Ball Value | +1 value | 50 | 10 | 1.15 | — |
| Dropper Speed | interval × 0.9 (2.0 s → 0.2 s) | 22 | 25 | 1.22 | — |
| Conveyor Speed | +0.8 studs/s (4 → 20) | 20 | 15 | 1.20 | — |
| Multi-Drop | +5% extra ball | 10 | 500 | 1.35 | Ball Value Lv 10 |
| Ball Multiplier | ×2 all balls | 5 | 100K | 8 | 100K lifetime earned |

- **Start:** 0.5 currency/s. The first Ball Value (10) takes 20 s, which is a fast first purchase.
- **Payback rule of thumb:** keep payback time per level (`cost / income gained`) between 30 s and 3 min in the first 10 minutes, rising to 5–10 min late. If one track pays back much faster, raise its `growth`.
- **Belt pressure:** at max Dropper Speed (5 balls/s) the base belt carries only 2.7 balls/s, so Conveyor Speed has to keep up. Change `BALL_SPACING` to tune that tension.
- **Multiplier stacking:** ×2 per level stacks multiplicatively (×32 at max). Keep `growth` (8) well above the per-level gain, as the pricing note warns.
- Tune everything in `DropperConfig.luau`; nothing else holds a number.

## 5. Extending
- **New upgrade:** add a row to `UPGRADES` and its id to `ORDER`, then read its level in `computeStats` and add an `effectText` branch. The shop row, the server validation and the saving follow automatically (saved levels are clamped to `maxLevel` on load).
- **New unlock kind:** add a variant to `Unlock` and branches in `isUnlocked` / `unlockText`.
- **New zone / second dropper:** add more `Dropper*` models + belts to a plot and make `PlotInfo` a list of lines; `_drop` loops per line. Or make a bigger plot a separately priced unlock.
- **Rebirth:** reset `currency`, `upgrades` and add `rebirths` in one non-yielding function, bump `Config.DATA_VERSION`, migrate in `DataService.sanitize` ([[Tycoon Plots and Droppers End to End]] §5.4).
- **2x game pass:** multiply in `computeStats` from a cached ownership flag. The client never decides value.

## 6. Data Schema
DataStore `DropperData_v1`, key `player_<UserId>`, owner `DataService`.
```lua
type Stored = { lock: { jobId: string, time: number }?, data: Profile }
type Profile = { version: number, currency: number, totalEarned: number, research: number, upgrades: { [UpgradeId]: number } }
```
- `DATA_VERSION` 2 added `research`; v1 saves load with `research = 0` (`DataService.sanitize`).
- `DATA_VERSION` 6 added `scrap` (missing becomes 0, floored, never negative) and a drone `level` (missing becomes 1, clamped to 1..5). Saves deep-copy drone records, because level-ups mutate them.
- `DATA_VERSION` 5 added `drones: { [guid]: { rarity, hatchedAt } }` and `equippedDrones: { guid }`. Sanitize keeps only valid records (at most 200) and equipped ids that exist, are unique and number at most 3. Older saves load with both empty.
- `DATA_VERSION` 4 added `rebirths` (integer, clamped 0..`MAX_REBIRTHS`).
- `DATA_VERSION` 3 added `unlockedResearch: { [nodeId]: true }`. Sanitize keeps only known nodes stored as `true` and drops any node whose prerequisite is missing.

## 7. Test Checklist
- [x] Solo Play: plot assigned, character on plot, balls fall, currency rises, "+N" shows.
- [x] Buy with too little money → "Not enough Currency"; bad id (table) → "Unknown upgrade"; two calls in one frame → second gets "Slow down".
- [x] Locked rows show the requirement; Dropper Speed stops at 0.20 s / MAX.
- [x] Two clients (Test > Clients and Servers): different plots, each sees the other's balls (user-verified 2026-11-04).
- [x] Published place: leave and rejoin keeps currency + levels; shutdown saves (user-verified 2026-11-04).
- [x] Unit spec `tests/DropperConfig.spec.luau`: 10/10 (2026-11-04, Studio with a describe/it/expect shim; no Jest in DevPackages).
- [x] DataService against a mock store: 27/27. Covers first join, autosave keeps the lock, leave releases it, rejoin restores currency, levels and totalEarned. Also a live foreign lock blocks, a stale lock is taken over, a lost lock never overwrites, sanitize (NaN/inf/negative/over-cap/unknown keys), shutdown saves all, retry after 2 failures, and the Studio fallback never saves.

## 8. Space Mining Factory
```mermaid
flowchart LR
  D[Dropper: tier-1 ore<br/>interval / Overclock mult] --> B[Belt end]
  B -- Forge owned and queue not full --> Q[ForgeService FIFO ring buffer]
  B -- otherwise --> SP
  Q --> M{Same-tier partner waiting?}
  M -- yes --> N[Destroy both, make tier+1<br/>re-queue if FORGE_CHAIN_MERGES]
  N --> Q
  M -- no --> W[Wait slot per tier]
  W -- FORGE_MAX_WAIT or top tier --> SP{Splitter: tier >= SPLITTER_RESEARCH_MIN_TIER?}
  SP -- no --> A[Path A: Cargo Pod<br/>+Credits after PATH_TRAVEL_TIME]
  SP -- yes --> R[Path B: Research Terminal<br/>+Research Data instead]
  H[HeatService 10 Hz tick] -. x3 speed / halt 30 s .-> D
```
- **Combiner Forge** is a 1-level upgrade (2,500, unlocks at 1,000 earned). Merge value = `(a + b) × ORE_TIERS[n+1].mergeBonus`; 5 tiers (Iron Ore → Void Crystal).
- **Forge loop:** one thread for all plots. It stops and yields (`task.wait()`) after `FORGE_BUDGET` (1 ms) per frame, so a backlog spreads over frames instead of stalling Heartbeat. The ring buffer has O(1) push/pop and no shifting. Each ore has a state machine (`belt → queued → waiting → out → transit → free`), and each hand-off checks it, so duplicate or stale ores are rejected (`GEN_001`).
- **Overclock:** the client sends only `Overclock(true/false)` on change. The server checks the type, plot ownership and an 8 msg/s token bucket, and ignores holds during the penalty. Heat: +15/s held, −5/s released, clamped 0–100. At 100 every dropper on the plot is halted for 30 s, without a burst on restart. Replicated attributes: `Heat`, `Overclock`, `OverheatUntil`.
- **Heat tick:** one Heartbeat with a fixed 0.1 s accumulator (catch-up limited to 5 steps). Rates stay exact at any frame rate, there are no per-plot threads, and `Heat` is only written when its integer value changes.
- **Splitter:** the reward lands when the ore reaches the pod or terminal. Route records are pooled and reused after `FireAllClients`, which serializes them immediately.
- **Balance (2026-11-04 playtest):** with chain merges at threshold 3, fast plots sent every ore to Research and Credits stopped. Tuned to threshold 4 and wait 1.5 s: slow plot gives +123 Credits / 0 RD per 12 s, fast plot +156 Credits / +10 RD per 12 s.
- **Tests:** `DropperConfig.spec` 15/15. Studio probe: 108 merges, 0 rejected. Heat matches 15/s and 5/s. Overheat halts drops and drains the belt. A hold during the penalty is ignored. Bad payloads log `NET_101`, spam logs `NET_102`. Ores render on the side paths.
- **Research tree** (Research Data sink): 4 shop rows priced in RD. They unlock once the Combiner Forge is owned, and the server deducts `profile.research` in `_onBuy`.

| Research | Effect per level | Cap | Base cost | Growth |
|---|---|---|---|---|
| Ore Grade | +4% chance a drop is tier 2 (worth a merge) | 10 | 25 | 1.5 |
| Heat Sinks | heat rise × 0.9 | 5 | 40 | 1.6 |
| Cryo Vents | overheat penalty −4 s (30 → 10) | 5 | 40 | 1.6 |
| Cargo Contracts | +10% Path A Credits | 10 | 60 | 1.45 |

- **Research playtest (2026-11-04):** locked before the Forge; "Not enough Research Data" when broke; 30 levels cost exactly the expected RD with 0 Currency spent. At caps: belt 33% tier 2, heat 8.86/s, penalty 10 s, Path A pays ×2. Shop shows "RD 25" in green. Spec 18/18.

## 9. Research Tech Tree
```mermaid
flowchart TD
  TV[Thermal Vents 150 RD<br/>Max Heat +50] --> AC[Automated Cooling 400 RD<br/>Heat decay +5/s]
  AC --> AB[Alloy Blueprints 1,000 RD<br/>Forge merges to tier 5]
  AB --> SP[Supernova Protocol 2,500 RD<br/>Rebirth capability]
```
- **Config:** `DropperConfig.ResearchTree` holds node ids with `Name`, `Cost`, `Description`, `RequiredNode` and effect numbers (`MaxHeatBonus`, `DecayRateBonus`, `UnlocksMaxOreTier`, `UnlocksRebirth`). `researchOrder()` lists root-first.
- **Flow:**
  1. The client calls `PurchaseResearchNode(nodeId)`.
  2. The server applies a 0.25 s cooldown, then checks type, length and existence.
  3. `PurchaseNode` runs the check and deduction in one non-yielding block, guarded by a busy flag.
  4. It then calls `_apply`, `DropperService:MarkDirty` and `DataService:SaveSoon`. SaveSoon coalesces writes so a key is saved at most once every 7 s.
- **Effects are idempotent:** `Config.researchStats(unlocked)` returns base + owned bonuses as absolute values. These go to `HeatService:SetResearch(maxHeat, decay)` and `ForgeService:SetMaxTier`. Both store the values even before the plot exists, so the order of profile-loaded callbacks doesn't matter.
- **Without Alloy Blueprints** the forge stops merging at tier 4 (`BASE_FORGE_MAX_TIER`).
- **For other services:** `ResearchService:HasResearch(player, id)`, `:CanRebirth(player)`, `:GetUnlockedNodes(player)`, `:CanPurchase(player, id)`. The `CanRebirth` and `HeatMax` attributes are display only.
- Rebirth is implemented in §10.
- **Playtest (2026-11-04):** spec 21/21.
  - Bad ids (number, table, unknown, 100 chars) are rejected (`NET_101`).
  - Purchase rules: a locked node returns "Requires Thermal Vents"; with too little RD, "Not enough Research Data"; a second request in the same frame, "Slow down"; buying again, "Already researched".
  - Effects: HeatMax goes to 150 and decay to 10/s. 16 tier-1 ores make two tier-4 ores before Alloy Blueprints and one tier-5 ore after. CanRebirth becomes true. RD spent was 4,050, as expected.
  - `_apply` called twice gives the same values. Sanitize prunes orphan and unknown nodes.
  - The client panel shows Owned / Need / Locked cards with 3 connector lines.

## 10. Rebirth
- **Requirement:** the Supernova Protocol node, plus `rebirthCost(rebirths) = floor(250K × 3^rebirths)` Currency on hand (250K, 750K, 2.25M, ...).
- **Resets:** Currency to 0 and every Currency-paid upgrade to level 0, including the Combiner Forge.
- **Keeps:** Research Data, Research-paid upgrades, the tech tree and `totalEarned`.
- **Reward:** `rebirths += 1`. Every new ore is worth ×`(1 + 0.5 × rebirths)` (`Stats.rebirthMult`, applied in `_drop`). Ores already on the belt keep their spawn value.
- **Server flow:**
  1. The `Rebirth` remote takes no arguments; anything the client sends is ignored.
  2. A 1 s per-player cooldown applies.
  3. `RebirthService:Rebirth` runs the check and reset in one non-yielding block.
  4. It then calls `DropperService:RefreshStats` and `DataService:SaveSoon`.
- **Display:** the `Rebirths` leaderstat and player attribute.
- **Client:** the REBIRTH button appears when the `CanRebirth` attribute is true. The confirm dialog shows cost vs. Currency on hand, the bonus now → next, and what resets or stays. Rebirth always takes two clicks.
- **Playtest (2026-11-04):** spec 22/22.
  - Refusals: without the node, "Requires Supernova Protocol research"; when poor, "Need 250K Currency"; a second call in the same frame, "Need 750K Currency" (no double rebirth); a second remote call, "Slow down". A remote call with junk args is handled normally.
  - After a rebirth: Currency 0; BallValue and Forge at 0; OreGrade 2, RD 777 and the tree kept; Rebirths leaderstat 1.
  - New ores are worth 1.5 at tier 1 and 3.75 at tier 2.
  - The test save was restored from a snapshot afterwards.

## 11. Mining Drones
| Drone | Odds | Boost |
|---|---|---|
| Scrapper | 60% | +10% ore value |
| Welder | 30% | +15% dropper speed |
| Plasma-Bot | 9% | +50% ore value |
| Void-Walker | 1% | +100% ore value, +25% dropper speed |

- **Hatch:**
  - At the Drone Pod (tag `DronePod`, built by `BuildPlots` at 0, 4, 30), via a server-side ProximityPrompt with a 0.5 s hold. Each hatch costs 50K Currency and gives one drone.
  - There's a 1 s cooldown, and the check, deduct and insert run in one non-yielding block. The result is pushed with `DronesChanged`.
  - RNG: one engine-seeded `Random.new()` per server. `rollFromUnit` is the pure mapping, and weights are asserted to sum to 100.
- **Equip:**
  - `EquipDrone(id, bool)` validates in order: a 0.2 s cooldown (`NET_102`), then type and length (`NET_101`), ownership (`NET_101`), duplicates, and the cap of 3.
  - The `EquippedDrones` attribute replicates each player's equipped drones so every client can draw the followers.
- **Math** (`DroneConfig`, the only place it lives):
  - `finalOreMultiplier = 1 + sumDroneOreBonus + REBIRTH_BONUS × rebirths`. Ore value = `ballValue × BallMultiplier × finalOreMultiplier`.
  - `finalSpeedMultiplier = (1 + sumDroneSpeedBonus) × overclock`. Drop interval = `dropInterval / finalSpeedMultiplier`.
  - The rebirth bonus is now additive with drones; with no drones it equals the old ×(1 + 0.5r).
- **Rebirth:** `RebirthService` never touches `drones` or `equippedDrones`.
- **Followers:** anchored client-only parts, moved with exponential lerp. They need no physics and no network ownership. At most 45 parts, hidden beyond 150 studs, and they snap if more than 40 studs behind (respawn or teleport).
- **Playtest (2026-11-04):** specs 22/22 + 6/6. The seeded 100k-roll distribution is within 0.5 points of each weight.
  - Hatching: with too little Currency, "Need 50.0K Currency"; a second hatch at once, "Slow down". 4 hatches cost exactly 200K.
  - Equip validation:
    - Malformed requests (number id, string bool, 100-char id) return "Invalid request".
    - A spoofed GUID returns "You don't own that drone".
    - A 4th equip returns "Max 3".
    - A duplicate equip returns "Already equipped"; unequipping something not equipped returns "Not equipped".
    - Spam returns "Slow down".
  - Boosts: Void-Walker + Plasma-Bot + Scrapper give ore 1.6 and speed 0.25. With 2 rebirths, the belt ore value was 21.6, the expected ballValue × 3.6.
  - Rebirth kept all 4 drones and the 3 equipped.
  - Sanitize dropped bad and duplicate entries.
  - After a real DataStore rejoin, all 4 drones and the 3 equipped came back.
  - 3 followers floated about 5 studs from the character and hid on unequip.
  - The test save was restored.

## 12. Drone Salvage & Leveling
| Drone | Scrap yield | Level base cost | Lv1 → Lv5 bonus |
|---|---|---|---|
| Scrapper | 10 | 15 | +10% → +18% ore |
| Welder | 25 | 40 | +15% → +27% speed |
| Plasma-Bot | 100 | 150 | +50% → +90% ore |
| Void-Walker | 500 | 600 | +100%/+25% → +180%/+45% |

- **Stat formula (additive per level):** `stat(level) = initial × (1 + 0.2 × (level − 1))`, from `DroneConfig.droneStats`. `computeBoosts(rarities, levels)` sums the equipped drones.
- **Level cost:** `round(levelBaseCost × 1.5 ^ currentLevel)`. Drones start at Lv 1 and max at Lv 5 (`levelCost` returns nil at max).
- **Salvage:** `SalvageDrones({ ids })` pays out all-or-nothing.
  1. A 0.25 s cooldown applies first (shared with leveling).
  2. The request must be a plain array of 1–200 id strings.
  3. Each id must be unique, owned and not equipped. One bad id rejects the whole batch.
  4. The drones are deleted and the server adds up the Scrap yields itself.
- **Leveling:** `LevelUpDrone(id)` checks ownership, `level < 5` and enough Scrap, then deducts. Equipped drones can be leveled, and their boost re-applies immediately.
- **Server-side values:** the client sends only ids. Rarity, yield, cost and level always come from the profile and `DroneConfig`.
- **Concurrency:** a busy flag guards each operation, and the check and apply run in one non-yielding block.
- **Rebirth:** `scrap`, drones and their levels are never reset.
- **UI:**
  - Each card shows its level and the boost at that level.
  - LV UP shows the cost; it reads MAX LV at level 5 and is grey when Scrap is short.
  - SCRAP selects the card for salvage and says EQUIPPED (disabled) on equipped drones.
  - The header's SALVAGE (n) (+X Scrap) button sends the batch.
  - Everything re-renders from the server's `DronesChanged` push, which includes `scrap`.
- **Playtest (2026-11-04):** specs 22/22 + 9/9.
  - Malformed salvage requests (string, empty, number, dict, holey array) return "Invalid request". A duplicate id returns "Duplicate drone in request", an equipped drone "Unequip drones before salvaging", a spoofed id "You don't own that drone".
  - A batch with one bad id changed nothing. 2 Scrappers + 1 Welder paid exactly +45. Replaying the same salvage was rejected, and spam returned "Slow down".
  - Leveling: 45 Scrap → a Lv 2 Scrapper with 22 left; the next level returned "Need 34 Scrap". Void-Walker reached Lv 5 (boost ore 1.8, speed 0.45 applied), then "Max level".
  - Rebirth kept the Scrap and the levels. Sanitize clamps and defaults correctly.
  - The client remote path re-rendered the header and cards.
  - After a real DataStore rejoin, Scrap and the Lv 5 came back.
  - The test save was restored.

## 13. Multi-Drill Plot Expansion
| Slot | Cost | Pad position (plot space) | Side rail |
|---|---|---|---|
| 1 | free (UnlockedByDefault) | over BeltStart | none |
| 2 | 15,000 | left (x −12) | 12 studs |
| 3 | 100,000 | right (x +12) | 12 studs |
| 4 | 500,000 | back-left (x −12, z −8.5) | 14.7 studs |

- **Config:** `DropperConfig.DrillSlots` (`Index`, `Cost`, `UnlockedByDefault`), plus `isDrillSlotIndex`, `defaultDrillSlots`, `drillSlotPromptText` and `formatCommas`. Costs are paid in Currency.
- **Scheduler:** the existing `_step` Heartbeat loops over `state.slots` (owned slots only). Each slot has its own `nextDropAt` number and nothing else, so there are no threads or connections to leak. Every slot uses the same global stats (interval, value, Multi-Drop, Ore Grade, drones, rebirth).
- **Belt timing:** a slot's ores fall (`FALL_TIME`), ride the side rail (`feedLength / beltSpeed`), then share the main belt's spacing. Conveyor Speed still caps total throughput, and a saturated belt drops ores as before. `BallSpawn` now carries `slot` and `spawnAt = entryAt − FALL_TIME − feed`.
- **Purchase:** `PurchaseDrillSlot(index)` returns a `BuyResult`. It checks, in order:
  1. a 0.5 s cooldown;
  2. the index is an integer from 1 to 4 (`NET_101` if not);
  3. the player owns a plot (always their own; the client never names one);
  4. that pad exists;
  5. the slot isn't owned yet;
  6. the previous slot is owned;
  7. the player has enough Currency.

  Then, in one non-yielding block, it deducts the Currency and adds the slot. Afterwards it calls `_syncSlots`, `_publish` (pad visuals and the `OwnedSlots` attribute) and `SaveSoon`.
- **Data (v7):** `profile.drillSlots` is a sorted list that always includes 1. Older saves load as `{ 1 }`.
- **Rebirth:** the reset hook in `RebirthService:Rebirth` (inside the atomic block) sets `profile.drillSlots = Config.defaultDrillSlots()`, which re-grants slot 1. `RefreshStats` → `_syncSlots` then rebuilds the timers and pad visuals.
- **Prompts:** `DrillController` creates the ProximityPrompts on the client, only on the local player's own plot. Visitors never see them. The text comes from config, and a prompt hides when the server's `OwnedSlots` lists its slot.
- **Changed APIs:**
  - `PlotInfo` gains `slots`; `readPlot` requires DrillSlot_1 or the legacy Dropper.
  - `PlayerState.nextDropAt` is replaced by `slots`.
  - `_drop` takes a `slot` argument.
  - `BallSpawn` gains `slot`.
  - The built map no longer has a `Dropper` model: `BuildPlots` builds `DrillSlots` instead.
- **Playtest (2026-11-04):** specs 24/24 + 9/9.
  - Bad indices (string, 2.5, 0, 5, nil) return "Unknown drill slot". Buying out of order returns "Unlock Drill #2 first", an owned slot "Already owned", without enough money "Not enough Currency", and with no plot "You don't own a plot". A second purchase in the same frame returns "Slow down".
  - Buying slots 2, 3 and 4 cost exactly 615,000.
  - With all 4 slots, each dropped 14 times in 6 s at a 0.41 s interval.
  - Rebirth reset the slots to [1]: 1 timer and slot 2 faded.
  - Sanitize turns a missing field into [1] and a messy list into [1,2,3].
  - Prompts appear only on the owner's plot with config text, and the owned slot's prompt is hidden.
  - After a real DataStore rejoin, [1,2] came back.
  - The test save was restored.

## 14. Overcharge Mining Laser
- **Tool:** `LaserService` builds `OverchargeLaser` (a Handle with a `Barrel` Attachment) into the Backpack on every CharacterAdded.
- **Client (`LaserController`):** while `Tool.Activated` is held:
  - Every frame, it raycasts from the camera through the mouse (screen centre on gamepad) and moves the Beam's end Attachment.
  - A hit part with a `DropID` attribute is a target.
  - On a Heartbeat accumulator (5 Hz, clamped so it never bursts) it sends `HeatOre(dropId)`, but only if the beam touched an ore during that 0.2 s window. Ores are small and moving; sending only what was under the cursor exactly at the tick missed about 80% of the time.
  - A per-equip Maid cleans the beam, attachment and connections on unequip.
- **DropID:** the OrePool `id` as a string, sent in `BallSpawn.id`. BallController stores it as an **attribute** on the pooled ball (no extra instance, one call to read from a raycast hit, cleared on return). Balls are now `CanQuery = true`.
- **Server checks, in order** (each failure is silently ignored):
  1. type: a string of 1–16 characters;
  2. rate: at least 0.18 s since the last accepted hit (violations count as strikes, logged once at debug level after 20);
  3. the tool is equipped;
  4. the character is within 90 studs of their own conveyor;
  5. `DropperService:HeatOre` finds the id only among that player's own ores on the belt (`state.heatable`, the "activeDrops").
- **Economy:** `ore.value = Config.heatedValue(baseValue, heatStacks)` = base × (1 + 0.02 × stacks), at most 25 stacks (+50%). The value is recomputed from the base, never incremented. The forge and splitter already pay `ore.value`, so heat reaches Credits and Research with no other change.
- **Cleanup:** the `heatable` entry is removed when the ore leaves the belt. Stacks live on the ore record and are reset by `OrePool.acquire` when the record is reused. Everything for a player goes when their state is dropped on leave.
- **Overcharged:** at 25 stacks the server sends `OreOvercharged:FireAllClients(dropId)`.
  - **Why everyone:** all players see the glow. It's at most one tiny event per ore, ever, and reveals nothing secret.
  - **Client effect:** the ball turns Neon and orange, and its pooled Steam emitter is enabled. An `Overcharged` attribute guard makes this safe to receive twice.
  - **Visual change:** belt balls are now Metal, so Neon stands out.
- **Playtest (2026-11-04):** spec 25/25.
  - The tool was granted with its Barrel.
  - No stacks were added without the tool equipped.
  - Bad payloads (number, empty, 40 characters, nil, table) and a foreign id were ignored without errors.
  - 30 hits gave exactly 25 stacks (value ×1.5). 10 hits gave ×1.2, and that value was still on the ore when it left the belt.
  - 3 back-to-back hits gave 1 stack plus 2 strikes. Out of range gave 0 stacks.
  - The id was removed from `heatable` after the belt, and `heatable` size equalled the number of ores on the belt.
  - The client got 1 OreOvercharged: Neon, steam on, a single emitter.
  - A real mouse hold for 4 s sent 18 hits, all validated and applied, and nothing after release.
  - Unequip removed the beam and its end attachment.

## Related
- [[Tycoon Plots and Droppers End to End]] · [[Pricing Curves and Upgrade Costs]] · [[Object Pooling]] · [[Tycoon Plot Layout and Plot Assignment]]
- Standards: [[System/DataStore-Protocol]] · [[System/Security-Standards]] · [[System/Memory-Management]] · [[System/Luau-Architecture]]
