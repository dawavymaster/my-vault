> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: ufo-for-eggs
tags: [game/ufo-for-eggs, reference, system]
updated: 2026-10-21
status: active
sources:
  - .tools/UFOForEggs git log (495 commits, 2026-10-15..2026-10-20)
  - UfoConfig.luau, UfoServer.luau, Install.luau, CONTRACT.md, AGENT_BRIEF.md
  - UFO for Eggs/HANDOFF 2026-10-21.md, STATUS.md, Product IDs.md
  - skill ufo-for-eggs-dev (SKILL.md + references/architecture.md)
---
# UFO for Eggs Hub

#game/ufo-for-eggs #reference

> [!info] At a glance
> **Swoozy Games** Roblox game. You fly a UFO down a long lane of themed zones, beam an egg out of the ground, escape the zone's giant guardian, then hatch the egg on your plot so the animal earns Cash. The game is a **release candidate**: it is **not published yet** (owner said "Not yet", HANDOFF 2026-10-21).
> Home: [[Swoozy HQ]] · Words: [[Swoozy Glossary]] · Sister game: [[Egg VS Egg Hub]] · Template: [[Swoozy Template Architecture]]

![[UFO for Eggs/Screenshots/RC_A1_meter_tap_2026-10-19.jpg|600]]

## IDs

| What | Value | Source |
|---|---|---|
| Place id | `119930753740257` | AGENT_BRIEF.md, SKILL.md |
| Universe id | `10771133692` | AGENT_BRIEF.md |
| Studio window title | "Ufo For Eggs" (the old local `UFO for Eggs.rbxlx` is obsolete) | SKILL.md §5 |
| Code repo | `Notes\Roblox\.tools\UFOForEggs` (local git, no remote) | SKILL.md |
| Max players per server | 5 (Creator Hub read-back) | Product IDs |
| DataStore key prefix | `UFOForEggs` (store names in [[UFO Save Schema]]) | UfoServer.luau L36 |
| Admin user ids | two, kept server-only in `UfoAdmins.luau` + `SERVER_ADMINS` | UfoServer.luau L21-33 |
| Build tag | `C.BUILD = "2026-10-18a"` (bump on every publish) | UfoConfig.luau L400 |

### Game passes (7)
All live in `C.Passes` (UfoConfig.luau L147-157). Prices are list prices; **Managed Pricing is ON**, so the live price can differ.

| Key | Name | R$ | Pass id | Gift product |
|---|---|---|---|---|
| Coins2x | 2x Cash | 149 | 2040045976 | GiftCoins2x 3719759055 |
| VIP | VIP (x1.5 Cash, 2x daily, gold tag + trail) | 249 | 2040015998 | GiftVIP 3719759124 |
| Luck2x | 2x Luck (**paid random**) | 199 | 2040183873 | GiftLuck2x 3719759164 |
| FastHatch | Fast Hatch (eggs grow 2x) | 199 | 2039524118 | GiftFastHatch 3719759202 |
| AutoHatch | Auto Place | 99 | 2038018230 | GiftAutoHatch 3719759243 |
| BiggerPen | Bigger Pen (+3 cells) | 99 | 2037964267 | GiftBiggerPen 3719759294 |
| ActivePlus2 | +2 Active Pets | 149 | 2040039983 | GiftActivePlus2 3719759333 |
| FasterHelper | Faster Helper (Helper UFO 2x) | 199 | 2043260323 | none (`NoGift`, dfa04b3) |

### Developer products (headline set)
The full list (about 60 ids in 4 batches) is in Product IDs. The ones that matter most:

