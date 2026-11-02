> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: build-a-nest
tags: [game/build-a-nest, reference]
updated: 2026-10-21
status: live
sources:
  - Build a Nest.md / Build a Nest - Claude Playbook.md
  - Robux Prices.md / Asset IDs.md
  - .tools/BuildANest (NestConfig, NestServer, NestClient; files dated 2026-10-05)
  - Changelog.md (2026-10-02 .. 2026-10-05)
  - Analytics Log.md (2026-10-04 .. 2026-10-06)
---

# Build a Nest 🐦 - Game Hub

> [!success] Status: LIVE (public, ad-driven)
> Last published **v174** (2026-10-05 ~5:20 PM PT, "get every new player to 3 rings" - Changelog). A Roblox ad campaign ran Oct 4 - Oct 13 (Open Items). Code files were last touched 2026-10-05 17:18 and no Build a Nest work is logged after the 2026-10-06 analytics check, so development looks **idle since ~2026-10-06 - UNVERIFIED**.

> [!warning] Big owner ruling
> **Mega Nest is cut** (2026-10-02 night / 2026-10-03). Personal nest only - never rebuild it (Build a Nest, Build a Nest no Mega Nest). #decision

## IDs

| What | Value | Source |
|---|---|---|
| Place | `119938059621807` ("Build A Nest [🐦]") | Build a Nest |
| Universe | `10768992924` | Build a Nest |
| Owner / group | user `3744109040` / Swoozy Games `33045014` | Asset IDs |
| Admins | owner + B13 (second admin, v133) | Changelog 2026-10-04 |
| Badge (only one) | Welcome to Build a Nest! `2528429728581800` | `NestConfig.C.WelcomeBadge` |
| Game icon (image) | `130323641453941` | Asset IDs |
| Max players | 6 (6 plots) | Build a Nest |
| DataStores | `BuildANest_Profiles_v2`, `BuildANest_Gifts_v1` (Studio: `BuildANest_Studio_v2`, `BuildANest_Gifts_Studio_v1`) | `NestServer.luau` |

### Passes and products (`NestConfig.C.Robux`, file 2026-10-05)
| Item | Kind | R$ | ID |
|---|---|---|---|
| Faster Roll | Pass | 99 | 2008328551 |
| Auto Collect | Pass | 99 | 2005256851 |
| 2x Luck | Pass | 149 | 2005460632 |
| 2x Cash | Pass | 149 | 2004530686 |
| 4x Luck | Pass | 199 | 2005892597 |
| VIP | Pass | 249 | 2005892859 |
| 2x Cash (15 min) | Product | 6 | 3716139648 |
| Daily Deal | Product | 15 | 3716301383 |
| Get the Rest | Product | 19 | 3716269628 |
| Claim x3 (offline) | Product | 25 | 3716134359 |
| Starter Pack | Product | 36 | 3716122550 |
| 2x Server Luck | Product | 36 | 3716146224 |
| Royal Nest Pack (limited, ended 2026-10-17) | Product | 249 | 3716146269 |
| Weather Rain / Snow / Thunderstorm / Rainbow | Product | 19 / 29 / 49 / 99 | 3716348143 / 3716348310 / 3716348366 / 3716348434 |

Cash packs (Tiny 23 ... MEGA 1,620) and the 6 gift products: Robux Prices, Asset IDs. Whale ceiling (all passes + Royal + MEGA) = **2,813 R$** (Robux Prices).

> [!info] Price-table drift
> Asset IDs still lists the 2026-10-02 prices (2x Luck 135, 4x Luck 207...); the code and Robux Prices use the owner-approved charm prices (99/149/199/249). Managed pricing: Robux Prices says OFF (v131), but the Changelog 2026-10-05 entry turned **Managed Pricing ON for all 29 items** (owner request).

## Pitch

*Build your nest, hatch birds, cash every second.* A personal-nest roll-and-build tycoon in the style of **Build a Racetrack** (layout, tutorial) and **Build and Kill Zombies** (look, lever roll) (Reference Images). Store line: build nest, hatch birds, collect cash, make plot bigger, rebirth and grow taller, earn cash offline (Build a Nest).

