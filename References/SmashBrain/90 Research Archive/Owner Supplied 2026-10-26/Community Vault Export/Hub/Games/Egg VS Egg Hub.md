> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: egg-vs-egg
tags: [game/egg-vs-egg, reference]
updated: 2026-10-21
status: built, saved in Studio, NOT published (last logged work 2026-10-12)
sources:
  - .tools/EggVsEgg/AGENT_BRIEF.md, CONTRACT.md, Install.luau, product_ids.json, EggConfig.luau, EggServer.luau
  - Egg VS Egg.md, Egg VS Egg Robux.md, Plans/2026-10-06-egg-vs-egg-design.md
  - Design Rules.md "Egg VS Egg", Changelog.md, Request History 2026-10-06..2026-10-12
---

# 🥚 Egg VS Egg - Hub

> [!info] One line
> **"Pick an egg. Launch it. Crack theirs. Steal one!"** - Swoozy Games' egg battler: **Ball VS Ball**'s board fights + **Steal an Egg**'s egg fantasy, for a young audience. Owner's later ruling (2026-10-10): *"literally bvb but with eggs, just copy"*.
> Main note: Egg VS Egg · Design: 2026-10-06-egg-vs-egg-design · Robux: Egg VS Egg Robux · Index: [[Swoozy HQ]]

> [!warning] Status (as of the last logs)
> Built and **saved in Studio, not published**. Every Changelog entry ends "SAVED (not published)". The last logged work is 2026-10-12 (round 13 plus the full UI sweep). Before launch, see the checklist in Egg VS Egg, "Before launch". The first limited drop is planned for **Oct 23** (source: Egg VS Egg). Whether it went live is **UNVERIFIED**.

## 🆔 IDs

| What | Value | Source |
|---|---|---|
| Place id | `97016256678872` | AGENT_BRIEF.md, CONTRACT.md |
| Universe id | `10769687650` | AGENT_BRIEF.md, Egg VS Egg Robux |
| Owner | user `3744109040` per CONTRACT.md ("NOT the Swoozy group"). Asset IDs says group `33045014` "owns Egg VS Egg". These conflict, so this is **UNVERIFIED** | CONTRACT.md / Asset IDs.md |
| Group (join reward) | `C.GroupId = 33045014` (Swoozy Games) | EggConfig.luau |
| Admins | `3744109040` + `352164159` | CONTRACT.md |
| DataStores | `EggVsEgg_v1`, `EggVsEgg_Bans_v1`, `EggVsEgg_Gifts_v1`, ordered `EggVsEgg_LB_Wins` / `_BestStreak`, each with a `_Studio` twin | EggServer.luau |
| Music | `1840684529` "Cool Vibes" (no music in matches) | Design Rules |
| Badges | none found in code or notes (**UNVERIFIED**) | - |

### Game passes (ids in `product_ids.json` / `C.Passes`)
| Key | Name | R$ | Id | Note |
|---|---|---|---|---|
| VIP | VIP | 249 | 2013146285 | `Retired = true` (owners keep it) |
| Coins2x | 2x Coins | 149 | 2014892274 | |
| LuckyHatch | Lucky Hatch | 199 | 2021714319 | |
| FourPicks | Free Reroll | 149 | 2023550296 | was "4 Egg Picks" until 2026-10-09 |
| PickAny | +1 Pick Any | 99 | 2021936317 | |
| FastHatch | Fast Hatch | 99 | 2022758305 | |
| TradeSign | Trading Sign | 99 | 2026472380 | gift product `GiftTradeSign` 3717598621 |

> [!note] Monetization ruling
> On 2026-10-10 the owner said: *"no game passes, no luck items, no Reroll / Pick Any / Extra Heart / win effects. Keep only what BvB sells"* (Design Rules, "Owner decisions 2026-10-10"). Buyers keep what they paid for. Which passes are actually off-sale on Creator Hub is **UNVERIFIED**, because the "Before launch" checklist still lists "off-sale the retired passes/products".

### Developer products (42 ids in `product_ids.json`)
Starter Pack 49 · Daily Deal 15 · gem packs Gems2-Gems8 (99 to 9,999) · GemDeal1/2 (49, daily) · Bundle 449 · daily store eggs Store1-4 (99/149/249/599) · daily Cracks and Flyers (69-799) · Limited Nova Seraph 799 / bundle 1,599 · KeepStreak 19 · RandomEpic 9 · EggOffer 49 · Gift* for every pass. Retired: Reroll, PickAnyToken, ExtraHeart, Gems1, ServerLuck, Win effects, Gems7. Full table: Egg VS Egg Robux.

## 🎯 Pitch and reference game

