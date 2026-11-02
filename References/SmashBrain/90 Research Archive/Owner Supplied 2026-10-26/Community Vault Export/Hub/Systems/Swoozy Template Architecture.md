> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: system
game: all
tags: [system, reference, game/egg-vs-egg, game/stack-for-eggs]
updated: 2026-10-21
status: active - the template every new Swoozy game starts from (skill files dated 2026-10-10, GameServer 2026-10-11)
sources:
  - ~/.claude/skills/swoozy-game-template/SKILL.md, templates/CONTRACT.md, templates/GameServer.luau, templates/local/check.ps1 + run_tests.luau, scripts/new_game.py
  - .tools/EggVsEgg/CONTRACT.md + Install.luau (the origin)
  - .tools/StackForEggs/CONTRACT.md + Install.luau (first game built from it), .tools/UFOForEggs (file names)
---

# 🧱 Swoozy Template Architecture

> [!info] What it is
> The **`swoozy-game-template`** skill holds Egg VS Egg's proven systems as a reusable kit. One command copies a working **server core**, a **UI kit and HUD**, server and client **plug-ins**, an installer, a world-builder skeleton and **local Lune + selene checks** into `.tools/<GameName>/`, so a new game's time goes into what makes it fun (SKILL.md).
> It was **born from Egg VS Egg's `EggServer`** (GameServer.luau header). EvE itself copied its patterns from Roll a Lumberjack (`LumberServer`, `LumberUI`…; EvE CONTRACT.md).
> Games built on it: [[Stack For Eggs Hub]] (prefix `Stack`, 2026-10-11) and [[UFO for Eggs Hub]] (prefix `Ufo`; `UfoServer` + many plug-ins). [[Touchdown Valley Hub]] is older and does **not** use it.

## 🗺️ Architecture

```mermaid
flowchart TB
    subgraph RS["ReplicatedStorage"]
        CFG["GameConfig<br/>items, rarities, XP, daily, gifts, quests,<br/>gachas + odds, passes, products"]
        PURE["Pure modules (game-specific)<br/>e.g. EggSim, StackSim, StackEcon"]
        REM["GameRemotes<br/>Act / State / Fx"]
    end
    subgraph SERVER["ServerScriptService.GameServer (Script = core)"]
        CORE["Core: session-locked saves, _Studio stores,<br/>money/XP/items, Robux + receipts + gifts,<br/>PolicyService, analytics, anti-cheat, admin,<br/>Act dispatcher + cooldowns, test hook"]
        CORE --> SP1["Rewards"] & SP2["Shop"] & SP3["Social"] & SP4["Profile"] & SP5["Trade"]
        CORE --> LOOPS["Loop (GAME-SPECIFIC seam)"]
    end
    subgraph CLIENT["StarterPlayerScripts.GameClient (LocalScript)"]
        BOOT["Bootstrap: plug-in loader, Fx handling,<br/>thumbstick fit, tutorial engine"]
        BOOT --> UI["UI kit (U)"] & HUD["Hud (H)"]
        BOOT --> CP1["Shop"] & CP2["Social"] & CP3["Profile"] & CP4["Trade"] & CP5["Inventory"] & CP6["Loop (seam)"]
    end
    LOAD["ReplicatedFirst.GameLoading"]
    WB["GameWorldBuilder (Edit)<br/>build new, swap on success"]
    TEST["ServerStorage.GameTest<br/>(BindableFunction, Studio)"]
    CLIENT -->|"Act(kind, ...)"| CORE
    CORE -->|"State(view) / Fx(kind, ...)"| CLIENT
    TEST --> CORE
    CORE --> CFG
    CLIENT --> CFG
```
<small>Source: templates/CONTRACT.md "Files and where they install", SKILL.md "What the template contains".</small>

## 📦 Modules

