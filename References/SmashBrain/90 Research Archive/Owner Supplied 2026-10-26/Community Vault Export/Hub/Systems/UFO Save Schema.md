> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: system
game: ufo-for-eggs
tags: [game/ufo-for-eggs, system, reference]
updated: 2026-10-21
status: active
sources:
  - UfoServer.luau L35-53 (stores), L100-203 (newProfile, fill, MIGRATE), L205-375 (session lock + save), L1755-1830 (leave, autosave, BindToClose)
  - UfoPlotServer.luau L2231-2431 (plot fields, SchemaVersion 3)
  - UfoRunServer / UfoTrainServer / UfoRebirthServer / UfoWheelServer / UfoRewardsServer / UfoSocialServer / UfoEventServer / UfoHelper / UfoFuseServer / UfoFreeRewardsServer (F.newProfile wrappers)
  - UfoConfig.luau C.SAVE (L1748-1771)
---
# UFO Save Schema

#game/ufo-for-eggs #system #reference

> [!info] Summary
> One **session-locked** profile per player in the DataStore `UFOForEggs_v1`, key `u<UserId>`. Core shape version `V = 4` (`C.SAVE.SCHEMA_V`), plot shape `SchemaVersion = 3` (`C.SAVE.PLOT_SCHEMA`). Every load passes through `F.fill`, which fixes types, drops NaN and unknown ids, and runs the migrations. Studio never touches live data.
> Back to [[UFO for Eggs Hub]] · Related: [[Receipts and Security Model]] · [[Swoozy Template Architecture]] · [[Bug and Fix Encyclopedia]]

## DataStores

Names only. Every name is `KEY .. SCOPE .. name` with `KEY = "UFOForEggs"` (UfoServer.luau L36-53).

| Store | Purpose | Owner file |
|---|---|---|
| `v1` | player profiles (`u<UserId>`) | UfoServer |
| `Bans_v1` | auto-ban records | UfoServer |
| `Archive_v1` | old profile before an admin soft reset (key `u<UserId>_<time>`, never deleted) | UfoServer (M3, 2026-10-18) |
| `Gifts_v1` | gifted passes waiting for an offline receiver | UfoServer |
| `GiftIntent_v1` | who a gift prompt was for, written before the Robux prompt | UfoServer (AUDITFIX, 769ae18) |
| `Trades_v1` | pending trades (Trade is OFF) | UfoTradeServer |
| `Mail_v1`, `Inbox_v1` | mails | UfoSocialServer |
| Ordered `LB_<Stat>` | leaderboards (CashPerSec, BestDist, Rebirths, TimePlayed ...) | UfoSocialServer, UfoRunPodium |
| Ordered `LB_Spent`, `LB_SpentW_<week>` | Top Spenders | UfoSocialServer |
| MessagingService topic `UFOForEggsShout` (`Shout_Studio` in Studio) | cross-server shouts | UfoServer |

### Scopes: live vs Studio

| Where | SCOPE | Example |
|---|---|---|
| Live server | `_` | `UFOForEggs_v1` |
| Studio | `_Studio_` | `UFOForEggs_Studio_v1` |
| Studio + workspace attribute `UfoFreshTest = true` | `_StudioFresh<os.time()>_` | a brand-new scope every Play |

> [!warning] UfoFreshTest
> The fresh-test switch only works when `RunService:IsStudio()` is true (selftest "fresh-test switch is Studio-only", 4d357c6). The server prints `[Store] SCOPE=...` at start so testers can check it. Owner rule: keep it **TRUE until publish**, then turn it OFF, save and publish (HANDOFF 2026-10-21). Never reset the owner's own profile.

In Studio with API access off, the player gets a throwaway profile that is never written (`NoSave` attribute, UfoServer.luau L300-304).

## Session lock

```mermaid
sequenceDiagram
    participant P as Player joins
    participant S as This server
    participant DS as DataStore v1
    P->>S: PlayerAdded
    S->>DS: UpdateAsync claimTransform
    alt no save
        DS-->>S: new profile with Lock and Session
    else lock held by another server under 120 s
        DS-->>S: locked
        S->>S: wait - backoff 2, 4, 8, 15 s, never past lock stale time
        S->>DS: retry until LOCK_TIME plus 30 s
    else save from a newer build
        DS-->>S: newer - kick, save is safe
    else not a table
        DS-->>S: corrupt - kick, never overwrite
    else ok
        DS-->>S: claimed with Lock Job and T, new Session GUID
    end
    S->>S: F.fill - types, migrations, plug-in fields
    loop every 60 s
        S->>DS: UpdateAsync saveTransform - only if Session still matches
    end
    P->>S: leaves or server closes
    S->>DS: release save - Lock cleared, Session kept
```