| | |
|---|---|
| **Copies** | **Ball VS Ball** (BvB): board fights, lobby, gacha machines, monetization. See Ball VS Ball Research |
| **Plus** | **Steal an Egg**: eggs as the collectible, STEAL a copy after a win |
| **Audience** | young kids: kid words, honest odds, phones first |
| **Look** | lobby floating above water, glass walkway, blue neon rims. Eggs went from voxel to Blender toon meshes (approved 2026-10-11) |
| **Fonts** | BvB fonts everywhere, **not** FredokaOne (owner, 2026-10-09) |

> [!tip] How the design moved toward BvB (owner rulings)
> - 2026-10-06 v1: Crack -> Hatch (two lives), STEAL, CHEER, Golden Yolk.
> - 2026-10-08: no CHEER, cursor aim instead of a swinging arrow, "copy Ball VS Ball straight up".
> - 2026-10-09: **no egg levels** (every copy has the same stats), exactly 3 picks.
> - 2026-10-10: Golden Yolk, sudden-death walls and cheer removed, then the **hatch was removed** (single-life eggs like BvB balls), boards straight up.
> - 2026-10-11: clean **toon egg** style approved for all eggs.
> Details: Design Rules "Egg VS Egg" and [[Owner Rulings Index]].

## 🔁 Core loop

```mermaid
flowchart LR
    L["Lobby (floating island)"] -->|"walk on pad or PLAY"| Q["Board fills: 1v1 / 2v2<br/>(practice bot after 12 s)"]
    Q --> P["PICK: 3 egg cards<br/>(All Eggs / Reroll)"]
    P --> A["AIM: point with cursor / finger"]
    A --> F["FIGHT: server sim 30 Hz<br/>eggs bounce + use powers"]
    F --> R{"Round lost?"}
    R -->|"heart pops"| P
    R -->|"side at 0 hearts"| S["STEAL: winner picks 1 of 3<br/>hidden eggs (real players only)"]
    S --> E["End: coins + XP + streak"]
    E --> G["Gacha machines: Coins / Gems<br/>Open 1 / Open 10"]
    G --> L
    E --> L
```
<small>Source: CONTRACT.md "Remotes" Match phases and CHANGES 2026-10-09 (bot matches skip the steal), Egg VS Egg "How it works". After the BvB copy rounds, whether the STEAL phase still runs is **UNVERIFIED**.</small>

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        CFG["EggConfig<br/>(eggs, powers, odds, prices)"]
        SIM["EggSim<br/>(pure board physics)"]
        REM["EggRemotes: Act / State / Match / Snap / Fx"]
    end
    subgraph SSS["ServerScriptService"]
        SRV["EggServer (Script)<br/>saves, receipts, match runner, test hook"]
        SRV --> P1["Cosmetics"] & P2["Social"] & P3["Trade"] & P4["Profile"] & P5["Money"]
    end
    subgraph SPS["StarterPlayerScripts"]
        CL["EggClient (LocalScript)"]
        CL --> C1["UI (kit)"] & C2["Hud"] & C3["Match"] & C4["Board"] & C5["Shop"] & C6["Eggs (Inventory)"]
        CL --> C7["Cosmetics"] & C8["Social"] & C9["Trade"] & C10["World"] & C11["Profile"] & C12["Money"]
    end
    RF["ReplicatedFirst.EggLoading"]
    WB["EggWorldBuilder (Edit only)<br/>builds Workspace.World"]
    SRV <-->|"Act (client to server)<br/>State / Match / Fx (server to client)"| CL
    SRV -.->|"Snap (unreliable, ~20 Hz)"| CL
    SRV --> CFG & SIM
    CL --> CFG
    SS["ServerStorage.EggTest<br/>(BindableFunction, Studio)"] --> SRV