| Key | Name | R$ | Product id | Kind |
|---|---|---|---|---|
| Starter | Starter Pack (once, 24 h window) | 49 | 3719342366 | Starter |
| ProPack | Pro Pack (once) | 99 | 3719343997 | Pack |
| EventEgg | Event Egg (**paid random**, min Rare) | 49 | 3720444029 | EventEgg (dfa04b3) |
| GrowAll | Grow All! | 9 | 3719357774 | GrowAll (932c2c3) |
| Deal | Daily Deal (rotates by UTC day) | 15 | 3719756785 | Deal |
| ServerLuck | 2x Server Luck 15 min (**paid random**) | 36 | 3719757789 | core |
| Spins3 / Spins9 | +3 / +9 wheel spins (**paid random**) | 19 / 89 | 3719357674 / 3719357751 | WheelSpins |
| Cash1..Cash5 | Cash Pack / Bag / Crate / Vault / MEGA | 9 / 29 / 89 / 199 / 399 | 3719631927 .. 3719797639 | CashPack (minutes of your income) |
| ThrustStep1-4, SpeedStep1-4 | +1 stand step, banded by level | 18-149 | 37193441xx-3719344417 | StatStep |
| SkipHatch1-5, SkipPen1-8, SkipActive1-5, SkipRebirth1-6 | contextual "skip the Cash price" buys | 3-3999 | see Product IDs | Skip* |
| ThrustMult1-4 | Thrust gain x1.5 / x2 / x3 / x4 | 5-29 | 3719757955 .. 3719758101 | ThrustMult |
| Skin* (5) | cosmetic UFO skins | 19-129 | 3719758842 .. 3719759020 | Skin |

> [!warning] Never sold (Lune test `no_pay_to_escape`)
> Flight Speed as a flat stat, shields, guardian slow, keep-egg or revive, zone unlocks, auto-launch or auto-escape, timing help (UfoConfig.luau L143-145). Owner rule in HANDOFF 2026-10-21: never sell escapes, flight speed or zone unlocks.

### Badges
Three badges are defined in `C.Badges` (Welcome!, Legendary Hatch!, Secret Found!), copied from Throw an Egg. **All three still have `Id = 0`**, so they are skipped at runtime until the owner creates them in Creator Hub (UfoConfig.luau L287-291; UfoPlotServer.luau ~L2037).

## Pitch
A kid-friendly **UFO egg-stealing simulator**. Buy Thrust so your UFO flies further down a 12,750-stud lane of 9 zones (Pip Pasture to Zorb Moon). Each launch has a **timing meter** (WEAK / GOOD / GREAT / PERFECT) that decides how far you land. Your UFO digs an egg out of the ground, the zone's guardian bursts out behind it, and you **hold W to fly home** before it catches you. Secured eggs hatch on your plot into one of about 90 animals that earn Cash every second, which buys more Thrust, Speed, pen space and UFO tiers. The main reference for look and systems is **Throw an Egg** (owner, 2026-10-16), with Steal An Egg filling gaps (Throw-an-Egg-Look, Steal-An-Egg-Look).

## Core loop

```mermaid
flowchart LR
    A["Buy Thrust and Speed at the stands"] --> B["Board your UFO on your launch pad"]
    B --> C["Timing meter: tap on the green"]
    C --> D["Auto launch down the lane"]
    D --> E["Extraction: egg rises, size counts up"]
    E --> F["Guardian bursts out behind the egg"]
    F --> G{"Hold W to fly home"}
    G -- "crossed the Safe Gate" --> H["EGG SECURED"]
    G -- "caught or timed out" --> X["Caught - back to your pen, no egg"]
    H --> I["Place egg on your plot"]
    I --> J["Egg grows, then hatches by itself"]
    J --> K["Animal earns Cash per second"]
    K --> A
    X --> A
```

> [!note] How the loop changed
> The original locked loop started with **TRAIN** at trainer stations (SKILL.md). On 2026-10-18 the owner removed the trainers: Thrust and Speed now come only from **buying stand items** (8d9ae2e, b8e8ac3, TUNING 7.9d). Ready eggs **hatch by themselves** since 0af20c2 (no hold step), and Auto Place pass owners' eggs place themselves (ede2f29).

## Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        CFG["UfoConfig - all numbers, products, odds"]
        PURE["UfoMath + UfoSim - pure, strict, Lune-tested"]
        SH["UfoEggLook, UfoAnimate, UfoPlace, UfoHelperConfig, UfoHelperSim"]
        REM["UfoRemotes: Act, State, Fx + unreliable EscapeState, Snap, Ghosts"]
    end
    subgraph SSS["ServerScriptService.UfoServer - core"]
        CORE["Saves + session lock, receipts, PolicyService, anti-cheat, admin, analytics, Studio test hook"]
        SP1["Game plug-ins: Train, Plot, Run, Guardian, Rebirth, Wheel, Events, Fuse, FreeRewards, Helper, Walk, Vip, Notify"]
        SP2["Template plug-ins: Rewards, Shop, Social ON - Profile, Trade OFF"]
        SPC["Children: Run.Carry, Run.Phases, Run.Podium, Run.Tests, Plot.Tests"]
    end
    subgraph SPS["StarterPlayerScripts.UfoClient"]
        UI["UI kit + Hud"]
        CP["Client plug-ins: Plot, Run, Escape, Train, Stands, Index, Rebirth, Wheel, Shop, Social, Fuse, FreeRewards, EventFx, Alive, CarryArms, Helper, HelperUI, Vip, Notify, Vis"]
    end
    CP -- "Act kind, args" --> CORE
    CORE -- "State view" --> UI
    CORE -- "Fx events" --> CP
    CP -- "EscapeState 28-byte buffer, max 20 per s" --> SP1
    SP1 -- "Snap guardian about 15 Hz" --> CP
    CFG --> CORE
    CFG --> CP
    PURE --> SP1
    PURE --> CP
```

- **Plug-in rule:** a server plug-in is `return function(ctx)`, a client plug-in is `return function(U, H)`. The loader skips any module whose `C.Features[name] == false` (UfoServer.luau ~L1743; Install.luau L13-31).
- **Installer:** `Install.luau` downloads every file from `127.0.0.1:8766`, compile-checks all of them first (one bad file = nothing installed), then replaces. It installed **66 files** at the last RC turn (HANDOFF 2026-10-21).
- **Map:** `UfoWorldBuilder.luau` (198 KB) builds the map in Edit mode only. It is never installed and there is no runtime map generation. Models come from `UfoModelBuilder.luau` + `UfoModelAnimalsA/B.luau`.
- **Server decides everything.** `F.transition` is the only writer of run state. See [[UFO Run State Machine]].
- **Lineage:** born from Egg VS Egg's `EggServer` (UfoServer.luau L5). Shared parts are listed in [[Receipts and Security Model]] and [[Swoozy Template Architecture]].

## Features

| Feature | Status | Evidence |
|---|---|---|
| Launch, timing meter, auto launch | Done, VERIFIED in Studio | RC rows A1/A3, STATUS 2026-10-19 |
| Extraction + guardian emerge cutscene | Done | b893070, 89f6922 |
| Escape chase (TAE "tsunami" rules, instant catch) | Done, VERIFIED (escape after Speed buy) | 2b10809, 2821882, RC3 A6 |
| 9 zones, 9 guardians (Cluckzilla .. Zorblax) | Done; zone 9 Zorb Moon added 2026-10-19 | 2679238, TUNING 7.43 |
| About 90 species, 7 rarities, 7 mutations, 8 size tiers | Done | UfoConfig ANIMALS / EGGS, ad604a3 |
| Plot, pens (3 rectangle steps), egg placing, hatch timers | Done, pen steps VERIFIED in Play | 0d0952e, V82 shots |
| Buy-only Thrust (18 levels) and Speed (8 levels) stands | Done | 8d9ae2e, 32206de, 28e5400 |
| UFO tiers 1-6 (Cash) + 5 Robux skins | Done | 73e281f, e3a5288 |
| Rebirth ("Warp", max 25) + Skip Rebirth products | Done | 110a294, 019f41d |
| Spin wheel (1 free per day) | Done | df6e07b |
| Server events (Meteor, Gold Rush, Toxic, Ruby, 2x Hatch) + event tokens | Done | 5731448, d17f910 |
| Randomness: scatter landing, luck rings, guardian moods, Lucky Zone, Mystery eggs | Done | dde3143 |
| Fuse machine (3 into 1) + Free Rewards | Done | 41987cf |
| Helper UFO idle loop + Faster Helper pass | Done; tap the saucer to open the panel | 38ab2bb, 736965b, cbc74b0 |
| Friend Boost (+10 % per friend, cap +50 %) | Done; pill not seen in play (no friend) | 6d58761 |
| Daily, playtime gifts, quests, codes, online rewards, mails | ON (`C.RETENTION_READY = true`) | 4cdddb7 |
| Shop (TAE sections) + 7 passes + about 60 products | Done, ids wired | 31bd592, 9aa7dd5 |
| Analytics (10 funnels) | Done | 397cf5e, af14db3 |
| Notifications (Open Cloud) | Code done; **blocked** until the owner creates the key + message ids | UfoNotifyServer.luau, Notifications Setup |
| Badges | Defined, **Id 0** (owner creates) | UfoConfig L287 |
| Trade, Profile, Inventory, Gems, Levels | Installed but OFF | `C.Features` L394 |
| Multiplayer test (2 players), full device UI sweep | **Not done** | HANDOFF 2026-10-21 "Unchecked" |

> [!warning] Open before publish (HANDOFF 2026-10-21, RC Checklist 2026-10-19)
> - RC rows A4, A5, A7, A9, A10, A12-A14, D2, D4, D5 and E are UNVERIFIED.
> - An integrator was installing f0b292d / 28e5400 / cbc74b0 / 6994a00 / 1aa2d7c when the session ended; its state is unknown.
> - At publish: turn `UfoFreshTest` OFF, delete `ServerStorage.OwnerReference` (owner OK), save, publish, check version history.

## Timeline

```mermaid
timeline
    title UFO for Eggs - commits per day (495 total)
    2026-10-15 : 10 commits : template copy and blank place : vertical-slice contract : math, run, plot, client, world slice : loading screen removed
    2026-10-16 : 33 commits : Steal An Egg map and HUD restyle : 5 zones, 35 species, guardians : UFO tiers, training ladder : rebirth and wheel : TAE UI kit : analytics
    2026-10-17 : 98 commits : map V8 and zones 6-8 : launch-first onboarding : guardian emerge and hold-to-fly : randomness design : events, fuse, free rewards : first product ids
    2026-10-18 : 238 commits : animal restyle and Motor6D rig : trainers removed, buy-only stands : 7 passes and 38 products wired : security review rounds : tsunami chase retune
    2026-10-19 : 110 commits : zone 9 Zorb Moon : Helper UFO and Friend Boost : pen rectangles, SAVE V4 : cabin ride home : RELFIX and RC checklist
    2026-10-20 : 6 commits : Event Egg and Faster Helper ids : receipt review fixes : Speed L1 80 dollars : odds order fix