| Template file | Installs as | Does |
|---|---|---|
| `GameConfig.luau` | `ReplicatedStorage.GameConfig` | All data plus pure helpers: items, rarities, XP/levels, daily (7), playtime gifts, quests, gachas + odds, daily store, passes/products, `Short`, `IsAdmin`. **One marked section per agent** above `return C` |
| `GameServer.luau` | `ServerScriptService.GameServer` | **Core**: saves + fill/migrate, `_Studio` stores, money/XP/items/give, passes, products via `F.productKinds`, receipts saved before granting, gifts (offline store), PolicyService fail-closed, analytics helpers, anti-cheat, two-lock admin, Act remote with cooldowns, plug-in loader, test hook + core selftest |
| `GameRewardsServer` | `GameServer.Rewards` | daily, playtime gifts, quests + bonus, level rewards |
| `GameShopServer` | `GameServer.Shop` | gacha rolls (1 / 10) and the daily store |
| `GameSocialServer` | `GameServer.Social` | codes, online rewards, mails, group, invite, leaderboards, spender boards (all-time + weekly) |
| `GameProfileServer` | `GameServer.Profile` | profile stats |
| `GameTradeServer` | `GameServer.Trade` | crash-safe trading |
| `GameLoopServer` | `GameServer.Loop` | **YOUR GAME's loop** (the seam; example act `Collect`) |
| `GameClient.luau` | `StarterPlayerScripts.GameClient` | bootstrap, plug-in loader, Fx Toast/Thanks/Shout/Open, phone thumbstick fit, tutorial engine |
| `GameUI.luau` | `GameClient.UI` | **UI kit `U`**: windows, tiles, buttons, Robux buttons, toasts, sounds, scaling, 44 px tap pads, colour palette, owner icon pack |
| `GameHud.luau` | `GameClient.Hud` | lobby HUD `H` (left tiles, top buttons, badges, main action slot) + Daily / Gifts / Quests / Settings windows |
| `GameShop / GameSocial / GameProfile / GameTrade / GameInventory / GameLoop` | `GameClient.<Name>` | the client window for each server plug-in, plus the loop client |
| `GameLoading.luau` | `ReplicatedFirst.GameLoading` | loading screen with a diagonal wipe |
| `GameWorldBuilder.luau` | run in Edit | map skeleton; crash-safe build-new-then-swap; the world names that plug-ins hook |
| `Install.luau` | run in Edit | installer: **compile-checks every file first**, then replaces; HttpEnabled on only during the install |
| `local/` (`run_tests.luau`, `check.ps1`, `selene.toml`, `roblox.yml`) + `.stylua.toml` | - | local checks without Studio |
| `CONTRACT.md` | - | contract template + the plug-in rules |

### Plug-in rules (one breath)
- **Server plug-in** = a ModuleScript under GameServer, `return function(ctx)`. `ctx = {C, F, H, profiles, ownsPass, noRandom, sessionStart, isAdmin, STUDIO, KEY, store(name), remotes, remote(name, class), FxR, StateR}`.
- **Client plug-in** = a ModuleScript under GameClient, `return function(U, H)`. It **never decides anything**: it draws `U.S` (the latest State) and sends `U.Act:FireServer(kind, ...)`.
- Wrap `F.newProfile`, `F.fill` and `F.view` by calling the old one first. Every new act needs an `H.<Kind>` handler and `F.cooldown.<Kind>` (default 0.2 s). **Every rule gets a selftest** (`F.selftests.<Name>`).
- Hooks: `F.productKinds`, `F.canBuy`, `F.adminSubs`, `F.OPENED`, `F.onJoinFns` / `F.onLeaveFns`, `F.testCmds`, `F.onPass` / `F.onReceipt` / `F.afterReceipt` (chain the previous one), `F.LEADERSTATS`, `F.ONB`.

## 📡 Remotes pattern

| Remote | Direction | Payload |
|---|---|---|
| `Act` RemoteEvent | client → server | `(kind, ...)`. Core: `Robux, Gift, Tut, Opened, Setting, Admin`. Rewards: `ClaimDaily, ClaimGift, ClaimQuest, ClaimQuestBonus, ClaimLevel`. Shop: `Roll, StoreBuy`. Social: `Redeem, ClaimOnline, ClaimMail, ClaimGroup, ClaimInvite`. Trade: `TradeRequest…TradeCancel`. Loop: game-specific |
| `State` RemoteEvent | server → client | the **full player view** after every change (batched: one push per frame) |
| `Fx` RemoteEvent | server → client | `Toast, Thanks, Shout, Open, Rolled, Trade` (+ game kinds such as EvE `Snap`/`Match`, Stack `PetCash`) |

> [!warning] Unknown Act kind = auto-ban
> The server **bans unknown Act kinds**, because a real client never sends one. Before every install, grep each client `Act:FireServer("Kind"` against the server's `H.Kind` handlers. Auto-ban is only for what a real client can never send (unknown act, non-string act, admin command from a non-admin). It is **never** for timing, rate, distance or bad values, which just get refused. 10 points = a 7-day Roblox Ban API ban; admins are never banned; Studio only records (GameServer.luau "anti-cheat"). More: [[Receipts and Security Model]].

## 💾 Session-locked saves

```mermaid
sequenceDiagram
    participant S as Server (JobId)
    participant DS as DataStore KEY_v1 (or KEY_Studio_v1)
    S->>DS: UpdateAsync(load): if Lock held by another job and < 120 s old, wait
    DS-->>S: profile + Lock = {Job, T}
    S->>S: F.fill (sanitise + migrate, dictionaries only)
    loop every 60 s
        S->>DS: UpdateAsync(save, keep Lock)
    end
    S->>DS: on leave / BindToClose: save + release Lock
```
- `Lock = {Job, T}`, stale after 120 s, autosave every 60 s, release on leave, `BindToClose` (templates/CONTRACT.md "Saving").
- **Studio never touches live data**: `store(name)` = `KEY_Studio_<name>` in Studio. Shout topics, ordered boards and MemoryStore have twins too.
- Studio with API access off → a throwaway profile (`NoSave`). Corrupt or locked saves never load (EvE security fixes, 2026-10-10).
- Schema for a newer game: [[UFO Save Schema]].

