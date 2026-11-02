> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: game-hub
game: touchdown-valley
tags: [game/touchdown-valley, reference]
updated: 2026-10-21
status: saved in Studio, NOT published; 2026-10-11 MASTER UPDATE logged "IN PROGRESS"
sources:
  - .tools/TouchdownValley/AGENT_BRIEF.md, Install.luau, RoundService.server.luau, Footballs.luau, Passes.luau, ProductService.server.luau (file dates 2026-10-05..2026-10-11)
  - .tools/TouchdownValleyBuilder.luau (2026-10-06), .tools/TouchdownValleyInstall.luau (2026-10-05)
  - Changelog.md "Touchdown Valley" entries 2026-10-05..2026-10-11, Request History/2026-10-05 + 2026-10-11, Minimal UI Demo.md
  - Claude transcript d1ec2a4a (owner brief "follow Huss Valley")
---

# 🏈 Touchdown Valley - Hub

> [!info] One line
> An American-football round game: two teams, everyone carries their own ball, **score touchdowns, dodge the defenders, catch the attackers**. The owner told agents to look at **Huss Valley** (2026-10-05) and to "follow Huss Valley" for the UI theme. Huss Valley: tag across a field, 1 chaser vs runners, crossings to win, sideways dash, Codes under a + menu.
> Index: [[Swoozy HQ]] · Origin: Minimal UI Demo ("Touchdown Valley version", 2026-10-05)

> [!warning] Status
> Every Changelog entry ends "SAVED (not published)". The **2026-10-11 MASTER UPDATE** (5v5 loop, battle pass, passes, 20 new skins, auras, trails, codes, spectate fix) is logged as **IN PROGRESS**: the LOOP, MONEY, COSMETICS and PASS agents report "tested in Studio, saved", but there is **no SKINS agent line**. That night the owner said "stop all task". The state after that is **UNVERIFIED**. All pass and product ids are still `0` ("Coming soon").

> [!note] Not built on the Swoozy template
> This game is older than [[Swoozy Template Architecture]]. It uses its own "ponytail" style: many small scripts, `UIKit.luau`, Player attributes as state, and **one RemoteFunction per system** (`(action, arg) -> {ok, msg?}`) with a 0.35 s per-action rate limit (AGENT_BRIEF.md).

## 🆔 IDs

| What | Value | Source |
|---|---|---|
| Place id | `75819837680080` | AGENT_BRIEF.md |
| Universe id | `10769561024` | AGENT_BRIEF.md |
| Group | `841991550` | AGENT_BRIEF.md, Passes.luau |
| Game passes | VIP, Trail Pack, Aura Pack, Emote Pack, Premium Battle Pass, Kill Sound pass: **all `id = 0`** (not created) | Passes.luau, Changelog 2026-10-08/11 |
| Dev products | Coins1-3 (49 / 199 / 499 R$ → 1,000 / 5,500 / 15,000 coins), Gems1-3 (99 / 499 / 999 R$ → 50 / 280 / 650 gems): **`productId = 0`** | Footballs.luau `Products` |
| Codes | ANTHONYISCOOL, RELEASS, TOUCHDOWN, WHFAN, ZARYYISLAME, ZAMMYISTUFF (KICKOFF dropped) | Changelog 2026-10-11 |
| DataStores | `PlayerExtras_v1` (settings, codes), `PurchaseHistory_v1` (last 50 PurchaseIds), `InviteReferrals_v1`, plus the LobbyService PROFILE | LobbyService / ProductService |
| Owner animations | right dash 93545065212526, left dash 72122075147571, hurdle 1 121318664431569 (hurdle 2 139798262663351 fails to load) | Changelog 2026-10-06/08 |
| Badges | none found (**UNVERIFIED**) | - |
| Reference game | **Huss Valley** (trending list: universe `10764627709`, root place `107535308163741`) | Claude transcript 80d1bb52 (trend scan) |

## 🎯 Pitch and reference