```

### Key commits

| Hash | Date | What |
|---|---|---|
| 1b4baf6 | 10-15 | Template copy + blank place (start of the repo) |
| 60410cb | 10-15 | Run state machine + guardian plug-ins with selftests |
| e9bef9f | 10-15 | First real-instance slice map + UfoAssets placeholders |
| d467896 | 10-16 | 5 zones, per-zone guardians, 35 species |
| 110a294 | 10-16 | Rebirth (Warp) + Spin Wheel |
| 954a590 | 10-16 | Fix B: session GUID save, corrupt-save kick, lock wait |
| cd07c16 | 10-17 | 11-step launch-first onboarding |
| dde3143 | 10-17 | Randomness: scatter, luck, moods, events, Lucky Zone, Mystery |
| 21ac9cc | 10-17 | Instant guardian catch (swept relative path) |
| 8d9ae2e | 10-18 | Trainer stations removed, buy-only ladder |
| 31bd592 | 10-18 | 7 game passes + 38 developer products wired |
| d460077 | 10-18 | Security review: swept catch, Act ban policy, money guard |
| 42a56c1 | 10-18 | Security round 2: save size gate, schema gate, BindToClose order |
| 2679238 | 10-19 | Zone 9 Zorb Moon (Zorblax, Cluckzilla, alien animals) |
| 4d357c6 | 10-19 | `UfoFreshTest` per-Play fresh DataStore scope (Studio only) |
| 0d0952e | 10-19 | Pen steps are filled rectangles (SAVE V4 migration) |
| 71e60e7 | 10-19 | RELFIX release bug fixes + Event Egg odds fix |
| dfa04b3 | 10-20 | Event Egg 3720444029 + Faster Helper 2043260323 wired |
| f0b292d | 10-20 | Receipts never roll back; Random receipts wait for PolicyService |
| 6994a00 | 10-20 | Rarer egg tiers never above commoner (`oddsorder` suite) |

## Gallery

| | |
|---|---|
| ![[UFO for Eggs/Screenshots/RC2_A5_chase_8s.jpg\|300]] | ![[UFO for Eggs/Screenshots/RC3_11_escape_speed82_egg_secured.jpg\|300]] |
| Cluckzilla chase on Pip Pasture | EGG SECURED after the Speed buy |
| ![[UFO for Eggs/Screenshots/RC3_07_forest_landing.jpg\|300]] | ![[UFO for Eggs/Screenshots/RC3_02_run1.jpg\|300]] |
| Mossy Hollow landing during Toxic Fog | Plot: growing egg, Upgrade Pen sign, Equip Best |
| ![[UFO for Eggs/Screenshots/V90_01_shop_odds.jpg\|300]] | ![[UFO for Eggs/Screenshots/RC3_09_hatch_sequence.jpg\|300]] |
| Shop with shown odds (Server Luck) | Hatch sequence frames |
| ![[UFO for Eggs/Screenshots/V77_zonebar_1080p.jpg\|300]] | ![[UFO for Eggs/Screenshots/RC3_10_event_egg_prompt.jpg\|300]] |
| TAE-style zone bar (1080p) | Event Egg purchase prompt |
| ![[UFO for Eggs/Screenshots/RC3_05_return_glide.jpg\|300]] | ![[UFO for Eggs/Screenshots/2026-10-19_toxic_hud_tokens.jpg\|300]] |
| Glide home, avatar still seated | Toxic Fog event HUD |
| ![[UFO for Eggs/Screenshots/RC3_01_after_board.jpg\|300]] | ![[UFO for Eggs/Screenshots/V90_event_egg_odds.jpg\|300]] |
| Boarded on the launch pad | Event Egg odds |

## Key notes

**Where we are**
- HANDOFF 2026-10-21 - start here in a new chat
- STATUS - newest lines at the bottom
- RC Checklist 2026-10-19 · Release Readiness 2026-10-19 · Verify Batch 2026-10-19

**Spec and numbers**
- MASTER_DIGEST (then one Part of MASTER_PROMPT_FULL by line range) · CONFLICTS · DECISIONS · TUNING · Product IDs · Asset IDs · Randomness Design 2026-10-17
- Design doc 2026-10-12-ufo-for-eggs-design · UFO for Eggs Brief · 00_INDEX

**System notes (this hub)**
- [[UFO Run State Machine]] · [[UFO Economy and Odds]] · [[UFO Save Schema]] · [[Receipts and Security Model]]

**Audits and reviews**
- Security: Security Review 2026-10-17 overhaul, Security asset 6738245247, Code Review Full 2026-10-18, and the template-era Security Review 2026-10-10
- Copy audits vs Throw an Egg: TAE Copy Audit 2026-10-20 - Polish, TAE Compare R14 2026-10-19, TAE Core Loop Balance 2026-10-19, TAE Luck and Eggs 2026-10-19
- Playtests: Playtest Sweep 2026-10-19, Kid Playtest 2026-10-19, Bug Sweep 2026-10-19, UI Check 2026-10-19

**References**
- Throw-an-Egg-Visual-Bible · Throw-an-Egg-UI · Throw-an-Egg-Map · Throw-an-Egg-Chase-Moments · Full-Game-Progression

**Studio-wide**
- [[Swoozy HQ]] · [[Agent Team and Loop Workflow]] · [[Owner Rulings Index]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · Design Rules · Lessons Learned

> [!tip] Working on this game
> Load the skills `roblox-game-studio` then `ufo-for-eggs-dev`. Every agent follows `AGENT_BRIEF.md` in the repo. After any `.luau` edit, `local\check.ps1` must print `CHECK PASS`. The Studio selftest last passed **651/651** (RC3, 2026-10-20).
