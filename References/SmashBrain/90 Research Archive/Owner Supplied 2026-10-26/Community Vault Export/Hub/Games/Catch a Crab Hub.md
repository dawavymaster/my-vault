> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: catch-a-crab
tags: [game/catch-a-crab, reference]
updated: 2026-10-21
status: live
sources:
  - Catch a Crab.md / Catch a Crab Robux.md / Catch a Crab - Claude Brief.md
  - Plans/2026-10-04-catch-a-crab-design + plan
  - .tools/CatchACrab (CrabConfig, CrabServer, client modules; files dated 2026-10-04..05)
  - Changelog.md (2026-10-04 .. 2026-10-06)
  - Analytics Log.md (2026-10-05 .. 2026-10-06)
---

# Catch a Crab 🦀 - Game Hub

> [!success] Status: LIVE (public)
> Started **2026-10-04**, first live data 2026-10-05. Last published **v77** (2026-10-06 ~00:25 UTC: 4 thumbnails, NEW line, favorite prompt - Changelog). The questionnaire is done and the game is public, but reach is **"Ages 16+ and trusted friends"** until ~250 highly engaged players (Open Items). No work logged after the 2026-10-06 analytics check - **idle since ~2026-10-06, UNVERIFIED**.

> [!warning] Chat scope rule
> Only this game in the Catch a Crab chat - never touch Build a Nest or +1 Anime Awakening from it (Catch a Crab).

## IDs

| What | Value | Source |
|---|---|---|
| Place | `130687795450001` | Catch a Crab |
| Universe | `10769369771` | Catch a Crab |
| Group | Swoozy Games `33045014` | Catch a Crab |
| Max players | 8 | Catch a Crab |
| Admins | owner `3744109040` + B13 `352164159` (`C.Admins` + `SERVER_ADMINS`) | Catch a Crab |
| Badge (only one) | Welcome `4194243100564144` | `CrabConfig.C.WelcomeBadge` |
| DataStores | `CatchACrab_v1`, `_Gifts_v1`, `_Flags_v1`, `_Bans_v1` (+ `_Studio_` twins) | `CrabServer.luau` |
| Codes | RELEASE = $250 | Catch a Crab Robux |
| Discord | social link "Join our Discord!" (link in Catch a Crab) | Catch a Crab |

### Game passes (Catch a Crab Robux)
| Pass | R$ | Pass ID | Gift product |
|---|---|---|---|
| Bigger Bucket | 99 | 2005977332 | 3716536334 |
| 2x Luck | 99 | 2004921289 | 3716536400 |
| Fast Customers | 99 | 2005329307 | 3716536479 |
| Auto Catch | 149 | 2006985316 | 3716536294 |
| 2x Cash | 149 | 2006973322 | 3716536425 |
| Golden Crab | 199 | 2006373262 | 3716536507 |
| VIP | 249 | 2006595325 | 3716536559 |

### Developer products
| Product | R$ | ID |
|---|---|---|
| Handful of Coins | 5 | 3716544597 |
| 2x Cash (15 min) | 6 | 3716535977 |
| Lucky Bait / Customer Rush | 9 / 9 | 3716536089 / 3716536159 |
| Super Bait | 19 | 3716536190 |
| Bag of Cash | 23 | 3716535833 |
| Chest of Cash / Server Luck / Starter Pack | 36 each | 3716544669 / 3716536224 / 3716536242 |

> [!info] Pricing mode
> Catch a Crab Robux (v11) says managed pricing OFF; Changelog v72 (2026-10-05) switched **managed pricing ON (25/25)**. Daily Deal = today's small buy counts double (no extra product).

## Pitch