| | |
|---|---|
| **Inspired by** | **Huss Valley** (tag across a field). The owner said to look at it and follow its UI. This is a looser riff than the 1:1 copies in [[Egg VS Egg Hub]] and [[Stack For Eggs Hub]] |
| **Theme** | American football: stadium navy panels, gold, mint, Oswald headlines, Montserrat body, no background lines in menus |
| **Rules** | young audience: taps ≥ 44 px, odds shown before paid random, paid random blocked for PolicyService-restricted players, nothing may lag |
| **Name** | Minimal UI Demo notes "Touchdown Valley" was only a suggested name and had not been checked on Roblox search (2026-10-05) |

## 🔁 Core loop (current: 5v5, 2026-10-11)

```mermaid
flowchart LR
    LOB["Lobby island<br/>shop, crates, wheel, leaderboards"] --> INT["Intermission<br/>(min 2 players)"]
    INT --> VOTE["CHOOSE A MAP vote<br/>TheValley / TheBarn / TheTundra"]
    VOTE --> KO["KICKOFF: Home (left) vs Away (right)<br/>max 10, shuffled; 3-2-1-GO"]
    KO --> SCR["SCRAMBLE<br/>tackle = knocked down 2.5 s"]
    SCR --> ATK["ATTACK phase: every attacker<br/>runs their own skin ball"]
    ATK -->|"reach end zone"| TD["TOUCHDOWN +1"]
    ATK -->|"caught by defender"| OUT["Out for the round"]
    TD --> SWAP["Teams swap"]
    OUT --> SWAP
    SWAP -->|"< 6 phases or tie<br/>(sudden death to 12)"| ATK
    SWAP -->|"done"| END["Stats card: winner, MVP, TDs,<br/>hurdles, catches<br/>Coins + XP + SeasonXP"]
    END --> LOB
```
<small>Source: Changelog 2026-10-11 LOOP, RoundService.server.luau (`MIN_PLAYERS 2, MAX_PLAYERS 10, PHASES 6, MAX_PHASES 12`). Roles are Scrambler / Attacker / Defender. Abilities: dash (Space / X), hurdle (Q, timed vs a Push = ragdoll), Push (defenders, 4 charges).</small>

> [!example]- Older loop (2026-10-06, replaced)
> One random Main Defender picks a runner → "CHICKEN OR CARRY?" → the carrier runs; a catch drops the ball; the caught player joins the defense; touchdown = +1 win, +100 coins (Changelog 2026-10-06).

## 🏗️ Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        SH["Shared: Footballs, UIKit, Inventory,<br/>Cosmetics, BattlePass, Passes"]
        REM["Remotes: Lobby (RF), Round, Ability,<br/>Passes, Cosmetics, BattlePass, Purchase"]
        MV["MapVote (RemoteEvent)"]
        MAPS["Maps: TheValley, TheBarn, TheTundra"]
    end
    subgraph SSS["ServerScriptService"]
        LS["LobbyService<br/>PROFILE save, shop, codes, settings"]
        RSV["RoundService<br/>5v5 loop, bots in Studio"]
        MS["MapService + MapBoot"]
        PS["ProductService<br/>ProcessReceipt"]
        PAS["PassService"]
        CS["CosmeticsService"]
        BPS["BattlePassService"]
        LB["LeaderboardService"]
        PT["PlayerTags"]
    end
    subgraph CL["Client (StarterPlayerScripts / ReplicatedFirst)"]
        UI1["LobbyUI, GameHUD, RoundUI, RoundStats"]
        UI2["CosmeticsUI, BattlePassUI, CurrencyShop, Emotes"]
        UI3["Abilities, MapVoteUI, SpeedLines,<br/>LeaderboardMotion, LoadingScreen"]
    end
    CL <-->|"one remote per system<br/>(action, arg) -> {ok, msg}"| SSS
    SSS --> SH
    CL --> SH
    PS -->|"SaveNow"| LS
    MS --> MAPS
