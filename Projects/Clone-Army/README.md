---
title: "+1 Clone Every Second"
created: 2026-11-05
type: design
status: draft
tags:
  - clone-army
  - simulator
  - plus-one
  - project
related:
  - "[[Projects/Dropper/README]]"
---

# +1 Clone Every Second

## TL;DR
- Standalone "+1" simulator (separate from Driftwrights and Dropper). You gain **+1 clone of yourself every second**, and **10 clones auto-merge** into one bigger clone.
- Your army smashes **barricade lanes** for coins and eggs. **Pets multiply clone spawn rate.** **Rebirth** resets clones and coins for a permanent spawn multiplier.
- The steal layer: **raid other players' bases** with part of your army to take unhatched eggs and banked coins. This is the Steal-An-Egg hook, the top driver of CCU among the top 50 simulators (Nov 2026).
- Server-authoritative and **count-based**: clones are integers per tier, never one instance each. The client renders at most ~30 pooled followers.
- Reuse from Dropper: DataService (session lock), drone gacha/follower code → pets/clones, RebirthService.
- Monetization follows genre norms: paid stat boosts are allowed, but raid outcomes can't be bought and paid eggs show their odds (§5).

## 1. Pitch
"Every second there's one more of you." The army is visible on screen from second one and becomes an absurd crowd of giant clones within minutes. That makes for good thumbnails and clips, and anyone gets the loop in five seconds.

Studied from: +1 Venom Evolution, +1 Spider Arm (+1 stat), Steal An Egg / Steal a Brainrot (stealing), Pet Sim 99 / Bubble Gum Sim (egg multipliers). See the Nov 2026 market snapshot in chat (2026-11-05).

## 2. Core Loop
```mermaid
flowchart LR
    A[+1 clone / sec] --> B[Auto-merge 10 → 1 bigger clone]
    B --> C[Army Power]
    C --> D[Smash barricade lane]
    D --> E[Coins + Eggs]
    E --> F[Hatch pets]
    F -->|spawn multiplier| A
    C --> G[Raid other bases]
    G -->|steal eggs / coins| E
    E --> H[Bank eggs in base vault]
    H -.->|raided by others| G
    C --> I{Rebirth?}
    I -->|reset clones + coins| J[+50% spawn permanent, new zone]
    J --> A
```

## 3. Mechanics

### 3.1 Clone spawning
| Rule | Value |
|---|---|
| Base spawn | 1 clone / sec (server tick) |
| Tap "Clone!" button | +1 instant, 4 taps/sec cap (server rate limit) |
| Spawn rate | `base × (1 + Σ pet%) × (1 + 0.5 × rebirths) × 2× Spawn pass` |
| Offline gain | 25% of spawn rate, capped at 8 h |

### 3.2 Merge tiers (visual compression)
- Merging happens automatically: 10 of tier *n* become 1 of tier *n+1*.
- **Army Power = total clones × multipliers.** Merging changes how the army looks, not how strong it is. This is a performance device: 1M clones render as a few huge ones.

| Tier | Name | Equals | Scale |
|---|---|---|---|
| 0 | Clone | 1 | 1× |
| 1 | Twin | 10 | 1.4× |
| 2 | Squad | 100 | 2× |
| 3 | Titan | 1K | 3× |
| 4 | Colossus | 10K | 4.5× |
| 5 | Mega | 100K | 6× |
| 6 | Omega | 1M | 8× + aura |

### 3.3 Barricade lane
- Each zone is a straight lane of walls. A wall breaks when Army Power ≥ wall HP, and the army walks over it in a cinematic push.
- Wall HP scales ×1.83 per wall and ×6 per zone (balance pass, §9). Every 5th wall drops an **egg**; the last wall is a **boss gate** that unlocks the next zone.
- Zones (8 at launch): Backyard → Suburb → City → Factory → Desert → Ice → Volcano → Space.

### 3.4 Eggs & pets
- Each zone has an egg, bought with coins or dropped by walls. Pets give spawn rate +% (Common 5% to Secret 2,500%).
- 3 equip slots, +1 per 5 rebirths (max 8). Pets follow you, reusing the Dropper drone follower system.
- **Unhatched eggs** can be stored in your base vault (hatching takes 30 s to 10 min). Raiders can steal stored eggs, which creates the steal tension.

