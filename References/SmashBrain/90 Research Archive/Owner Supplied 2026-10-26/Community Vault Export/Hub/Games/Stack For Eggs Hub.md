> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: stack-for-eggs
tags: [game/stack-for-eggs, reference]
updated: 2026-10-21
status: built in one day (2026-10-11), saved in Studio, NOT published; all agents stopped 2026-10-11
sources:
  - .tools/StackForEggs/AGENT_BRIEF.md, CONTRACT.md, LESSONS_DIGEST.md, Install.luau, product_ids.json (file dates 2026-10-11)
  - Stack For Eggs.md, Stack For Eggs Creator Hub.md, Design Rules.md "Stack For Eggs"
  - Request History/2026-10-11.md
---

# 🗼 Stack For Eggs - Hub

> [!info] One line
> A literal 1:1 copy of **"[🦈] Throw An Egg!"** with one twist: you **STACK** random items into a tower instead of throwing. The tower falls down the lane, the egg drops from the sky where it lands, and you **run home from that zone's creatures** (they replace the tsunami).
> Main note: Stack For Eggs · Robux checklist: Stack For Eggs Creator Hub · Index: [[Swoozy HQ]]

> [!warning] Status
> The whole game was built on **2026-10-11** by parallel agents (LOOP, BASE, MONEY, HUD, WORLD, MODELS, CREATURES) on top of [[Swoozy Template Architecture]]. It is saved in Studio and **not published**. That evening the owner said "stop all task", so every agent stopped and the place was saved (2026-10-11). There are no later logs, so the current state is **UNVERIFIED**.

## 🆔 IDs

| What | Value | Source |
|---|---|---|
| Place id | `136343803058695` | AGENT_BRIEF.md, Stack For Eggs |
| Universe id | `10770128989` | AGENT_BRIEF.md |
| Owner | Swoozy Games group `33045014`. CONTRACT itself says "(check)", so this is **UNVERIFIED** | CONTRACT.md |
| Admins | `3744109040` + `352164159` | CONTRACT.md |
| Max players | **5** (like the reference; set in Creator Hub 2026-10-11) | Stack For Eggs |
| Developer products | **99** created 2026-10-11 (95 copied from the reference at exact prices + 4 gift products), Managed Pricing **OFF**. Ids are in `StackConfig` IDS and `.tools/StackForEggs/product_ids.json`. Icons not set yet | Stack For Eggs, Stack For Eggs Creator Hub |
| Game passes | **none** (the reference has none; perks are sold as products) | CONTRACT "GAME DESIGN", StackConfig.luau |
| Badges | the reference has "3 badges" to copy. No badge ids found (**UNVERIFIED**) | CONTRACT.md |
| DataStores | `StackForEggs_*` with `StackForEggs_Studio_*` twins (template pattern) | CONTRACT.md |
| Reference game | "[🦈] Throw An Egg!", place `90796158856427` | Design Rules |

## 🎯 Pitch and reference