```
<small>Source: `.tools/TouchdownValley/` file list and Install.luau FILES. Lobby and map builders: `TouchdownValleyBuilder.luau`, `LobbyBuilder.luau`, `BallSkinsBuilder.luau`. Player state = Player attributes (Coins, Gems = "Diamonds", OwnedBalls, Wins, XP, Level, OwnedAuras/Trails/Emotes, SeasonXP…), saved by LobbyService; `DataLoaded` gates grants.</small>

## ✅ Features

| Area | Feature | Status |
|---|---|---|
| Loop | 5v5 team loop, scramble, attack phases, sudden death | ✅ tested 2v2 with bots (2026-10-11) |
| Loop | Dash / hurdle + ragdoll / push by role | ✅ 2026-10-08 |
| Maps | 3 maps, vote popup, swap (1 map in the world at a time) | ✅ 2026-10-05 |
| Lobby | Shop, Rookie/All-Star crates, spin wheel + pad, leaderboards (Level/Wins/LMS/Catches), like reward | ✅ 2026-10-05/06 |
| Skins | 18 balls with their own art and 3D textures; +20 new (Black Ice, Venom Fang, Abyssal…) | ✅ 18 / ⏳ 20 (no SKINS log line, **UNVERIFIED**) |
| Cosmetics | 25 auras, 30 trails, 4 crates with odds, free aura spin every 10 min | ✅ 2026-10-11 |
| Battle pass | "KICKOFF SEASON", ends **2026-11-10 UTC**, 30 tiers × 300 SeasonXP, free + premium, 5 challenges | ✅ code; premium id 0 |
| Money | VIP / Trail / Aura / Emote passes, 6 currency packs, ProcessReceipt with save-then-grant | ✅ code; **all ids 0** |
| Social | Codes, invite referrals, player tags (Lv, wins, VIP pill), emote wheel (7 R6 emotes) | ✅ |
| HUD | Scoreboard bar, banners, 3×3 side menu, settings (music/SFX sliders), spectate (fixed) | ✅ |
| Polish | Speed lines, leaderboard motion, loading screen, Terrain water, checker on all faces | ✅ |

## 🗓️ Timeline

```mermaid
timeline
    title Touchdown Valley milestones (Changelog dates)
    2026-10-05 : Minimal UI demo themed as Touchdown Valley : "The Valley" map + lobby, water, borders : 3 maps + vote + loading screen : Crash, then reinstalled from vault : HUD, settings, codes, spectate
    2026-10-06 : Core loop (RoundService) : Defender wall, dash, hurdle : American-football UI theme : Nature, stands, 9 audited bugs fixed
    2026-10-08 : Abilities by role (push, hurdle ragdoll) : Round stats card : Robux currency shop, 8 new balls (18)
    2026-10-11 : MASTER UPDATE (IN PROGRESS) : 5v5 loop, battle pass, passes, auras, trails, codes : "stop all task"
    2026-11-10 : Battle pass season end (planned)
```

## 🖼️ Screenshots

> [!note] No game screenshots in the indexed vault
> No Touchdown Valley playtest captures were found under `Playtest Screens/` or `Reference Images/`. Art exists only in the hidden `.tools/TouchdownValley/img/` folder: ball icons `football_*.png`, textures `tex_*.png`, previews `_preview_balls.png`, `_preview_football.png`, `_preview_textures.png`, and HUD icons `coin.png`, `gem.png`, `wheel.png`. Obsidian can't embed those. **Next step:** capture lobby, kickoff and touchdown shots into `Playtest Screens/TDV <date>/`.

## 🔗 Key notes

> [!abstract] Notes that mention this game
> Minimal UI Demo (origin) · 2026-10-05 · 2026-10-11 · Changelog (search "Touchdown Valley") · Design Rules · Lessons Learned

**Studio-wide:** [[Swoozy HQ]] · [[Receipts and Security Model]] · [[Agent Team and Loop Workflow]] · [[Tools and Scripts]] · [[Bug and Fix Encyclopedia]] · [[Owner Rulings Index]] · [[Swoozy Glossary]] · [[Swoozy Template Architecture]] (a newer pattern this game does not use) · sister games [[Egg VS Egg Hub]], [[Stack For Eggs Hub]], [[UFO for Eggs Hub]]

> [!tip] Working on this game
> Read `.tools/TouchdownValley/AGENT_BRIEF.md`. Shared files (`Footballs`, `LobbyService`, `LobbyUI`, `Install`) only get small local edits, re-read right before each edit. New files must be listed in Install.luau `FILES`. Install in EDIT mode, playtest (Studio spawns bots), check the console is clean, then save with `SaveStudio.ps1 "Touchdown Valley"`. Max 3 agents in Studio at once. Never publish.