### 3.5 Raids (steal layer)
| Rule     | Value                                                                  |
| -------- | ---------------------------------------------------------------------- |
| Send     | Choose 10–90% of your army; the rest stays home on defense             |
| Resolve  | Attacking power vs. defending power (+20% defender bonus), server-only |
| Win      | Steal 1 unhatched egg **or** 10% of banked coins (attacker picks)      |
| Lose     | The units you sent are lost (they respawn at normal rate)              |
| Shield   | 10 min new-player shield; 3 min shield after being raided              |
| Fairness | You can raid targets 0.25×–4× your power; raiding up gives +50% loot   |
| Cooldown | 60 s per raider, 5 min per raider→target pair                          |

### 3.6 Rebirth
- Cost: clear the current zone's boss gate.
- Resets clones, coins and walls. Keeps pets, eggs and cosmetics. Grants a permanent **+50% spawn rate**, additive (§9).
- Rebirth tiers unlock clone skins (Shadow, Gold, Glitch).

## 4. Session Targets
| Moment | Target |
|---|---|
| First merge (Twin) | 10 s |
| First wall broken | 30 s |
| First egg | 2 min |
| First raid unlocked | 5 min |
| First rebirth | 15–25 min (§9) |

## 5. Monetization
**Decision (2026-11-05):** Driftwrights' [[Monetization-Guardrails]] do **not** apply here. Paid stat boosts are allowed, following genre norms.
- Cosmetic: clone outfits, merge VFX, army banners, emotes.
- Convenience: auto-tap, extra vault slots, +1 equip slot.
- Power: 2× spawn gamepass, 3× luck egg, coin packs, Robux-exclusive pets.
- **Hard limits:**
  - Raid outcomes can never be bought. No paid raid power, shield bypass or cooldown skip.
  - Every paid random item (eggs) shows its exact odds, as Roblox policy requires.

## 6. Tech Notes
- **Server owns** clone counts, power, raids and loot. The client only sends `Tap`, `StartRaid(targetUserId, percent)`, `BuyEgg(id)` and `Rebirth()`, all validated and rate-limited.
- Clones are `{[tier]: count}`. Big numbers use suffix formatting (K/M/B/T); use a float with mantissa past 1e15.
- The client renders the top ~30 highest-tier units as pooled R15 clones that copy the player's avatar description once, then just scale and recolor.
- Reuse from Dropper: `DataService` (session lock), `RebirthService` pattern, drone gacha → `PetService`, follower controller.

## 7. Risks
- **Raid frustration:** mitigated by shields, bracket limits and vault slots that can't be stolen.
- **Copycats:** the "+1" format is cheap to clone. Ship fast and keep a weekly update cadence (new zone or egg).
- **Number inflation** past zone 8 needs a soft cap or a prestige layer above rebirth.

## 8. Build Log
Code: `Projects/Clone-Army/src`. Rojo: `default.project.json` (prod build, no tests) and `test.project.json` (adds specs and DevPackages). Launch steps: [[Projects/Clone-Army/Launch-Checklist]]. Reuses vault `Maid`, `Logger`, `ErrorCodes` and both `Runtime` scripts.

| Bit | Scope | Status |
|---|---|---|
| 1 | Clone spawning, taps, offline gain, merge tiers, HUD, army render | ✅ 2026-11-05 |
| 2 | Barricade lane (walls, coins, boss gate) | ✅ 2026-11-05 |
| 3 | Eggs + pets (spawn multiplier) | ✅ 2026-11-05 |
| 4 | Rebirth | ✅ 2026-11-05 |
| 5 | Raids (steal layer) | ✅ 2026-11-05 (solo + dummy; 2-player test pending) |
| 6 | Monetization (gamepasses, products, odds) | ✅ 2026-11-05 (dev-grant tested; dashboard IDs pending) |

**Bit 1 files:**
- `CloneConfig` (shared, pure rules)
- `CloneRemotes`
- `DataService` (session lock, from Dropper)
- `CloneService`
- `CloneHudController`
- `CloneArmyController`
- `tests/CloneConfig.spec.luau`

**Bit 1 decisions:**
- A tap grants **25% of spawn rate (min 1)**, not a flat +1, so tapping stays relevant after rebirths.
- Only the clone root is anchored. Body and accessories follow through joints; anchoring every part left accessories floating.
- Clones closer to the camera than 7 studs × scale fade to 75% transparency, so big tiers don't block the view.