## 💸 Receipts, gifts, PolicyService
- **Grant once per PurchaseId** (dictionary plus a FIFO list of the last 50). Return "granted" only **after the save succeeded**. An unknown product returns `NotProcessedYet`. A product that can't be given gives gems instead.
- **Gifts**: every pass has a `Gift<PassKey>` product. Gifts for offline players wait in the `Gifts` store until they join (give, save, then remove).
- **PolicyService fail-closed**: `noRandom[p]` stays true until a real "not restricted" answer, and every paid-random thing is blocked while it is true.
- Full model: [[Receipts and Security Model]].

## 🧪 Studio test hook + selftest
- `ServerStorage.GameTest:Invoke(cmd, ...)` acts as player 1: `selftest | coins n | gems n | give itemId | reset | get | act kind ...` plus plug-in commands.
- `selftest` runs each `F.selftests.<Name>` on a **fresh throwaway profile** (its pop-ups are hidden) and returns `PASS n`. Example check: unknown products are never granted.
- Real numbers: EvE **PASS 255** (2026-10-11), Stack For Eggs **PASS 203** (2026-10-11).

## 🧰 Local checks (no Studio)
```powershell
powershell -ExecutionPolicy Bypass -File .tools\<Game>\local\check.ps1   # -> "CHECK PASS: tests pass, selene 0 errors"
```
- `run_tests.luau` (Lune 0.10) shims just enough Roblox (ReplicatedStorage proxies, **Roblox's PCG32 `Random`**, `task`, `loadstring`) to load the config and pure modules. Suites: `compile` (every .luau compiles), `config` (invariants), plus one suite per pure module (sim, economy curve).
- `selene` with a real-bugs-only `selene.toml` + `roblox.yml`. A Claude Code hook runs the checks after every `.luau` edit (EvE / Stack AGENT_BRIEF.md).
- Keep game logic **pure** (no Instances) so Lune can test it, for example `EggSimTest` and `StackSimTest` / `StackEconTest`.

## 🚀 Spinning up a new game

```mermaid
flowchart LR
    R["1 Research the trend game<br/>'Game' Research.md"] --> D["2 Design doc in Plans/<br/>WAIT for owner approval"]
    D --> N["3 new_game.py 'Name' --prefix X<br/>to .tools/Name/"]
    N --> C0["local check.ps1:<br/>CHECK PASS"]
    C0 --> K["4 Fill CONTRACT.md first<br/>(ids, files, world names, acts)"]
    K --> A["5 Parallel agents by file ownership<br/>+ studio.lock"]
    A --> L["6 Local checks after every change"]
    L --> I["7 Install in EDIT mode<br/>then selftest PASS n"]
    I --> U["8 UI + map checkers"]
    U --> S["9 SAVE constantly<br/>publish only on owner's word"]
    S --> V["10 Vault logging"]
```
- `new_game.py` substitutes `Template Game` → display name, `TemplateGame` → key (DataStores, installer URL), `Game<Upper…>` → `<Prefix><Upper…>`. It leaves Roblox API words (`GamePass`, `GameId`, `GameSettings`…) alone and **refuses to overwrite** a non-empty folder.
- **studio.lock**: create it atomically, only take it when absent or > 10 min old, touch it every minute, delete it after. About 3 Studio agents at once is the safe limit. See [[Agent Team and Loop Workflow]].
- Template fixes flow back: Stack's flaky `fill() is idempotent` selftest fix was also applied in the template (2026-10-11, Stack For Eggs).

> [!tip] Owner rules baked in
> Kid words, honest odds, one badge, never reward likes. Phones first (taps ≥ 44 px, nothing under the top bar or the thumbstick area). Admins `3744109040` + `352164159` with two locks. HttpEnabled is only on during installs. Many cheap micro-transactions with a thank-you card. Retention: tutorial, daily (day 7 exclusive), quests, playtime up to 2 h, level rewards, codes, analytics funnels (≤ 10 recurring). Lighting belongs to the owner. Source: SKILL.md "The owner's rules". Index: [[Owner Rulings Index]].

## 🔗 Related
[[Swoozy HQ]] · [[Receipts and Security Model]] · [[UFO Save Schema]] · [[Tools and Scripts]] · [[Agent Team and Loop Workflow]] · [[Bug and Fix Encyclopedia]] · [[Swoozy Glossary]] · [[Egg VS Egg Hub]] · [[Stack For Eggs Hub]] · [[UFO for Eggs Hub]] · [[Touchdown Valley Hub]] · Egg VS Egg · Roll a Lumberjack · New Game Starter Prompt · Game Dev Playbook · Design Rules · Lessons Learned · How Claude Works · Claude Toolbox and Future Games · Security Review 2026-10-10
