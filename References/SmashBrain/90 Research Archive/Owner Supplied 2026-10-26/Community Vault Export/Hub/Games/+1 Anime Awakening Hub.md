> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: anime-awakening
tags: [game/anime-awakening, reference]
updated: 2026-10-21
status: live
sources:
  - "+1 Anime Awakening.md"
  - Systems.md / Monetization.md / Worlds and Stages.md / Progression and Balance.md / Pets.md
  - Changelog.md (2026-09-29 .. 2026-10-05)
  - Analytics Log.md (2026-09-30 .. 2026-10-06)
  - Growth/Awakening Hub 2026-10-02 + 2026-10-03
  - skill anime-awakening-dev/SKILL.md
---

# +1 Anime Awakening - Game Hub

> [!success] Status: LIVE (public)
> Last published version **v538** (2026-10-05 5:28 PM, one-tap rebirth for phones - Changelog). Reach is **Ages 16+** until 250 highly engaged players (+1 Anime Awakening). No work on this game is logged after the 2026-10-06 daily analytics check, so it looks **idle since ~2026-10-06** - **UNVERIFIED** (no explicit "paused" ruling found).

> [!warning] Owner rules for this game
> No World 3 yet, no new music, no extra badges, no Robux price changes (from Awakening Hub 2026-10-03, Claude Fix Awakening 2026-10-02, Design Rules). Claude owns the code; Claude saves, the owner republishes (skill `anime-awakening-dev`).

## IDs

| What | Value | Source |
|---|---|---|
| Experience (universe) | `10767673359` | +1 Anime Awakening |
| Start place | `70614926971178` | +1 Anime Awakening |
| Owner | ezeefu4 (group Swoozy Games `33045014`) | +1 Anime Awakening, Asset IDs |
| Badge (the only one) | ThanksForPlaying `4118609553275129` | Asset IDs |
| Community reward | join Swoozy Games -> 15K power | Asset IDs |
| Lucky Spin HUD icon | `17368197534` | Asset IDs |

### Game passes (Monetization)
| Pass | R$ | ID |
|---|---|---|
| Starter Pack | 19 (was 199) | 2003036339 |
| 2x Speed | 29 | 1998567698 |
| Ocean Training (bag x10) | 90 | 2002904345 |
| Auto Rebirth | 149 | 2006726285 |
| Royal Training (bag x50) | 180 | 2001338566 |
| VIP (+50% Power and Wins, chat tag) | 199 | 2005196300 |
| Gear 5 Luffee | 270 | 2002742488 |
| Ultra Instinct Gokuu | 270 | 1999287827 |
| Kurama Narutto | 540 | 1998585625 |
| Galaxy Training (bag x250) | 585 | 2003198307 |

### Main developer products (Monetization)
| Product | R$ | ID |
|---|---|---|
| Revive / Revenge | 9 / 18 | 3715733777 / 3715733719 |
| Skip Boss / Skip Rebirth | 29 / 45 | 3715569505 / 3715544401 |
| Power Boost 1x / 10x / 100x | 36 / 180 / 360 | 3715908655 / 3715908813 / 3715908862 |
| Golden Emperor (limited 100) | 149 | 3715544381 |
| Offline Double | 19 | 3715544419 |
| Boost Bundle | 135 | 3715542901 |
| Lucky Spins x1 / x5 / x15 | 19 / 79 / 199 | 3715925911 / 3715926001 / 3715926121 |

Full list (potions, Wins packs, 10x pads, Dominus/Neon eggs, crates): Monetization.

> [!info] Managed pricing
> Monetization says power boosts + Auto Rebirth have managed pricing **off**; the Changelog entry of 2026-10-05 says "managed pricing on every item (owner)". The later entry wins - treat as **on**, **UNVERIFIED** on Creator Hub.

## Pitch

A kid-friendly anime training simulator modelled on **+1 Super Hero Evolution** (Reference Game): *train power -> beat stages for Wins -> buy fighters and pets -> rebirth -> repeat* (+1 Anime Awakening). Fighter names are respelled (Luffee, Dekku, Gokuu...) so they sound right but are not trademark names (Changelog 2026-10-02).

## Core loop