**Bit 1 playtest (2026-11-05, Studio baseplate):**
- selene and luau-lsp: 0 errors. Spec: 9/9.
- Spawn rate measured at +1/s (18 → 21 in 3 s).
- With a 12,345-clone seed, the army showed Colossus, Titan, Squad, Twin and Clone units at the correct scales. Accessories stayed attached and the fade worked.
- Not yet tested: the tap rate limit, because Studio MCP can't fire remotes. Saving, because the place is unpublished.

**Bit 2 files:**
- `LaneConfig` (shared: HP curve, rewards, geometry)
- `LaneService` (builds the lane, checks breaks)
- `LaneController` (local wall hiding, shatter, coin pop)
- HUD coin counter
- `tests/LaneConfig.spec.luau`
- `DATA_VERSION` 2 adds `coins`, `zone` and `wallsBroken`. v1 saves load as 0 / 1 / 0.

**Bit 2 decisions:**
- **No client remote for breaking.** Every 0.2 s, LaneService checks each player's *next* wall only. The wall breaks if the player is within `REACH` (6 studs) of its front face and their Army Power is at least the wall's HP.
- **Walls are shared parts with per-player progress.** The client hides walls it has broken and turns off their collision locally, which works because character physics is client-owned.
- **StreamingEnabled:** walls are registered on `DescendantAdded`, and state is re-applied when a wall streams back in.
- **Glass side rails** stop players walking around the walls.
- **Coin symbol is 💰,** because 🪙 doesn't render in Roblox's font.
- **Pacing at +1/s with no taps:** wall 1 (10 HP) at about 10 s, the zone 1 boss (1,374 HP) at about 23 min. That fits the 25–40 min first-rebirth target. Walls 5 and 10 are flagged as egg walls for bit 3.

**Bit 2 playtest (2026-11-05):**
- selene and luau-lsp: 0 errors. Specs: 18/18.
- Before the streaming fix, the server broke wall 1 but the client never hid it.
- After the fix, with a 200-clone seed, walking down the lane broke walls 1–7 (HP 10 to 167). Wall 8 (268 HP against 237 clones) held, and its label showed red.
- Coins came to 215, which is exactly 5 + 8 + 13 + 20 + 33 + 52 + 84.

**Bit 3 files:**
- `PetConfig` (shared: rarities, odds, costs, bonuses, slots, `bestIds`)
- `PetService` (egg stands, hatch, equip, `GetBonus`, `GrantFreeEgg`)
- `PetController` (panel, reveal, toasts)
- `PetFollowerController`
- `tests/PetConfig.spec.luau`
- `DataService.SaveSoon` (ported from Dropper)
- `CloneConfig.formatRate`
- `DATA_VERSION` 3 adds `pets` and `equippedPets`. Sanitize keeps valid records only (100 max, 8 equipped max).

**Bit 3 decisions:**

| Rarity | Odds | Zone-1 bonus |
|---|---|---|
| Common | 60% | +5% |
| Uncommon | 25% | +15% |
| Rare | 10% | +40% |
| Epic | 4.5% | +120% |
| Legendary | 0.5% | +400% |

- Pet bonuses grow ×3 per zone. Egg cost is 💰100 × 8^(zone − 1). Odds are shown on every egg sign.
- **Hatching uses a ProximityPrompt on F**, with no remote. E is already the tap key. The server checks the zone has been reached, the player has the coins, there's storage space, and a 0.4 s cooldown.
- **Walls 5 and 10 give a free egg that hatches instantly.** Storing unhatched eggs in the base vault (design §3.4) moves to bit 5 (raids).
- **New pets auto-equip into a free slot.** Equip Best re-picks the strongest by bonus.
- **No require cycle for coins:** `PetService.OnCoinsChanged` lets LaneService re-push coins after an egg purchase.
- **`Rarity` is a plain `string` type.** Luau widened the singleton union, so validity is checked at runtime with `isRarity`.

**Bit 3 playtest (2026-11-05, seed 200 clones / 💰1,000):**
- Specs: 27/27. Lint: clean.
- Four paid hatches took coins 💰1K → 900 → 800 → 700 → 600, with a reveal pop-up each time.
- The first three pets auto-equipped (rate 1.15/s). The 4th, a Kitty, went to storage.
- Equip Best (real mouse click) swapped the Kitty in, taking the rate to 1.25/s.
- Clicking an unequipped card with all slots full showed the "All slots full" message.
- Wall 5 granted a free egg (a Rare Fox). Followers rendered as 3 parts per pet.
- Fixed during the test: coins not refreshing after a purchase, and the rate showing "+1/s" instead of decimals.