## Core loop

```mermaid
flowchart LR
    A["Collect cash<br/>at the Collect pad"] --> B["Pull a lever<br/>RINGS or BIRDS podium"]
    B --> C["Random ring / bird<br/>'1 in N', rarity, price"]
    C --> D["Buy with cash<br/>(auto-placed since v168)"]
    D --> E["Ring stacks on the nest<br/>+$/s; bird boosts all cash"]
    E --> A
    E --> F{"Rebirth goal reached?"}
    F -- "yes" --> G["Rebirth<br/>bigger plot, tokens, Rebirth Shop"]
    G --> A
    W["Weather + mutations<br/>Wet x1.5 ... Rainbow x5"] --> E
    O["Offline cash (8 h cap)<br/>CLAIM / CLAIM x3"] --> A
```

## Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        Cfg["NestConfig<br/>every number, C.Robux, C.Pieces,<br/>C.Birds, RingParts / BirdParts"]
        Net["NestNet folder"]
    end
    subgraph SSS["ServerScriptService"]
        Srv["NestServer<br/>saves + session lock, plots, rolls,<br/>income, rebirth, receipts, gifts,<br/>funnels, admin, auto-ban, leaderboards"]
    end
    subgraph Client["StarterPlayerScripts / ReplicatedFirst"]
        Cli["NestClient<br/>HUD, podium roll animation,<br/>tutorial, build mode, shop"]
        Load["NestLoading<br/>loading screen + diagonal wipe"]
    end
    Test["ServerStorage.NestTest<br/>(Studio test hook, selftest)"]
    WB[".tools/NestWorldBuilder.luau<br/>rebuilds Workspace.World"]
    Cli -- "Action (Collect, Roll, RollBird,<br/>BuyOffer, Place, Bridge...)" --> Net
    Net --> Srv
    Srv -- "Fx (effects, TutorialDone, Short)" --> Cli
    Srv --> Cfg
    Cli --> Cfg
    Test --> Srv
```

Remote names from `NestServer.luau` (`remote("Action")`, `remote("Fx")`) and Build a Nest - Claude Playbook section 7. NestClient sits at the **200-register limit** - new features go in `;(function() ... end)()` (Build a Nest - Claude Playbook). Pace tuning: `.tools/BuildANest/PaceBot.luau`. Selftest grew 26 -> 143 checks (v2 -> v174).

## Features

| Feature | Status | Since |
|---|---|---|
| v1 climb loop (tree nests, eggs, climbing) | Replaced | 2026-10-02 |
| Mega Nest (server donations, egg rain) | **Cut** | removed 2026-10-03 |
| Racetrack-style plots + build mode | Live | v2, 2026-10-02 |
| Lever roll + two podiums (RINGS + BIRDS) | Live | v53, 2026-10-03 |
| Galactic 1-in-a-million items | Live | v73 |
| Weather + mutations, paid weather | Live | v123 / v132 |
| Endless rebirths, Rebirth Shop, Index milestones | Live | v127 |
| Daily streak, playtime gifts, Daily Quests | Live | v64 / v134 |
| Admin panel, Admin Abuse Saturday, global messages | Live | v102-v105 |
| Community Chest (group reward) + join pop-up | Live | v35 / v171 |
| Auto-ban | Live | v163-v164 |
| Auto-place every purchase | Live | v168 |
| Guide to 3 rings, $500 start | Live | v174 |
| Rewarded video ad button | Not showing | Open Items 2026-10-04 |
| AnimationTrack leak (64-track warning) | **Open bug** | seen on V174, Analytics Log 2026-10-06 |

## Timeline

```mermaid
timeline
    title Build a Nest milestones
    2026-10-02 : v1 climb loop built and play-tested
               : v2 Racetrack-style rebuild, Update 1 rolling look
    2026-10-03 : Mega Nest cut, v53 two podiums
               : v73 Galactic items, v102 admin panel
    2026-10-04 : v123 weather, v127 endless rebirths
               : Ad campaign starts, CTR 4.5 percent day one
               : v167 and v168 funnel leak fixes
    2026-10-05 : v173 starter bird on first ring
               : v174 guide to 3 rings
    2026-10-06 : Daily check finds animation leak