```mermaid
flowchart LR
    A["Train on a bag<br/>(+Power per hit)"] --> B["Enter a stage<br/>normal / elite / boss"]
    B --> C["Clear stage, step on Win pad"]
    C --> D["Wins"]
    D --> E["Buy fighters + hatch eggs<br/>(pets multiply power)"]
    E --> A
    A --> F{"Level high enough?"}
    F -- "yes" --> G["Rebirth<br/>(2x, 3x ... Power)"]
    G --> A
    C --> H["World 1 Stage 15 cleared"]
    H --> I["Portal to World 2<br/>Frozen Peaks"]
    J["Server boss every 10 min<br/>Sukkuna / Muzann / Kaidou"] --> D
```

Numbers: power per hit = fighter x bag x pets x rebirth x potion x upgrade x friend boost; stage HP = recommended power x 1.6 x clear seconds; rebirth levels 10 / 20 / 32 then +3 (Progression and Balance).

## Architecture

```mermaid
flowchart TB
    subgraph Server["ServerScriptService.AnimeGame"]
        Core["Core<br/>data, power gain, actions, revive"]
        Stages["Stages<br/>runs, enemies, win pads"]
        Bosses["ServerBosses<br/>10-min boss cycle"]
        Purch["Purchases<br/>products, receipts, codes"]
        Passes["TrainingPasses<br/>bags, 2x Speed, Auto Rebirth, VIP"]
        Misc["Leaderboards / PetPopulation<br/>Funnels / Bootstrap"]
        Rep["MoveReplication<br/>CharacterPodiumEquip"]
    end
    subgraph Data["ReplicatedStorage"]
        GB["GameBalance (every number)"]
        Egg["EggConfig"]
        Fmt["AnimeGame.Format (only formatter)"]
    end
    subgraph Client["StarterPlayerScripts"]
        AGC["AnimeGameClient<br/>menus, HUD, popups, Lucky Spin"]
        HUD["LobbyHUD + UI.ReferenceHUD"]
        TCC["TrainingCombatClient"]
        Others["Boss / Revive / Worlds / Tutorial<br/>NextGoal / WinPad / PetFollow<br/>ButtonJuice / Music clients"]
    end
    Client <-- "remotes (names not in the vault - UNVERIFIED)" --> Server
    Server --> Data
    Client --> Data
    Passes -. "MemoryStore SpinReminders" .-> Notif["Open Cloud notification"]
```

Source: Systems. Test hook = `ServerStorage` attribute bridge `RunTests` / `TestResult`: **calctest 67, selftest 340, systemtest 33** checks (skill `anime-awakening-dev`). Re-runnable patch file: `.tools/AnimeAnalyticsFix.luau` (2026-10-02 analytics fixes); portal builder: `.tools/PortalBuilder.luau` (2026-10-01 v2 arch).

## Features

| Feature | Status | Notes |
|---|---|---|
| World 1 (15 stages, 5 zones) | Live | Grassy Plains, Dojo, Volcano, Sakura, Desert (Worlds and Stages) |
| World 2 Frozen Peaks | Live | built 2026-09-29; portal after W1 Stage 15 |
| World 3 | Locked "Coming Soon" | owner rule: not yet |
| Elites + stage boss bars with drops | Live | 2026-10-01 |
| Server bosses (every 10 min, join queue, SKIP 29 R$) | Live | Worlds and Stages |
| 43 cube pets + Dominus / Domortus / Neon / Golden Emperor | Live | Pets |
| Rebirth + Auto Rebirth pass | Live | one-tap rebirth v538 |
| Lucky Spin, VIP, Premium +10%, spin notifications | Live | 2026-10-02 (Systems) |
| Paid-random-item block (PolicyService) | Live | 2026-10-02 |
| Codes REBIRTH1 / STAGE6 | Live | v534, 2026-10-02 Saturday Rebirth and Stage 6 |
| Daily rewards, playtime rewards, quests, Next Goal bar | Live | Next Goal until Rebirth 4 (v537) |
| Trailer 16:9 + 9:16, gameplay video | Made | `Marketing/AnimeAwakening_*.mp4`; page video upload is an owner Open Items |

## Timeline

```mermaid
timeline
    title +1 Anime Awakening milestones
    2026-09-26 : First Studio MCP session, Luffy model work
    2026-09-29 : World 2 Frozen Peaks built
    2026-09-30 : Full improvement pass, 43 pets rebuilt
    2026-10-01 : Elites + boss bars, portals v2, first sale 5 R$
    2026-10-02 : Lucky Spin + VIP, policy blocks, v531 published
    2026-10-03 : v534 Saturday update with REBIRTH1 and STAGE6
    2026-10-04 : v536 tutorial guides the first rebirth
    2026-10-05 : v537 Next Goal to Rebirth 4, v538 one-tap rebirth
    2026-10-06 : Last daily analytics check logged
```