**Bit 4 files:**
- `RebirthService` (Rebirth RemoteFunction, reset, teleport)
- `RebirthController` (button, confirm dialog, flash, messages)
- `LaneConfig.rebirthZone` / `canRebirth`
- `CloneConfig.SKINS` / `skinFor` / `rebirthMultiplier`
- Rebirth skin Highlight in `CloneArmyController`
- `Refresh` on Clone, Lane and Pet services
- `GetPets` RemoteFunction

**Bit 4 decisions:**
- **Gate:** you must be past a boss. Rebirths 0–2 need the Backyard boss, 3–5 the Suburb boss, and so on, one zone deeper every 3 rebirths, capped at Space. This changes the design's "current zone's boss" (§3.6).
- **Reset and reward:** clones, coins, zone and walls reset. Pets are kept. Rebirths raise spawn ×1.5 each (compounding) and add a pet slot every 5 (via `PetConfig.equipSlots`). The player is teleported to the lane start.
- **Skins:** Shadow at 5 rebirths, Gold at 10, Glitch at 25. Each is one `Highlight` on the army folder, not one per clone.
- **Startup race fixed:** the server's first push could fire before a late controller connected, leaving the rebirth button locked and, on a real server, blank walls and pets for returning players. The server now mirrors simple state into player attributes (`Clones`, `Rate`, `TapValue`, `Rebirths`, `Coins`, `Zone`, `WallsBroken`), and controllers read them in Start. Pets are pulled once with `GetPets`.

**Bit 4 playtest (2026-11-05, seed: 4 rebirths, zone 3, 2K clones, 💰500):**
- Specs: 31/31. Lint: clean.
- The button read "♻ REBIRTH (4)". The dialog showed ×5 → ×7.5, +1 pet slot (4 total) and the Shadow unlock.
- After confirming (real mouse clicks): clones, coins and lane reset; position moved to (0, −18); Wall 1 was solid again; rate +7.5/s; Shadow highlight applied; the panel showed 4 slots.
- A second click showed "Beat the Suburb boss first".

**Bit 5 files:**
- `RaidConfig` (shared: send %, odds, brackets, loot, casualties, shields, cooldowns)
- `RaidService` (`GetRaidTargets`, `Raid`, `RaidNotice`, Studio Training Dummy)
- `RaidController` (board, controls, preview, banners)
- Vault in `PetService` (`GrantFreeEgg` → vault, incubation loop, `TakeVaultEgg`, `GiveStolenEgg`)
- Vault countdown strip in `PetController`
- `tests/RaidConfig.spec.luau`
- `DATA_VERSION` 4 adds `vault` (3 slots max) and `shieldUntil`.

**Bit 5 decisions (changes from §3.5):**
- **Raids are instant and run from a board.** There are no physical bases: you pick a target in the same server, a send share (25/50/75/90%) and the loot (coins or egg). Offline and cross-server raids are out of scope.
- **The outcome is a roll.** Win chance is `attack / (attack + defense)`, clamped to 5–95%. Attack is your clones × the share you send. Defense is the target's clones × 1.2. With a deterministic winner, only much stronger players could ever win, so "raiding up" would never pay.
- **Casualties:** you lose 25% of the clones you sent on a win and all of them on a loss. Defenders lose only loot.
- **Loot:** 10% of the target's coins (15% when raiding up), or the most valuable egg in their vault. A stolen egg goes into the attacker's vault with a fresh timer.
- **Vault:** egg walls now drop eggs into a 3-slot vault, where each incubates for 60 s × zone (oldest hatches first). If the vault is full, the egg hatches immediately. Eggs bought at stands still hatch instantly and can't be stolen.
- **Shields:** 10 minutes for brand-new profiles and 3 minutes after being raided successfully. Attacking drops your own shield.
- **Cooldowns:** 60 s per raider and 5 minutes per raider → target pair. Both are kept in memory and reset when the server restarts.
- **Studio only:** a "Training Dummy" target (userId −1) with 100 clones, 💰1K and 1 vault egg, reset after each raid.