| | |
|---|---|
| **Copies** | **Throw An Egg** in everything: 5-player servers, plots + pens, hatching, pets with $/s, weights = strength, speed upgrade, rebirths, wheel, playtime, offline earnings, index, fuse, trails, server luck, all 95 products, no gamepasses |
| **Twist** | the throw becomes **stacking**, and the tsunami becomes **creatures** (the owner's creature pack) |
| **Look** | lime checker ground everywhere. Pets and eggs are smooth, rounded blocky toon models (no single voxels), made in Blender. **Never touch Lighting/Sky** (owner skybox). **No loading screen** |
| **Research** | Throw an Egg Research · Throw an Egg References · Throw an Egg 1to1 Reference |

## 🔁 Core loop

```mermaid
flowchart LR
    PAD["Walk onto the Stack Zone<br/>(yellow Safe Zone)"] --> BTN["Press rainbow STACK button"]
    BTN --> MET["Items drop on a pile<br/>5-band meter: Tap to Stop!<br/>PERFECT / EXCELLENT / GREAT / GOOD / OK"]
    MET --> FALL["Tower falls down the lane<br/>height = f(Power, rating)<br/>live distance + NEW BEST"]
    FALL --> EGG["Egg falls from the sky<br/>rarity rolled by 'Luck xN' (2^(m/340))<br/>size 0.5x..24x + mutations"]
    EGG --> RUN["Creatures wake up<br/>RUN home along the path"]
    RUN -->|"caught"| LOST["Egg dropped, respawn at plot"]
    RUN -->|"made it"| PLOT["Place egg on plot<br/>hatch timer (also offline)"]
    PLOT --> PET["Pet in pen earns $/s"]
    PET --> UP["Buy weights (Power), speed,<br/>trails, +EQUIP, rebirth"]
    UP --> PAD
    LOST --> PAD
```
<small>Source: CONTRACT "Core loop (owner's words, exact)", then "ECONOMY FIX" and "NEW FOOTAGE numbers" (2026-10-11).</small>

**Zones:** 13 zones, **250 m each**, in order Plains, Forest, Desert, Snowy, Underwater, Mushroom, Candyland, Sakura, Volcano, Space, Beach, Hacker, Prehistoric (lane `EndZ` 3260 studs, 1 m = 1 stud). The zone only themes the floor; the egg's rarity comes from luck by distance (CONTRACT "NEW FOOTAGE").

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        CFG["StackConfig"]
        SIM["StackSim (pure: height, meter,<br/>distance, luck, egg roll)"]
        ECON["StackEcon (pure curves)"]
        ASSETS["StackAssets (113 models)"]
        REM["StackRemotes: Act / State / Fx"]
    end
    subgraph SSS["ServerScriptService"]
        SRV["StackServer (template core)"]
        SRV --> R1["Rewards"] & R2["Shop"] & R3["Social"] & R4["Profile"] & R5["Trade"]
        SRV --> LOOP["Loop"] --> CRE["Creatures (chaser AI)"]
        SRV --> PLOT["Plot (pens, hatch, pets)"] & PROG["Prog (weights, speed,<br/>trails, rebirth, wheel)"]
    end
    subgraph SPS["StarterPlayerScripts"]
        CL["StackClient"] --> U["UI kit"] & H["Hud"]
        CL --> c1["Shop"] & c2["Social"] & c3["Profile"] & c4["Trade"] & c5["Inventory"] & c6["Loop"] & c7["Plot"] & c8["Prog"]
    end
    SRV <-->|"Act / State / Fx"| CL
    WB["StackWorldBuilder (Edit)<br/>Workspace.World: Plots 1-5, StackZone,<br/>Lane.Zones, CreatureSpawns, Spots"]
    TEST["ServerStorage.StackTest"] --> SRV
```
<small>Source: Install.luau SERVER_PLUGINS / CLIENT_PLUGINS, CONTRACT "Files", "WORLD 1:1". `StackLoading` is still installed as a stub (472 bytes) after the owner removed the loading screen.</small>

**Loop acts** (CONTRACT "GAME DESIGN" + "ECONOMY FIX"): `Stack`, `StackStop(meterValue)` (clamped 0..1; it only picks the rating, and the server decides distance, zone and egg), `Pickup`, `PlaceEgg`, `Hatch`, `SkipHatch`, `Equip`, `Lift(bool)`, `BuyWeight`, `BuySpeed`, `BuyEquip`, `Rebirth`, `Spin`, `ClaimIndex(key|"all")`, `Fuse`, `Sell`, `SellAll`, `SlowMode`. Server→client extras: Fx `PetCash` every 8 s.

## ✅ Features

| Area | Feature | Status (2026-10-11) |
|---|---|---|
| Loop | Stack button, 5-band meter, pile topple, chase cam, NEW BEST, luck rings | ✅ installed, Loop selftests pass |
| Loop | 13 zones × 250 m, distance luck, egg sky-drop + size count-up + mutations | ✅ |
| Creatures | Owner's pack (0 scripts), 27 group-uploaded animations | ✅ |
| Base | 5 plots/pens, hatch timers incl. offline, $/s pets, pen upgrade, equip best | ✅ |
| Base | Pet weight (kg/t) + gender, "+$X" cash pops | ✅ |
| Progression | Weights as hotbar tools, speed, trails, rebirth (now resets Power to 0 like the ref; the earlier economy fix kept it), wheel (6 slices, 24 h free) | ✅ |
| Systems | Index tabs per mutation + CLAIM ALL, fuse ladder, Gold/Toxic global events | ✅ |
| Money | 99 products created, Shop window, odds shown, egg packs blocked by PolicyService | ✅ (product icons ⏳) |
| HUD / UI | Throw An Egg layout, ref window chrome, 6-step tutorial | ✅ 0 HIGH on 4 devices |
| World | 1:1 hub + lane from ref videos, checker ground, 1776 parts, 0 z-fights | ✅ |
| Models | 16 eggs, 14 stack items, 83 chibi pets (Blender toon), `StackAssets` | ✅. More pet models wanted (CONTRACT "MODELS") |
| Hero pet | Qilin (three.js prototype, then rounded-block v3) | 🧪 waiting for owner approval |
| Tests | CHECK PASS (Lune), Studio selftest **PASS 203** | ✅ |
| Launch | Game page, icons | 📝 drafts in `.tools/StackForEggs/Launch` |

> [!bug] Known issues from Stack For Eggs Test 2026-10-11
> The top issue was "no way for new kids to start lifting". It was later fixed by the economy fix (Small Normal weight for $15, tutorial step 6). The selftest flake (egg size bound) was fixed. "Plan is consistent" was flaky about 1 in 4 runs (server).

## 🗓️ Timeline

```mermaid
gantt
    title Stack For Eggs - 2026-10-11 (one-day build; order from Changelog, times from file dates)
    dateFormat  YYYY-MM-DD HH:mm
    axisFormat  %H:%M
    section Setup
    Scaffold from template + research      :a1, 2026-10-11 09:00, 2h
    99 products created, Max Players 5     :a2, 2026-10-11 11:00, 1h
    section Build
    LOOP / BASE / MONEY / HUD / WORLD      :b1, 2026-10-11 11:00, 4h
    MODELS + CREATURES pack                :b2, 2026-10-11 12:00, 4h
    section Copy fixes
    Copy audits (HUD, Loop/Econ, Footage)  :c1, 2026-10-11 14:00, 2h
    Map 1:1, economy fix, UI copy fix      :c2, 2026-10-11 15:00, 2h
    250 m zones, new footage numbers       :c3, 2026-10-11 16:00, 1h
    Models polish, UI final (last edit)    :c4, 2026-10-11 20:00, 1h
```
<small>All work is dated 2026-10-11 in Stack For Eggs. The hours are **UNVERIFIED** approximations from file LastWriteTimes (`.stylua.toml` 11:37 → `assets.json` 20:43).</small>

## 🖼️ Screenshots

> [!note] Game captures live outside the indexed vault
> Studio shots are in `.tools/StackForEggs/shots/` (`01_stackzone.jpg`, `02_meter.jpg`, `03_pile.jpg`, `04_fall_newbest.jpg`, `05_wolves_wake.jpg`, `06_egg_phase.jpg`, `07_home_lobby.jpg`, `world_250m_beach.jpg`, `world_250m_volcano.jpg`). Obsidian hides the `.tools` folder, so they can't be embedded. Below are the **reference** pictures the game copies.

**Owner references (the target look):**
![[Reference Images/Throw an Egg/owner/pet_tiger_front.png|220]] ![[Reference Images/Throw an Egg/owner/pet_tiger_back_weight_gender.png|220]] ![[Reference Images/Throw an Egg/owner/ground_checker_texture.png|160]] ![[Reference Images/Throw an Egg/owner/shop_window.webp|260]]

**Throw An Egg loop (what STACK replaces):**
| Throw zone | Meter | Landing | Plot |
|---|---|---|---|
| ![[Reference Images/Throw an Egg/hd/6BC_0019_throw_zone_throw_button.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_0020_throw_meter_tap_to_throw.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_0032_landed_egg_24x_plains_lane.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_0044_plot_pen_fence_sign_equip_pad.jpg\|200]] |
| ![[Reference Images/Throw an Egg/hd/2J_0000_spawn_speed_stall_qilin_safezone_lane.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_0086_hud_full_egg_odds_popup.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_0690_landing_ocean_egg_candyland_ahead.jpg\|200]] | ![[Reference Images/Throw an Egg/hd/6BC_1180_plot_eggs_growing_timers.jpg\|200]] |

More frames: `Reference Images/Throw an Egg/hd/` (60+ named frames) and `.tools/StackForEggs/ref_video/`.

## 🔗 Key notes

> [!abstract] Core
> Stack For Eggs · Stack For Eggs Creator Hub · Design Rules ("Stack For Eggs") · Lessons Learned · Asset IDs

**Reference research:** Throw an Egg Research · Throw an Egg References · Throw an Egg 1to1 Reference

**Copy audits** (skill `reference-game-copy`)
- Stack For Eggs Copy Audit 2026-10-11 - HUD and Windows (43 rows)
- Stack For Eggs Copy Audit 2026-10-11 - Loop Economy Systems
- Stack For Eggs Copy Audit 2026-10-11 - New Footage

**Tests and checks:** Stack For Eggs Test 2026-10-11 · Stack For Eggs UI Check 2026-10-11

**History:** 2026-10-11 · Changelog

**Studio-wide:** [[Swoozy HQ]] · [[Swoozy Template Architecture]] (this game was the first one spun up from the template) · [[Receipts and Security Model]] · [[Agent Team and Loop Workflow]] · [[Tools and Scripts]] · [[Bug and Fix Encyclopedia]] · [[Owner Rulings Index]] · [[Swoozy Glossary]] · sister games [[Egg VS Egg Hub]], [[UFO for Eggs Hub]], [[Touchdown Valley Hub]]

> [!tip] Working on this game
> Read `.tools/StackForEggs/AGENT_BRIEF.md`, `CONTRACT.md` and `LESSONS_DIGEST.md` first. Run `local\check.ps1` and expect CHECK PASS. Take `studio.lock`, install in EDIT mode, run `ServerStorage.StackTest:Invoke("selftest")`, then save with `SaveStudio.ps1 "Stack For Eggs"`. Never touch Lighting or Sky. Never publish.