- `LOCK_TIME = 120` s (UfoServer.luau L205). A lock older than that is stale and can be taken.
- Each load makes a new **session GUID** (fix B, 954a590). `saveTransform` writes only while the stored `Session` still matches; otherwise the status is `lost`, autosave stops and the player is kicked with "Your game was opened on another server".
- Autosave every 60 s (L1792-1800). One leave path for `PlayerRemoving` and `BindToClose`: plug-in leave hooks first, then the release save (L15, 2026-10-18). `BindToClose` waits up to `CLOSE_WAIT = 25` s (5 s in Studio).
- **Size gate** (`C.SaveSizeStatus`, M4): at 60 % of the 4,194,304-char limit the player is warned and Auto Place / Auto Hatch pause; at 95 % the write is skipped (last good save kept) and growth actions refuse. On leave with an oversize save the receipt memory is trimmed to 50 first.

## Versioning and migration

`F.MIGRATE[v](d)` lifts a save from `v - 1` to `v`. `d.V` is stamped only when **every** step succeeded; a failed step keeps the old V, reruns next load, and blocks saving this session (security review 2026-10-19).

| V | Change | Commit |
|---|---|---|
| 1 | original shape | 1b4baf6 |
| 2 | PenCapacity went from 8 one-cell levels to 3 block steps (cells 1/4/7/9); old level rounds **up** | b0c0d1c |
| 3 | Thrust / Speed stand levels become owned-item bitmasks `Owned[id] = 2^L - 1` (stands any order) | 26cbdb1 |
| 4 | pen steps become whole-strip rectangles (cells 1/3/6/9); each old step maps to the new step at or above it | 0d0952e |

`C.SchemaGate(V, SchemaVersion)` returns `newer` for a save written by a newer build; that save is **never claimed or written** by an older server (L16, 42a56c1). The Lune `penrect` suite (104 checks) proves no player loses a pen cell.

## Profile fields

Dictionaries only, never arrays with gaps. Defaults come from `F.newProfile()` plus each plug-in's wrapper.

### Core (UfoServer.luau L101-106)

| Field | Type | Default | Notes |
|---|---|---|---|
| `V` | number | 4 | core schema version |
| `Coins` | number | 0 | shown as **Cash** |
| `Gems`, `Level`, `Xp` | number | 0, 1, 0 | Gems and Levels OFF |
| `Items` | {[id] = {N}} | template starters | template items, unused by UFO |
| `Passes` | {[key] = true} | {} | gifted / granted passes |
| `Receipts` | {[PurchaseId] = true} | {} | dedupe set |
| `ReceiptList` | {PurchaseId} | {} | FIFO, newest `C.RECEIPT_KEEP = 200` kept |
| `Tut` | number | 0 | tutorial step, 11 = done (`C.TutSteps`) |
| `Onb` | {[step] = true} | {} | onboarding funnel steps |
| `Settings` | {Sfx, Music, Shake, LowFx, ReducedMotion, QuickBoarding, ShowOtherPets, ShowMyPets, AutoSell*, AutoPlace} | {Sfx = 1, Music = 1} | whitelist `F.SETTINGS`; numbers clamped 0..1 |
| `StarterBought` | boolean | false | |
| `DealDay` | number | 0 | UTC day of the last Daily Deal |
| `FirstJoin` | number | os.time() | kept across resets |
| `Spent` | number | 0 | Robux spent |
| `Trails`, `PacksBought` | {[id] = true} | {} | |
| `Owned` | {ThrustTraining, FlightTraining} bitmasks | 0, 0 | V3 |
| `GiftCredits` | {[passKey] = n} | absent | gift-race refund credits |
| `Lock`, `Session` | table, string | set on claim | session lock (not game data) |

### Plot (UfoPlotServer.luau L2231-2243, `SchemaVersion = 3`)