```

Sources: Changelog, 2026-10-02-build-a-nest-v2 - progress, Analytics Log. Exact public-launch moment is **UNVERIFIED** (Changelog says "still Private" up to v141 at 02:28 UTC 2026-10-04; ad players arrive the same afternoon).

## Analytics and money

| Check | Key numbers | Source |
|---|---|---|
| Pace bot (perfect free player) | $1K/s at 5.7 min, Rebirth 1 at 8.4 min, nearly all content in ~20 min | Playtest Report 2026-10-04 |
| Ads day 1 (2026-10-04) | 11,305 impressions, **CTR 4.5%**, 510 clicks | Analytics Log |
| Ads 2026-10-05 | 26,345 impressions, CTR 3.9%, 1,032 clicks, $6.95 | Analytics Log |
| Onboarding 2026-10-06 (V174) | 1,016 joined > 571 bird on ring > 404 three rings > 229 bought bird > **14 first rebirth (1.38%)** | Analytics Log |
| Engagement 2026-10-06 | 1,075 visits, 15 favourites, 3 up / 1 down, DAU 22, returning ~0 | Analytics Log |
| Money (28 d to 2026-10-06) | **0 Robux** shown | Analytics Log |

> [!tip] Lesson #lesson
> Funnel fixes worked when each one targeted the single biggest step: auto-place took "placed ring" to 100% (v168), the starter bird took "bird on ring" from 60% to 98% (v173). The remaining walls are 3 rings (65.5%) and first rebirth (4%).

## Gallery

![[Marketing/BuildANest/thumb0_before_after.jpg]]
*Before/after thumbnail (Marketing/BuildANest).*

| | |
|---|---|
| ![[Reference Images/BN thumbnail 1 in 2 vs 1 in 999999.png\|300]] | ![[Reference Images/BN - official game icon.png\|300]] |
| Owner's split thumbnail (pigeon vs cardinal) | Official game icon |
| ![[Reference Images/BN - HUD 2026-10-03 next goal small.webp\|300]] | ![[Reference Images/BN - blocky bird.webp\|300]] |
| HUD at 1080p (2026-10-03) | Blocky studded bird style |
| ![[Reference Images/Racetrack - plot layout.webp\|300]] | ![[Reference Images/BAKZ - HUD layout.webp\|300]] |
| Build a Racetrack plot layout ref | Build and Kill Zombies HUD ref |
| ![[Reference Images/BN ads 2026-10-04 CTR 4.5.png\|300]] | ![[Marketing/BuildANest/thumb3_plot.jpg\|300]] |
| Ads Manager day 1 | Plot thumbnail |

More thumbnails in `Marketing/BuildANest/`; every owner play-test picture is in Reference Images (Build a Nest sections).

## Key notes

- Game: Build a Nest · Build a Nest - Claude Playbook · Build a Nest · Mega Nest · Bird Nest Tycoon · Seats
- Ideas and plans: Build a Nest · Build a Nest - Claude Prototype Brief · Build a Nest - Racetrack-Style Spec · Build a Nest no Mega Nest · 2026-10-02-build-a-nest-v2 · 2026-10-02-build-a-nest-v2 - progress
- Money: Robux Prices · Asset IDs · Monetization Systems
- Marketing: Build a Nest Home thumb · Build a Nest icon call · Ads Manager · Thumbnails and Icons
- Tracking: Analytics Log · Playtest Report 2026-10-04 · Changelog · Open Items · 2026-10-03 · 2026-10-04 · Reference Images
- Studio: [[Swoozy HQ]] · [[Swoozy Glossary]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · [[Agent Team and Loop Workflow]] · [[Owner Rulings Index]] · [[Swoozy Template Architecture]]
- Sibling hubs: [[+1 Anime Awakening Hub]] · [[Catch a Crab Hub]] · [[Roll a Lumberjack Hub]] · [[Egg VS Egg Hub]] · [[UFO for Eggs Hub]]

#game/build-a-nest #reference #system