Sources: Changelog, 2026-09-26, Analytics Log. The 09-26 entry is the first request day in Request History; the experience's real creation date is **UNVERIFIED**.

## Analytics and money

> [!info] Funnel story
> The live hole was always the **first rebirth**: 278 finished the tutorial and 63 rebirthed (22.7%) on V529 (First Rebirth Return 2026-10-02). Phones were the real gap - 16.4% vs 58.4% on computers (2026-10-05 split) - fixed by v538's one-tap rebirth, after which the new cohort hit **36.5%** (Analytics Log 2026-10-06).

| Date (version) | Visits | Tutorial done | First rebirth | Money | Source |
|---|---|---|---|---|---|
| 2026-10-02 (V529) | 508 | 278 | 63 (22.7%) | 87 R$ / 3 days | Awakening Compare Checklist |
| 2026-10-03 (V531) | 834 | 73% of 611 | 23.9% of finishers | 89 R$ / 3 days | Awakening Hub 2026-10-03 |
| 2026-10-04 (v534) | - | 711 of 951 | 168 (23.6%) | prompt -> buy 1.72% | Analytics Log |
| 2026-10-05 (V537) | 1,966 | 1,176 of 1,598 | 277 (23.6%) | 154 R$ / 28 d, payer 0.12% | Analytics Log |
| 2026-10-06 (V538) | 2,082 | 1,250 of 1,695 | 304; new cohort 36.5% | 154 R$ / 28 d | Analytics Log |

- Retention (2026-10-05): DAU ~42, D1 1.14%, D7 0%. Acquisition: 1,062 of 1,137 new players came from sponsored ads; Search 1%, Home 0.
- Stage 6 (20K boss): 80 -> 36 on V529; kept ~42-44% after the boss line + STAGE6 code (Analytics Log 2026-10-04).
- Ads (28 d to 2026-10-05): 154.2K impressions, 852 plays, $8.74 + ad credit.
- Votes 12 up / 5 down, 15 favourites (2026-10-06).

## Gallery

![[Marketing/trailer frames 16x9.jpg]]
*Trailer frames (16:9) - "Train your power", "Beat 30 stages".*

| | |
|---|---|
| ![[Reference Images/2026-10-02 ref 353.webp\|300]] | ![[Reference Images/2026-10-02 ref 356.png\|300]] |
| Stage progression ref (normal -> elite -> boss) | Stage boss popup ref |
| ![[Reference Images/2026-10-02 ref 347.png\|300]] | ![[Reference Images/2026-10-01 ref 340.webp\|300]] |
| Power boost buttons + Auto toggle | Worlds menu (World 3 "Coming Soon") |
| ![[Reference Images/2026-10-01 ref 342.webp\|300]] | ![[Reference Images/2026-10-01 ref 343.png\|300]] |
| Cube pet style | Dominus style |

More: Reference Images (Pets / HUD / Stage progression sections).

## Key notes

- Game: +1 Anime Awakening · +1 Anime Awakening · Reference Game · Design Rules · Lessons Learned · Open Items
- Systems and balance: Systems · Worlds and Stages · Progression and Balance · Pets · Monetization · Asset IDs · Claude Technical Notes
- Growth: Analytics Log · Awakening Hub 2026-10-02 · Awakening Hub 2026-10-03 · Awakening Compare Checklist · Claude Fix Awakening 2026-10-02 · First Rebirth Return 2026-10-02 · Monetization Coach · Tiny MTX Playbook 2026-10-02 · Prompt conversion 2026-10-02
- LiveOps: 2026-10-02 Saturday Rebirth and Stage 6 · Discord and Patch Notes
- History: Changelog · Request History · Reference Images · Game Dev Playbook
- Studio: [[Swoozy HQ]] · [[Swoozy Glossary]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · [[Agent Team and Loop Workflow]] · [[Owner Rulings Index]] · [[Swoozy Template Architecture]]
- Sibling hubs: [[Build a Nest Hub]] · [[Catch a Crab Hub]] · [[Roll a Lumberjack Hub]] · [[Egg VS Egg Hub]] · [[UFO for Eggs Hub]]

#game/anime-awakening #reference #system