| Field | Type | Default | Notes |
|---|---|---|---|
| `Upgrades` | {ThrustTraining, FlightTraining, PenCapacity} | 0, 0, 0 | stand counts + pen step |
| `Animals` | {[id] = {Species, Zone, Rarity, Mutation, Size, SizeX, Weight, Gender, Pos, At, Egg ...}} | {} | cap `C.ANIMALS.CAP = 200`; Weight (kg) + Gender rolled once at hatch (d8f7941); Pos = plot-local spot |
| `PendingEggs` | {[eggId] = egg record} | {} | eggs waiting to be placed (cap 10 per run gate) |
| `Growing` | {[eggId] = growing egg} | {} | placed eggs with timers |
| `ClaimedEggs` | {[eggId or runId] = true} | {} | newest 100, idempotency for `F.addPendingEgg` |
| `Index`, `IndexClaimed` | sets by species | {} | |
| `IndexMut`, `IndexMutClaimed`, `IndexMutBoost` | by mutation | {} | Index per mutation (2026-10-17 overhaul) |
| `LastSeen`, `OfflineCash`, `OfflineAway` | number | 0 | offline income |
| `Active` | {[animalId] = true} | {} | earning animals |
| `ActiveSlots`, `ActiveRobux` | number | 0 | Cash vs Robux slot buys |
| `TutReward` | boolean | false | tutorial egg given |
| `TutV` | number | 2 | 11-step launch-first tutorial |
| `Boosts` | {[kind] = until} | {} | timed boosts |
| `Skins` | {[id] = true} | {} | UFO skins |
| `ThrustMultTier` | number | 0 | Robux Thrust multiplier tier 0-4 |
| `GrowTokens` | number | 0 | max 1000 |
| `BadgeDone` | {[key] = true} | {} | badges awarded |
| `PassSeen` | {[passKey] = true} | {} | pass-size bonuses seen |
| `CashPerSec` | number | 0 | top-level for leaderboards |
| `Quarantine`, `QuarantineCount` | table, number | absent | bad records moved aside instead of deleted |

### Other plug-ins

| Plug-in | Fields (default) |
|---|---|
| Run (UfoRunServer L574-579) | `Stats = {Launches 0, Escapes 0, Fails 0, WeakStreak 0, SizePity 0, GoldenPity 0, FirstEgg false}`, `BestDist 0`, `ZonesSecured {}` |
| Train (UfoTrainServer L165-172) | `Thrust 0`, `FlightSpeed 0`, `UfoTier 0`, `UfoTierOn 0`, `SkinOn ""` |
| Rebirth | `Rebirths 0`, `RebirthReadyAt 0` |
| Wheel | `WheelSpins 1` (START_SPINS), `WheelPaid 0`, `WheelSec 0`, `WheelNextAt 0` |
| Rewards | `Daily = {Day 0, Streak 0, V 2}`, `Quests {}`, `LvClaimed 1` |
| Social | `Codes`, `MailGot`, `InviteFrom`, `PassSpent` (sets), `Online = {Day, Sec, Got}`, `InvitedBy 0`, `GroupClaimed false`, `InviteClaimed false` |
| Events | `EventTokens 0` |
| Helper | `Helper = {On, Lv, Next, Away, Trips, Seen, Seq}` (Next / Seen minted from the clock when missing, 2eb0eb8) |
| Fuse | `FuseTipSeen false` |
| Free Rewards | `FreeRewardClaimed false` |

> [!note] Not saved
> The **run** (state, egg roll, guardian) lives in server memory only ([[UFO Run State Machine]]). A secured egg is saved through `F.addPendingEgg` plus a throttled save (`C.RUN.SAVE_THROTTLE = 6`).

## Lessons that shaped this

- `fill(fill(new)) == fill(new)` must hold; a fresh profile now carries `Owned = {ThrustTraining = 0, FlightTraining = 0}` so migration 3 does nothing on it (4ea1283, selftest "fill() is idempotent").
- An admin reset once shrank the owner's paid pen, so resets are **soft** (archived) and keep Receipts, ReceiptList, Passes and FirstJoin (UfoServer.luau L1611-1621; AGENT_BRIEF "OWNER SAVE").
- System Test C (26feab9) added a migration fixture: old training fields, pre-weight animals, NaN values.

## See also
[[Receipts and Security Model]] · Code Review Full 2026-10-18 · TUNING 7.38 · [[Swoozy Template Architecture]] · [[Egg VS Egg Hub]] · Lessons Learned