```
<small>Source: Install.luau (instance names), CONTRACT.md "Files" and "Remotes". This is the same plug-in pattern as [[Swoozy Template Architecture]], which was extracted from this game.</small>

**Remotes** (folder `ReplicatedStorage.EggRemotes`):
| Remote | Dir | Purpose |
|---|---|---|
| `Act` RemoteEvent | C→S | every player action, as `(kind, ...)`. Unknown kinds are banned |
| `State` RemoteEvent | S→C | the full profile view after each change |
| `Match` RemoteEvent | S→C | match phases: Join/Wait/Pick/Aim/Fight/Round/Steal/End/Left |
| `Snap` UnreliableRemoteEvent | S→C | board snapshots at ~20 Hz to players within 120 studs |
| `Fx` RemoteEvent | S→C | Events/Toast/Thanks/Hatched/Shout |

## ✅ Features

| Area | Feature | Status | Source |
|---|---|---|---|
| Match | 1v1 / 2v2 boards, 3 hearts, pick → aim → fight | ✅ built | CONTRACT |
| Match | Practice bot (12 s alone; instant in tutorial) | ✅ built | Egg VS Egg |
| Match | Steal after a win (real players only) | ✅ built (2026-10-09). Current state **UNVERIFIED** | CONTRACT |
| Match | Hatch / two lives | ❌ removed 2026-10-10 | Design Rules |
| Match | Golden Yolk, sudden spikes, cheer | ❌ removed 2026-10-10 | Design Rules |
| Fight | 30+ BvB-copy powers with sounds | ✅ 2026-10-10/11 | Changelog |
| Eggs | 61 toon-mesh eggs live (mythical + extinct) | ✅ 2026-10-11 | Changelog |
| Eggs | No egg levels; Fusion = Golden / Rainbow skins | ✅ 2026-10-09 | Design Rules |
| Economy | Coins + Gems gacha machines, slot-reel draws, Open 1/10 | ✅ | BvB Copy Audit 2026-10-10 - Rolling |
| Economy | Daily store, Cracks + Flyers cosmetics, crates | ✅ | Changelog |
| Money | Gem packs, Starter, Daily deals, Limited drops (Nova Seraph first, Oct 23) | ✅ code. Product creation for later drops **UNVERIFIED** | Egg VS Egg Robux |
| Money | Regional-pricing checks on gifts and trades | ✅ 2026-10-10 | Changelog |
| Retention | Tutorial (8 steps), daily, online rewards, quests, level track, codes, mails | ✅ | CONTRACT |
| Social | Trading (Lv 10, Gems eggs), RAP / price history, party, invite, group roll | ✅ | Changelog |
| Social | Leaderboards: Wins, Streak, all-time + weekly spenders | ✅ | CONTRACT |
| Security | Session-locked saves, receipts, auto-ban unknown acts, security fixes 1-12 | ✅ 2026-10-10 | Security Review 2026-10-10 |
| Perf | Phones pass (draw calls 570 → 294) | ✅ 2026-10-11 | Performance Check 2026-10-10 (v2) |
| Tests | Studio selftest **PASS 255**; EggSimTest | ✅ | Changelog 2026-10-11 |
| Launch | Game page, icons, thumbnails | 📝 drafts | Egg VS Egg Game Page Draft |
| Launch | Real 2-player test (party, trade, gift) | ⏳ open | Egg VS Egg |

## 🗓️ Timeline

```mermaid
timeline
    title Egg VS Egg milestones (Changelog / Request History dates)
    2026-10-06 : Design approved ("yes go") : v1 built by subagents, saved
    2026-10-08 : Owner fix lists 1+2 : "Copy Ball VS Ball straight up" round (7 subagents) : passes + products created
    2026-10-09 : Playtests (systems, match feel, night) : Map rounds 3-4, BvB box size : Money + progression rounds : No egg levels
    2026-10-10 : BvB copy audits (8 areas, rounds 6-9) : Hatch removed, BvB monetization : Security fixes, limited drops : Blender meshes, sound kit
    2026-10-11 : Toon eggs live (61) : BvB video copy (fight, economy, trade) : Round 11-12 playtests
    2026-10-12 : Round 13 audit : Full UI sweep, 2 HIGH + 9 MED fixed
    2026-10-23 : First limited drop planned (UNVERIFIED if launched)