**Bit 5 playtest (2026-11-05, seed 200 clones, against the Dummy):**
- Specs: 40/40. Lint: clean.
- The board showed the 9:45 new-player shield and the Dummy as Ready.
- At 90%, the preview read "Send 192 vs 120 · 61% win".
- The Egg raid (real clicks) was won: a Backyard Egg went into the vault at 0:59, 51 clones were lost (25% of 205), the shield dropped and the cooldown showed.
- Retrying got "Raid cooldown 0:49" from the server. After 62 s the egg hatched into a Pup, which auto-equipped.
- **Still to test:** a real 2-player raid (Test → Clients and Servers, 2 players): the defender's message, their coins or vault changing, and the 3-minute shield.

**Bit 6 files:**
- `ShopConfig` (shared catalog and effect math)
- `Entitlements` (ServerScriptService; in-memory pass ownership, avoids require cycles)
- `ShopService` (`ProcessReceipt`, pass checks, Studio `DevGrant`)
- `ShopController` (🛒 SHOP panel)
- Lucky weights and the shop-only `Exclusive` rarity in `PetConfig`
- `DataService.SaveNow` / `CanSave`
- `tests/ShopConfig.spec.luau`
- `DATA_VERSION` 5 adds `receipts` (last 50 ids). `ABS_MAX_SLOTS` (9) and `ABS_MAX_VAULT` (6) cap stored data, including pass extras.

**Catalog:**

| Gamepass (forever) | Effect | Display price |
|---|---|---|
| 2× Spawn | Spawn rate ×2 | R$199 |
| Lucky Eggs | Rare, Epic and Legendary ×3; odds are 30 / 25 / 30 / 13.5 / 1.5 and shown on every egg sign | R$149 |
| Auto-Tap | +3 taps' worth of clones per second | R$99 |
| +1 Pet Slot | +1 equip slot | R$249 |
| Big Vault | +3 vault slots | R$79 |

| Product (repeatable) | Effect | Display price |
|---|---|---|
| Coin Pouch | Coins worth 3 eggs in your zone | R$25 |
| Coin Chest | Coins worth 20 eggs in your zone | R$149 |
| Exclusive Clone Cat | +600% spawn (zone-scaled). Never rolls from eggs | R$399 |

**Rules:**
- No item touches raids (the spec checks this).
- Products are idempotent: each receipt id is stored, the grant is saved with `SaveNow` before `PurchaseGranted` is returned, and a failed save returns `NotProcessedYet`.
- The Exclusive pet waits for free pet storage before granting.

**Setup still needed:**
- Create the 5 passes and 3 products on the Creator Dashboard (Monetization) and paste each ID into `ShopConfig.luau`.
- While an ID is 0: live servers show "Coming soon", and Studio grants the item through `DevGrant`.

**Bit 6 playtest (2026-11-05, Studio DevGrant, real clicks):**
- Specs: 46/46. Lint: clean.
- 2× Spawn: rate +1 → +2/s, and the button showed "Owned ✓".
- Coin Pouch: 💰0 → 300.
- +1 Pet Slot: slots 3 → 4. Big Vault: vault 0/6.
- Exclusive Clone Cat: granted and auto-equipped, rate +7/s.
- Auto-Tap: +30 clones in 3 s, which is exactly 3 × (7 + 3 × 1).
- **Studio caveat:** `multi_edit` with `replace_all` silently skipped four replacements in the Studio copy of PetService. I fixed them with explicit edits. The repo file was correct throughout.


## 18. Echo Ronin Skin (2026-11-06)
- First clone skin, exported as a GLB with animated mesh VFX: [[Projects/Clone-Army/assets/skins/EchoRonin/Echo-Ronin]]. 9,722 tris, R15 bone names, 5 clips (`Idle`, `Run`, `Spawn`, `PlusOne`, `Merge`).
- Built headless by `tools/build_echo_ronin.py` and checked by `tools/preview_glb.py` (GLB round-trip renders in `assets/skins/EchoRonin/previews/`).
- **Not yet in game:** not imported into Studio. VFX visibility per clip needs a client toggle, because Roblox ignores bone scale.

