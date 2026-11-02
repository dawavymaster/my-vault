> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: roll-a-lumberjack
tags: [game/roll-a-lumberjack, reference]
updated: 2026-10-21
status: paused
sources:
  - Roll a Lumberjack.md / Ideas/Roll a Lumberjack.md
  - Plans/2026-10-04-roll-a-lumberjack-plan.md
  - .tools/RollALumberjack (LumberConfig, LumberServer, client modules; files dated 2026-10-04..05)
  - Asset IDs.md (Roll a Lumberjack store)
  - Changelog.md (2026-10-05 .. 2026-10-06)
  - Analytics Log.md (2026-10-05, 2026-10-06)
---

# Roll a Lumberjack 🪓 - Game Hub

> [!warning] Status: PAUSED (in development, never launched)
> Place **v20** published 2026-10-06 and **still Private**, Max Players 6 (Changelog). Daily checks on 2026-10-05 and 2026-10-06 show **0 visits - not launched yet** (Analytics Log). Build plan steps 1-9 are done; step 10 (icon + thumbnails, game page, owner decides when to go public) is the open one (Roll a Lumberjack). No work is logged after 2026-10-06, so "paused" is this hub's reading - **UNVERIFIED** (no explicit owner ruling found).

## IDs

| What | Value | Source |
|---|---|---|
| Place | `116451001007692` (Studio window "Roll A Lumberjack[🪓]") | Roll a Lumberjack |
| Universe | `10769445920` | Roll a Lumberjack |
| Group | Swoozy Games `33045014` (shares Build a Nest's uploaded icons + sounds) | Roll a Lumberjack |
| Admins | owner `3744109040`, B13 `352164159` (`C.Admins` + `SERVER_ADMINS`) | Roll a Lumberjack |
| Badge | `C.WelcomeBadge = 0` in `LumberConfig.luau` ("set when the badge exists") - not created in the code copy; **UNVERIFIED** in the place | `.tools/RollALumberjack/LumberConfig.luau` |
| Game icon | `73553858285706` (owner art, owner account) | Asset IDs |
| DataStores | `RollALumberjack_v1`, `_Gifts_v1`, `_Bans_v1` (+ `_Studio_` twins); leaderboards `RollALumberjack_LB_*` | `LumberServer.luau`, Changelog v12 |
| Codes | RELEASE, TIMBER | Changelog v12 |

### Store (created 2026-10-05, Asset IDs)
| Pass | R$ | ID |
|---|---|---|
| x2 Cash (the hook) | 19 | 2005527488 |
| +2 Lumberjacks | 99 | 2006313372 |
| 2x Luck | 149 | 2005677454 |
| Auto Collect | 149 | 2005971413 |
| 2x Chop Speed | 199 | 2005341439 |
| Golden Axe | 199 | 2005791461 |
| VIP | 249 | 2006637413 |

| Product | R$ | ID |
|---|---|---|
| Handful of Cash | 5 | 3716628997 |
| 2x Cash | 6 | 3716628883 |
| Lucky Potion / Chop Rush | 9 / 9 | 3716628949 / 3716628971 |
| Get the Rest / Rebirth Pack | 15 / 15 | 3716629199 / 3716629211 |
| Super Luck / Rain | 19 / 19 | 3716628962 / 3716629120 |
| Bag of Cash | 23 | 3716629007 |
| Claim x3 | 25 | 3716629174 |
| Windy Day | 29 | 3716629129 |
| Chest of Cash / Server Luck / Starter Pack | 36 each | 3716629014 / 3716629099 / 3716629185 |
| Blizzard | 49 | 3716629140 |
| Thunderstorm | 99 | 3716629158 |
| Crate of Cash / Vault of Cash | 135 / 450 | 3716629083 / 3716629094 |

Gift versions of all 7 passes exist (Asset IDs). Managed pricing: owner agreed 2026-10-06, but Creator Hub's Save sent no request - **not on yet** (Changelog v20).

## Pitch

*I roll the rarest lumberjack in the server, up to Paul Bunyan himself, and his forest never stops falling* (Roll a Lumberjack). The **Roll a Fisherman** format plus three changes: collectible trees with weather mutations + set bonuses, a log cabin that grows, and Lumberjack Games (built, then switched off - see Features).

> [!info] Honest odds from the idea note
> Roll clones mostly die (Roll a Sorcerer 98 playing, Roll a Tank 0) and the closest wood + roll mixes flopped (My Timber Pets 160, Timber! 11). Roll a Fisherman (8.8K playing) may be an outlier riding the fishing audience (Roll a Lumberjack, 2026-10-04).

## Core loop

```mermaid
flowchart LR
    A["Press ROLL<br/>(3 podiums, pity board)"] --> B["Lumberjack on a podium<br/>tier, real 1 in N, price"]
    B --> C["Buy with cash<br/>(first one free)"]
    C --> D["He walks to a tree spot<br/>by himself"]
    D --> E["Chop chop... TIMBER!"]
    E --> F["Cash into the Log Pile<br/>(collect pad per tree)"]
    E --> G["Logs build the cabin<br/>Floor 1, Floor 2, Roof, Chimney, Porch"]
    F --> A
    E --> H["Sapling regrows<br/>(rolled tree type)"]
    W["Weather at +7:30<br/>Mossy x1.5 ... Golden x10"] --> H
    G --> I{"Cabin done + $50K x 4^r?"}
    I -- "yes" --> J["Rebirth: bigger cabin,<br/>tokens, Rebirth Shop"]
    J --> A
```

Tiers: Common 50% -> Secret Paul Bunyan 0.01%; Power 1/3/9/27/80/250/1000; trees Oak $10 per TIMBER up to Rainbow $1,800 (Roll a Lumberjack, 2026-10-04-roll-a-lumberjack-plan).

## Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        Cfg["LumberConfig<br/>all data, pure math,<br/>JackParts / TreeParts / BuildRig"]
        Rem["LumberRemotes"]
        Rigs["LumberRigs (outfit templates)"]
    end
    subgraph SSS["ServerScriptService"]
        Srv["LumberServer<br/>saves, roll + pity, chop loop 10 Hz,<br/>cabin specs, rebirth, weather + Games clock,<br/>receipts, gifts, auto-ban, admin"]
    end
    subgraph Cl["StarterPlayerScripts.LumberClient"]
        Main["LumberClient"]
        UI["UI (LumberUI kit + U.ICON)"]
        World["World (LumberWorld looks)"]
        Hud["Hud (LumberHud tiles, Rebirth)"]
        Mods["Weather / Index / Games<br/>Shop / Rewards / Admin"]
    end
    Load["LumberLoading (rebuilt like NestLoading)"]
    WB["LumberWorldBuilder (Edit)"]
    Inst["Install.luau (serve .tools on 8766)"]
    Test["ServerStorage.LumberTest<br/>selftest, pace, give, tree, offline..."]
    Main --> UI & World & Hud & Mods
    Main -- "Act (client to server)" --> Rem
    Rem --> Srv
    Srv -- "Fx (server to clients)" --> Main
    Srv --> Cfg
    Main --> Cfg
    Test --> Srv
    Inst --> Srv
```

Sources: Roll a Lumberjack (Files, How it works) and `LumberServer.luau` (`remote("Act")`, `remote("Fx")`, folder `LumberRemotes`). Selftest 33 (v1) -> **97** checks (2026-10-06).

## Features

| Feature | Status | Step / version |
|---|---|---|
| 6 plots, centre clearing, roll podium, core chop loop, offline | Built | step 1-2, v1 |
| Cabin + rebirth + Rebirth Shop | Built | step 3, v2 |
| Weather, mutations, Index (71 entries) | Built | step 4, v3 |
| Lumberjack Games (Giant Redwood, crosscut saw) | **Switched off** (`C.GamesEnabled = false`, code kept) | built v4, off place v12 |
| Roll a Fisher look rework (3 podiums + pity, catalog R6 lumberjacks) | Built | place v9 |
| Shop + gifts + side buys (Catch a Crab style) | Built | step 7, place v10-v11 |
| Daily, playtime, quests, leaderboards, What's New, codes | Built | step 8, place v12 |
| Owner fix list (silhouettes, stances, badges, sliders) | Built | place v13 |
| Admin panel + auto-ban + security audit | Built | step 9 |
| UI look + feel pass (skin B, carved-wood lettering) | Built | place v18 |
| Number badges, quieter Rebirth % | Built | place v19-v20 |
| Loading screen like Build a Nest's + owner icon | Built | 2026-10-06 |
| Icon + thumbnails + game page, go public | **Not done** | step 10 |
| Welcome badge | **Not wired** in code copy (id 0) | - |

## Timeline

```mermaid
timeline
    title Roll a Lumberjack milestones
    2026-10-04 : Owner picks the idea about 9.30 PM PT
               : Build plan drafted
    2026-10-05 : Plan approved, v1 to v4 core, rebirth, weather, Games
               : Place v9 Roll a Fisher look, v11 shop
               : Place v12 retention, Games switched off
               : Place v13 owner fix list, step 9 admin panel
    2026-10-06 : Place v18 UI pass, v19 badges, v20 Rebirth percent
               : Loading screen rebuilt like Build a Nest
```

> [!info] UNVERIFIED ordering
> The Changelog stamps v1-v4 at ~06:00-08:00 UTC 2026-10-05 but place v9 at ~05:48 UTC the same day, so the v1-v4 times are probably PT or step numbers rather than place versions. Order above follows the build-plan steps.

## Analytics and money

- **0 visits** on 2026-10-05 and 2026-10-06 (Analytics Log) - never public, no Robux yet.
- PaceBot (free player, v1): first TIMBER 0:10, 2nd lumberjack 0:50, cabin done 9:27, rebirth ready 10:00; v2 rebirth 1 at 9:41, rebirth 2 at 19:22 (Changelog).
- Funnels ready for launch: onboarding Joined > FirstRoll > FirstJack > FirstTimber > FirstCollect > SecondJack > TutorialDone > CabinFloor1 > FirstRebirth; recurring Roll, Rebirth, Games (Roll a Lumberjack).

## Gallery

![[Reference Images/RAL - roll station signs tilted down + button.png]]
*Our roll station (2026-10-05): Luck board, 3 podiums, red button, pity board.*

| | |
|---|---|
| ![[Reference Images/RAL - Roll a Fisher plot + HUD reference.webp\|300]] | ![[Reference Images/RAL - broken stances.webp\|300]] |
| Roll a Fisher plot + HUD reference | Our podium offers ("stances look broken", fixed v13) |
| ![[Reference Images/RAL - shuffle silhouettes not black.png\|300]] | ![[Reference Images/RAL - shop ref gamepasses grid.png\|300]] |
| Shuffle silhouettes (fixed to black) | Catch a Crab shop ref for our shop |

Many owner references were sent inline only (not on disk) - described in Reference Images (Roll a Lumberjack section).

## Key notes

- Game: Roll a Lumberjack · Roll a Lumberjack · 2026-10-04-roll-a-lumberjack-plan
- Prompts: Roll a Lumberjack Starter Prompt · Roll a Lumberjack UI Look Prompt · Roll a Lumberjack Shop Prompt · Roll a Lumberjack Loading Screen Prompt
- Tracking: Changelog · Analytics Log · Open Items · Asset IDs · 2026-10-05 · 2026-10-06 · Reference Images
- Rules and lessons: Design Rules · Lessons Learned · Robux Prices
- Template it copied: Build a Nest - Claude Playbook · [[Build a Nest Hub]] · [[Catch a Crab Hub]]
- Studio: [[Swoozy HQ]] · [[Swoozy Glossary]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · [[Agent Team and Loop Workflow]] · [[Owner Rulings Index]] · [[Swoozy Template Architecture]]
- Sibling hubs: [[+1 Anime Awakening Hub]] · [[Egg VS Egg Hub]] · [[UFO for Eggs Hub]]

#game/roll-a-lumberjack #reference #system