*I grab crabs off the beach and the rarest one fills my bucket with cash* (2026-10-04-catch-a-crab-design). Wade out through 5 ocean zones, grab crabs, sell them at your own stall to walking customers (your friends' avatars), unlock deeper water, rebirth to new beaches.

## Core loop

```mermaid
flowchart LR
    A["Wade into your ocean zone"] --> B["E / tap GRAB a crab<br/>(rarity colour prompt)"]
    B --> C["Crab goes in your bucket<br/>(3 -> 20 slots)"]
    C --> D["Pour bucket into your stall"]
    D --> E["Customers walk up and buy<br/>(price = crab's cash)"]
    E --> F["Cash"]
    F --> G["Open next zone<br/>Rock Pools $150 ... King's Rock $150K"]
    F --> H["Bigger bucket / skill tree"]
    G --> A
    H --> A
    F --> I{"Rebirth goal 1M x 3^r?"}
    I -- "yes" --> J["Rebirth: new beach,<br/>x(1 + 0.5r) cash, Rebirth Shop"]
    J --> A
    K["Tide weather + mutations"] --> B
```

Zones, prices and the rebirth formula: Catch a Crab (Map v1, Systems v7, Rebirth v17).

## Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        Cfg["CrabConfig<br/>layout, zones, crabs, rarities,<br/>buckets, skills, passes, shapes"]
        Rem["CrabRemotes"]
    end
    subgraph SSS["ServerScriptService"]
        Srv["CrabServer<br/>saves, crabs, grab, stall + customers,<br/>receipts, gifts, skills, rebirth,<br/>funnels, auto-ban, admin"]
    end
    subgraph Cl["StarterPlayerScripts.CrabClient"]
        Main["CrabClient"]
        UI["UI (ClientUI) house-style kit"]
        Crabs["Crabs (ClientCrabs) drawing + walking"]
        Hud["Hud (ClientHud) tiles, NEXT GOAL, tutorial"]
        Shop["Shop (ClientShop)"]
        Skills["Skills (ClientSkills) hex tree"]
        Rew["Rewards / Events modules"]
    end
    Load["CrabLoading"]
    WB["CrabWorldBuilder + CrabWorldPolish<br/>+ CrabHubExtras (Edit mode)"]
    Test["ServerStorage.CrabTest (Studio)"]
    Main --> UI & Crabs & Hud & Shop & Skills & Rew
    Main -- "Act: Hold, Grab, BuyZone, BuyBucket,<br/>Tut, Home, Code, Robux, Gift, BuySkill, Rebirth" --> Rem
    Rem --> Srv
    Srv -- "Fx: Grab, Caught, Msg, Zone, Bucket,<br/>OpenHut, Stocked, Sold" --> Main
    Srv -- "Crabs: owner's crab list" --> Crabs
    Test --> Srv
```

Sources: Catch a Crab (Systems v7, HUD v9, Stall v10, Robux v11, Skills v12) and `CrabServer.luau` (`remote("Act")`, `remote("Fx")`, `remote("Crabs")`). Selftest 23 (v7) -> **97** checks (v77).

## Features

| Feature | Status | Version |
|---|---|---|
| Map: hub + 8 plots, 5 wading zones, King Crab | Live | v1-v7 |
| Grab + bucket + zones + save | Live | v7 |
| HUD, NEXT GOAL, Index, Codes, Settings, tutorial | Live | v9 |
| Crab stall + friend-avatar customers | Live | v10, walking v40 |
| Robux shop, gifts, thank-you card | Live | v11, polished v16 |
| Skill tree (20 hex skills, shiny crabs) | Live | v12-v14 |
| Rebirth, beaches, Index milestones | Live | v17 |
| Secret Giant King Crab + loading screen | Live | v20 |
| Daily, gifts, quests, offline | Live | v25 |
| Tide weather + mutations | Live | v27 |
| Admin Abuse Saturday | **Removed** ("no weekly Admin Abuse") | added v27, removed v42 |
| Analytics funnels for every system | Live | v28 |
| Catch minigame | **Removed** | added v19, removed v32 |
| Admin panel (Build a Nest copy) | Live | v42 |
| Auto-ban, Neon Crab, RTBF, daily reminders | Live | v56 |
| Crab traps, Rebirth Pack | Live | v59 |
| Rebirth Shop + rebirth crabs | Live | v66 |
| Early-game wall removed (Seaweed price cut) | Live | v70 |
| Favorite prompt after Shipwreck | Live | v77 |
| Analytics event flood ("too many events" x291) | **Open bug** | seen on V77, Analytics Log 2026-10-06 |

## Timeline

```mermaid
timeline
    title Catch a Crab milestones
    2026-10-04 : Kickoff, design spec, map v1
               : v7 core loop, v11 Robux shop, v12 skill tree
               : v17 rebirth, v20 Secret King Crab, v28 funnels
               : v42 admin panel, v49 security and leaderboards
    2026-10-05 : v56 auto-ban, v66 Rebirth Shop
               : First live data, v70 early wall removed
               : v72 managed pricing on, v75 join popup fix
    2026-10-06 : v77 thumbnails and favorite prompt
               : First sale 12 R$
```

All times from Changelog (UTC). Built and published privately in one day: kickoff -> v53 in ~8 h on 2026-10-04.

## Analytics and money

| Check | Key numbers | Source |
|---|---|---|
| 2026-10-05 ~14:00 UTC (first data) | 47 visits, 40% likes, 3.7 min playtime, D1 0%, tutorial done 59%; Seaweed wall 61% churn | Analytics Log |
| 2026-10-05 3 PM | 92 visits, Seaweed reached by 60% of new players after v70 (was 39%) | Analytics Log |
| 2026-10-06 | 168 visits, 5 up / 6 down, onboarding 151 > tutorial 84 > first rebirth 10 | Analytics Log |
| Ads 2026-10-06 | $8.36, 51,994 impressions, CTR 1.9%, 992 clicks vs 168 total visits | Analytics Log |
| Money | **first sale 12 R$** (developer product) | Analytics Log 2026-10-06 |

> [!tip] Lesson #lesson
> Ad clicks did not turn into plays because the game page is Ages 16+: most clickers are younger and cannot press Play. Options (owner's money, not done): an Engagement-goal campaign or the refundable publishing fee - **never** the 50,000 R$ expedited review (Analytics Log 2026-10-06, Ads Manager). #decision

## Gallery

![[Marketing/CatchACrab/ad_thumb1_common_vs_secret.webp]]
*Ad thumbnail - Common vs Secret.*

| | |
|---|---|
| ![[Reference Images/CAC - official game icon v2 no text (owner).webp\|300]] | ![[Reference Images/CAC - official game icon (owner).webp\|300]] |
| Official icon v2 (live, no text) | Official icon v1 ("1 in 9,342,584") |
| ![[Reference Images/CC 2026-10-04 phone HUD gift card.png\|300]] | ![[Reference Images/CC 2026-10-04 tutorial grab a crab.png\|300]] |
| Phone HUD + GIFT card | Tutorial "grab a crab" |
| ![[Reference Images/CC 2026-10-04 rock pools open.png\|300]] | ![[Reference Images/CAC - skill tree glow + size (ref).webp\|300]] |
| Rock Pools opened | Skill tree glow ref |
| ![[Reference Images/CAC - shop layout (exclusive shop cards).webp\|300]] | ![[Marketing/CatchACrab/rare_catch_glowing_king_crab.gif\|300]] |
| Shop layout ref | Rare-catch clip (Glowing King Crab) |

More: Reference Images (Catch a Crab sections), `Marketing/CatchACrab/`.

## Key notes

- Game: Catch a Crab · Catch a Crab - Claude Brief · 2026-10-04-catch-a-crab-design · 2026-10-04-catch-a-crab-plan · Catch a Crab Robux
- Prompts: Catch a Crab Admin Panel Prompt · Catch a Crab Daily Rewards Prompt · Catch a Crab Leaderboard Prompt · Catch a Crab Loading Screen Prompt · Catch a Crab Plot Icon Prompt · Catch a Crab Polish Prompt · Catch a Crab Screen Wipe Prompt · Catch a Crab Shop UI Prompt
- Tracking: Analytics Log · Changelog · Open Items · Asset IDs · 2026-10-04 · 2026-10-05 · Reference Images
- Template it copied: Build a Nest - Claude Playbook · [[Build a Nest Hub]]
- Studio: [[Swoozy HQ]] · [[Swoozy Glossary]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · [[Agent Team and Loop Workflow]] · [[Owner Rulings Index]] · [[Swoozy Template Architecture]]
- Sibling hubs: [[+1 Anime Awakening Hub]] · [[Roll a Lumberjack Hub]] · [[Egg VS Egg Hub]] · [[UFO for Eggs Hub]]

#game/catch-a-crab #reference #system