```

## 🖼️ Screenshots

> [!example] Hero shots
> ![[Reference Images/EVE - Round 11 lobby 1 front of spawn.jpg|420]] ![[Reference Images/EVE - Toon eggs live fight.jpg|420]]

| Lobby | Pick | Fight | Shop / store |
|---|---|---|---|
| ![[Reference Images/EVE - Round 11 lobby HUD.jpg\|220]] | ![[Reference Images/EVE - Round 11 pick screen (Golden cards).jpg\|220]] | ![[Reference Images/EVE - Round 11 fight 2 Golden Chick vs Alien.jpg\|220]] | ![[Reference Images/EVE - Round 12 33 open 10 reel grid.jpg\|220]] |
| ![[Reference Images/EVE - Toon eggs live lobby piles.jpg\|220]] | ![[Reference Images/EVE - Toon eggs live pick cards.jpg\|220]] | ![[Reference Images/EVE - Toon eggs live board.jpg\|220]] | ![[Reference Images/EVE - Toon eggs live shop gacha.jpg\|220]] |

**Playtest 2026-10-09 (older build, before the BvB copy rounds):**
![[Playtest Screens/EVE 2026-10-09 night/L01_lobby_3d.jpg|200]] ![[Playtest Screens/EVE 2026-10-09 night/M04_fight_box.jpg|200]] ![[Playtest Screens/EVE 2026-10-09 night/F03_rewards_card.jpg|200]] ![[Playtest Screens/EVE 2026-10-09/MF_09 steal.jpg|200]]

**Reference (BvB):** ![[Reference Images/EVE - BvB front of spawn.webp|200]] ![[Reference Images/EVE - BvB pick screen (3 cards, dark).webp|200]] ![[Reference Images/EVE - BvB arena simple box.png|200]]

**Launch art drafts:** ![[Launch/thumbs/v2_thumb1_arena_logo.png|200]] ![[Launch/icons/v2_icon1_clash_logo.png|120]]

More: `Reference Images/EVE - *` (Round 9-12, Models rounds 6-8, Single-life QA, Map build r10) and the folders `Playtest Screens/EVE 2026-10-09` and `Playtest Screens/EVE 2026-10-09 night`.

## 🔗 Key notes

> [!abstract] Core
> Egg VS Egg · 2026-10-06-egg-vs-egg-design · Egg VS Egg Robux · Egg VS Egg Game Page Draft · Asset IDs · Sound Kit · Design Rules · Lessons Learned · Open Items

**Ball VS Ball research and gap lists**
- Ball VS Ball Research · Ball VS Ball Map References · Ball VS Ball Damage Reference
- Ball VS Ball Gap List 2026-10-09 → Ball VS Ball Gap List 2026-10-10 → Ball VS Ball Gap List 2026-10-10 (round 4)
- BvB Transcript Findings 2026-10-10 · BvB Video Analysis 2026-10-11

**BvB copy audits** (skill: `reference-game-copy`)
| Round | Notes |
|---|---|
| 2026-10-10 areas | BvB Copy Audit 2026-10-10 - Fight · BvB Copy Audit 2026-10-10 - Match Flow · BvB Copy Audit 2026-10-10 - Economy · BvB Copy Audit 2026-10-10 - Rolling · BvB Copy Audit 2026-10-10 - Progression · BvB Copy Audit 2026-10-10 - Lobby and HUD · BvB Copy Audit 2026-10-10 - Map · BvB Copy Audit 2026-10-10 - Systems |
| Round 6 | BvB Copy Audit 2026-10-10 round 6 - Fight and Rolling · BvB Copy Audit 2026-10-10 round 6 - Economy and Systems · BvB Copy Audit 2026-10-10 round 6 - Flow and Progression |
| Rounds 7-9 | BvB Copy Audit 2026-10-10 round 7 - Models · BvB Copy Audit 2026-10-10 round 8 - Models · BvB Copy Audit 2026-10-10 round 9 - Look |
| 2026-10-11/12 | BvB Copy Audit 2026-10-11 - Map Build · BvB Copy Audit 2026-10-11 round 11 - Visuals · BvB Copy Audit 2026-10-11 round 13 |

**Playtests**
- Egg VS Egg Playtest Report 2026-10-09 · Egg VS Egg Playtest - Systems 2026-10-09 · Egg VS Egg Playtest - Match Feel 2026-10-09 · Egg VS Egg Playtest - Full 2026-10-09 (night)
- Playtest 2026-10-10 (round 5) · Playtest 2026-10-10 (round 10) · Playtest 2026-10-11 (round 12)
- Egg VS Egg Fight Spectacle vs BvB 2026-10-09

**UI / map / perf / security checks**
- UI: Egg VS Egg UI Diff vs BvB 2026-10-09 · Egg VS Egg UI Check 2026-10-10 · Egg VS Egg UI Check 2026-10-10 (polish) · Egg VS Egg UI Check 2026-10-10 (titles) · Egg VS Egg UI Check 2026-10-10 round 9 · Egg VS Egg UI Check 2026-10-11 r11 shop-hud · UI Check 2026-10-12 (full)
- Map: Egg VS Egg Map Review 2026-10-09 · Egg VS Egg Map Check 2026-10-10
- Performance Check 2026-10-10 (v2) · Security Review 2026-10-10

**History:** 2026-10-06 · 2026-10-08 · 2026-10-09 · 2026-10-10 · 2026-10-12 · Changelog

**Studio-wide:** [[Swoozy HQ]] · [[Swoozy Template Architecture]] · [[Receipts and Security Model]] · [[Agent Team and Loop Workflow]] · [[Tools and Scripts]] · [[Bug and Fix Encyclopedia]] · [[Owner Rulings Index]] · [[Swoozy Glossary]] · sister games [[Stack For Eggs Hub]], [[UFO for Eggs Hub]], [[Touchdown Valley Hub]]

> [!tip] Working on this game
> Read `.tools/EggVsEgg/AGENT_BRIEF.md` and `CONTRACT.md` first. Take `studio.lock`, install in EDIT mode, run `ServerStorage.EggTest:Invoke("selftest")` and expect PASS, then save with `SaveStudio.ps1 "Egg VS Egg"`. **Never publish** without the owner's word. Studio stays off-screen.