## 17. World Map (2026-11-06, v2: floating islands)
Styled after **+1 Anime Eyes** (`References/Games/Plus1-Anime-Eyes`, screenshots: studded floating stage worlds, purple path + dark trim, stone lanterns, red torii, voxel hills, "STAGE 1 / RECOMMENDED CHAKRA" banner) and [[Map - Simulator Zone Worlds - Zone Chains, Gate Placement and World Hubs]]. Re-themed for Clone Army.
- **No baseplate.** Every zone is a floating island in open sky: studded top (collides), dirt layer, rocky root. Off the island is air.
- **Lane:** studded path in the zone's colour, low trim on both edges, stone lantern pair between every two walls. Side rails are invisible but still stop walking round walls.
- **Gates:** red torii `+1 CLONE ARMY` at the lane start; one torii `ZONE n: NAME` at every zone entrance.
- **Hub island:** studded purple spawn plaza with a glowing clone ring, lantern path into the lane, voxel trees and hills, three small floating islets. Invisible fence round its edge.
- **8 themed zones**, 24 voxel props each (90° snapped): Backyard (block trees, stepped hills, fences, doghouses, flowers) · Suburb (stepped-roof houses, mailboxes) · City (neon-striped towers, lamps, `+1 CLONE!` billboards) · Factory (smokestacks, crates, pipes) · Desert (stepped pyramids, cacti, mesas) · Ice (ice spikes, snowmen, snowy pines) · Volcano (lava rocks, lava pools, spires) · Space (crystals, asteroids, ringed planets).
- **Zone entry:** `ZoneAtmosphereController` eases lighting to the zone mood and pops a pink banner `ZONE n: NAME / RECOMMENDED POWER x` (first wall's HP).
- **Wall debris:** `Debris` collision group never collides with `Characters` (or itself), so broken-wall pieces land on the floor and players walk straight through them.
- **Files:** `MapConfig` (shared, pure, specced), `MapService` (server: islands, props, gates, collision groups), `ZoneAtmosphereController` (client), `LaneService` (path colour + invisible rails), `LaneController` (debris group).

## 16. Analytics (2026-11-05)
- `TelemetryService` wraps Roblox AnalyticsService (Creator Dashboard → Analytics). Every call is pcall-wrapped and spawned, so it never blocks or breaks gameplay.
- **Onboarding funnel:** Joined → First Wall → First Pet → First Rebirth → First Raid. Each step is logged once per player; `profile.onboardSteps` (`DATA_VERSION` 7) is a bitmask of steps already logged.
- **Economy (currency "Coins"):**
  - Sources: Wall (Gameplay), RaidLoot (Gameplay), Daily (TimedReward), Code (Onboarding), CoinsSmall/CoinsLarge (IAP).
  - Sink: Egg{zone} (Shop).
  - Each event carries the ending balance.
- **Custom events:** "Raid" (1 = won, 0 = lost) and "Rebirth" (the new count).
- **Status:** lint, types and the build are clean. **Not yet run in Studio:** my Studio session closed before the sync. It needs a play test on the published place, where AnalyticsService actually records.

## 15. Mobile Layout (2026-11-05)
- **Problem:** fixed-pixel panels (460–520 px tall) and the left button column (about 245 px below center) didn't fit a 375 px-tall landscape phone.
- **Fix:** `UiConfig.scaleFor` = clamp(min(W/1000, H/560), 0.5, 1). `Lib/Responsive.attach` puts a `UIScale` on all 7 ScreenGuis and follows viewport and orientation changes, so the UI is always laid out on a canvas of at least 1000×560 and then shrunk. Desktop stays at 1. The shop panel was trimmed from 520 to 460 px (its list scrolls).
- **Checker:** `node Projects/Clone-Army/tools/layout-check.js` models every HUD element and panel and checks 7 devices for off-screen or overlapping elements (exit 1 on any).

| Device | Scale | Text | PETS button |
|---|---|---|---|
| Desktop / laptop / iPad | 1.00 | 16 px | 130×48 |
| iPhone 14 landscape | 0.70 | 11 px | 91×33 |
| iPhone SE landscape | 0.67 | 10.7 px | 87×32 |
| Small Android landscape | 0.64 | 10.2 px | 83×31 |
| Portrait phone | 0.50 (clamped) | 8 px | 65×24 |

- **Before / after:** without scaling, 4 of 7 devices fail. With it, 7 of 7 pass. Specs: 61/61.
- **In Studio:** at the 1000×796 viewport, all 7 UIs carry scale 1.00, and the engine-measured button rects don't overlap.
- **Still to check:** the real look on Studio's Device Emulator (Test → Device), especially iPhone SE. Phone games default to landscape, so the small portrait scale is a fallback only.

## 14. Raid Visuals (2026-11-05)
- After a raid is resolved and applied, `RaidService` sends `RaidFx { attacker, target, won, sent }` to all clients. It is display only.
- `RaidFxController`:
  - Glowing clone silhouettes (2 neon parts each) charge in hopping arcs from the attacker to the defender. For the Studio dummy they run 40 studs ahead.
  - The count is 6 + 2·log10(sent), capped at 16, staggered 0.05 s apart, with a 1.2 s run.
  - On impact: a gold burst with "⚔ VICTORY!" on a win, or a red burst with "🛡 DEFENDED!" on a loss. Everything is in one folder destroyed about 2 s later.
  - Skipped when more than 300 studs from the camera.
- **Verified:** a real-click raid on the Dummy with 199 sent spawned 10 ghosts (20 parts), already 21 studs out mid-charge. It showed "🛡 DEFENDED!" (the raid lost, matching the server banner) and cleaned up. Specs: 57/57.
- **Not yet verified:** what the defender and bystanders see. It needs the 2-player session.

## 13. Retention: Daily, Codes, Leaderboard (2026-11-05)
- **Daily streak:** `RewardService.ClaimDaily`. A 7-day cycle pays coins worth 1 / 2 / 3 / 4 / 5 / 7 / 12 eggs of your current zone, plus a free vault egg on days 3 and 7. A missed day restarts the streak. Days are UTC (`RetentionConfig.claimState`).
- **Codes:** `RewardService.RedeemCode`. The list lives in `src/server/CodeList.luau`, which is server-only so unannounced codes can't be read. Input is trimmed and uppercased, letters and digits only, up to 32 characters. Each code can be redeemed once per profile, and codes can carry `expires`. Starter codes are **LAUNCH** (10 eggs' worth + a vault egg) and **CLONES** (5 eggs' worth). **BETA** has already expired and is kept as a template.
- **Leaderboard:** `LeaderboardService`. A "🏆 Top Rebirths" board left of spawn shows the top 10 from the OrderedDataStore `CloneArmyRebirths_v1`. Scores are written on rebirth, every 5 min and on leave, only when changed (retried on failure). The board refreshes every 60 s and shows "offline" when DataStores are unavailable.
- **UI:** `RewardController`. The 🎁 REWARDS button (right side, above SHOP) shows a "!" badge when the reward is ready, and the panel opens itself once per session when a reward is waiting. It holds the 7-day row, CLAIM, a code box, REDEEM (or Enter), and result messages.
- `DATA_VERSION` 6 adds `dailyDay`, `dailyStreak` and `codes` (100 max).
- **Verified (real clicks and typing):**
  - The panel opened itself with the badge showing.
  - CLAIM DAY 1 paid 💰100, then the button changed to "Come back tomorrow".
  - Typing "launch" paid 💰1K plus a Backyard vault egg. Repeating it gave "Already redeemed", and "nope" gave "Invalid or expired code".
  - The leaderboard showed its offline message (unpublished place).
  - Specs: 57/57.

## 12. Sound Effects (2026-11-05)
- `SoundConfig` (shared) holds every sound effect: id, volume, pitch jitter, a per-second cap, an optional max length, and the source.
- `Lib/Sfx` (client) preloads them under `SoundService.CloneArmySfx` and clones one per play, so overlapping sounds work.

| Event | Sound | Source |
|---|---|---|
| Tap (CLONE!/E) | tap, ±12% pitch, max 8/s | community |
| Merge pop-up | merge chime | community |
| Wall smashed | smash and coin | licensed (Pro Sound Effects) + community |
| Hatch reveal | hatch sting, cut at 2.2 s | licensed (APM) |
| Rebirth | rebirth sting | licensed (APM) |
| Raid sent or received | raid horn | community |

- All 7 IDs load in Studio.
- **Before launch:** listen to the 4 community sounds and replace any you don't like with licensed or your own uploads. It's one line each in `SoundConfig` (Launch-Checklist §2).
- **Verified:** all 7 preload. 20 fast E presses were capped by the sliding 8-per-second window (9 playing across about 1.1 s). A wall smash played the smash and coin sounds. Specs: 51/51.

## 11. Onboarding Tutorial (2026-11-05)
- `TutorialConfig` (shared): 5 steps and a pure `currentStep(state)`.
- `TutorialController`: banner (step n/5 and a Skip button), a pulsing outline on the button to press, and a glowing beam to the target lane wall.

| Step | Prompt | Done when |
|---|---|---|
| 1 | Tap CLONE! (E) | Clones ≥ 10 |
| 2 | Smash the wall (beam to wall 1) | Any wall broken |
| 3 | Wall 5 drops a free egg (beam to wall 5) | ≥ 1 equipped pet |
| 4 | Open 🐾 PETS (P) | Pets panel opened |
| 5 | Beat the boss, then ♻ REBIRTH (beam to wall 10, pulse on the button) | Any rebirth, then "🎉 Tutorial complete!" |

- **Nothing new is saved.** The state comes from replicated attributes (`Clones`, `Zone`, `WallsBroken`, `Rebirths`, `PetRarities`) plus "pets panel opened" this session. Returning players skip the steps they've done, and nothing renders until the profile has loaded.
- **Pointer targets retry every second** until found, which covers walls that are streamed out and UI that is still building.
- **Verified in Studio (real input):**
  - Step 1 pulsed CLONE!.
  - After the wall broke, step 3 beamed to Wall 5.
  - After a hatch, step 4 pulsed PETS.
  - Pressing P gave step 5: the REBIRTH pulse and a beam to Wall 10, with the old pulse cleaned up.
  - Skip hid the banner and removed the beam.
  - Specs: 51/51.

## 10. Shared Armies (2026-11-05)
**Everyone sees everyone's army and pets.**
- `ArmyView` and `PetView` (`src/client/Views/`) are per-player client views driven only by replicated player attributes: `Clones` and `Rebirths` (CloneService) and `PetRarities` (PetService, e.g. "Rare,Common"). No new remotes.
- `CloneArmyController` and `PetFollowerController` keep one view per player.
- Your own army draws up to 30 units with camera fade. Each other player's draws 6 units (`CloneConfig.OTHER_RENDERED`).
- Other armies are culled once a second: hidden beyond 250 studs from the camera, and only the 8 nearest are drawn.
- Views export a small `Handle` interface, because Luau class types don't unify across modules.
- **Verified solo:** 1,239 clones rendered as 15 units, and 3 hatched pets gave `PetRarities` = "Uncommon,Common,Common" with 9 parts.
- **Not yet verified:** the other-player path (6 units, culling). It needs the 2-player session.

## 9. Balance Pass (2026-11-05)
Tool: `node Projects/Clone-Army/tools/balance-sim.js [hours] [taps/s] [json overrides]`. It mirrors the shared config math, and its defaults equal the live tuning. The modelled player:
- buys the best affordable egg,
- deletes weaker pets when storage is full,
- rebirths as soon as allowed.

**Problems found with the original tuning:**
- The zone 1 boss fell at 5 min and rebirths came every ~2 min (zone 4 by minute 28).
- After the Space gate capped, rebirths chained endlessly and the spawn rate overflowed to infinity.
- With no way to delete pets, storage filled at 100 and the mid-to-late game stalled for 40–120+ h.

**Changes:**
- `WALL_GROWTH` 1.6 → **1.83**
- `ZONE_GROWTH` 8 → **6**
- `COIN_SHARE` 0.5 → **0.25**
- Rebirth bonus: ×1.5 compounding → **+50% additive**
- **Ascension:** past the last gate (21+ rebirths), each rebirth also needs Space boss HP × 2^extra clones.
- **Delete pet:** a 🗑 button on unequipped cards with a "Sure?" second click. The server refuses to delete equipped pets.

**Resulting curve** (active = 1 tap/s):

| Milestone | Active | Idle |
|---|---|---|
| First wall | 5 s | 10 s |
| First egg bought | 1m40 | 3m13 |
| First rebirth | 15.5 min | 22 min |
| Zone 2 boss | 47 min | 60 min |
| Zone 4 boss | 3.4 h | 4.3 h |
| Space boss | 22 h | 25 h |
| Lane complete | 27 h | 28 h |
| Endgame rebirths | ~1 per 30 h+, slowing (ascension doubles) | same |

**Verification:**
- Specs: 47/47. Lint: clean.
- In Studio, wall labels read 10 / 18 / 33 with the boss at 4.6K.
- Delete with two real clicks took pets 4 → 3, and equipped cards show no 🗑.

**Not modelled by the sim:** raids, gamepasses and offline gain. These speed up paying or very active players.

## Related
- [[Projects/Dropper/README]] (reusable systems)
