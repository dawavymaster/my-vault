> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: system
game: ufo-for-eggs
tags: [game/ufo-for-eggs, system, reference, lesson]
updated: 2026-10-21
status: active
sources:
  - UfoServer.luau (Robux L980-1390, anti-cheat L900-939, admin L1603-1666, Act gate L1668-1698, join L1712-1738)
  - UfoAdmins.luau, UfoConfig.luau (C.Passes, C.Products, C.RECEIPT_KEEP, C.ADMIN_ABUSE, C.FLIGHT.VALIDATION)
  - CONTRACT.md "Server core - plug-in rules", "Act kinds"
  - commits d460077, 42a56c1, 3ad0c0e, 769ae18, f0b292d (security reviews 2026-10-18 .. 2026-10-20)
  - Security Review 2026-10-10.md (Egg VS Egg, template lineage)
---
# Receipts and Security Model

#game/ufo-for-eggs #system #lesson

> [!info] Model in one line
> The client only **asks** through one `Act` RemoteEvent; every request is type, range and rate checked on the server, and the server owns all state (UfoServer.luau L1-3). Robux grants happen **once per PurchaseId** and are only reported as granted **after a save holds them**.
> Back to [[UFO for Eggs Hub]] · Related: [[UFO Save Schema]] · [[UFO Run State Machine]] · [[Swoozy Template Architecture]] · Security Review 2026-10-10

## What came from the template

UFO for Eggs was copied from the shared Swoozy template on 2026-10-15 (1b4baf6), whose core is Egg VS Egg's `EggServer` (UfoServer.luau L5: "Born from Egg VS Egg's EggServer"). See [[Swoozy Template Architecture]] and [[Egg VS Egg Hub]].

| Part | From the template (Egg VS Egg lineage) | Changed in UFO for Eggs |
|---|---|---|
| Session-locked saves, `_Studio` store twins, BindToClose | yes | fresh-test scope, schema gate, size gate, soft reset (see [[UFO Save Schema]]) |
| ProcessReceipt dedupe + save-before-grant | yes (listed "clean" in Security Review 2026-10-10) | per-player receipt queue, no rollback, Random waits for policy (f0b292d) |
| Gift products per pass, gift store | yes | gift intent store (769ae18), gift-race fallback + gift credits (8fd5703) |
| PolicyService paid-random block (fail closed) | yes | `F.policyKnown` wait for receipts (f0b292d) |
| Two-lock admin | yes | admin ids moved out of the replicated config (L14, 2026-10-18) |
| `Act` remote validation + cooldowns + burst cap | yes | unknown kinds dropped, not banned (H2, d460077) |
| Anti-cheat points + Ban API | yes | only repeated admin abuse can ban |
| Analytics funnels, Studio test hook + selftest | yes | 10 UFO funnels, `UfoVisServer` harness (Studio only) |

## ProcessReceipt flow

`MPS.ProcessReceipt = F.processReceipt` (UfoServer.luau L1374-1389).

```mermaid
sequenceDiagram
    participant R as Roblox
    participant Q as processReceipt
    participant C as receiptCore
    participant D as Profile in memory
    participant DS as DataStore
    R->>Q: receipt PlayerId, PurchaseId, ProductId
    Q->>Q: wait while receiptBusy for this player, max 30 s
    alt still busy after 30 s
        Q-->>R: NotProcessedYet
    end
    Q->>C: run under pcall
    C->>D: player online and profile loaded?
    alt no profile
        C-->>R: NotProcessedYet
    else PurchaseId already in Receipts
        C->>DS: save
        C-->>R: PurchaseGranted - no second effect
    else paid random and PolicyService not answered yet
        C-->>R: NotProcessedYet - nothing consumed
    else gift product
        C->>C: target from open prompt, else saved GiftIntent
        C->>C: giveGift - fails changes nothing
    else normal product
        C->>D: grantProduct by Kind, or productRefused with cash refund
    end
    C->>D: Receipts add PurchaseId, ReceiptList trim to 200
    C->>DS: save
    alt save failed
        C-->>R: NotProcessedYet - grant and receipt stay in memory
        Note over R,C: Roblox retries, hits the already-in-Receipts branch, saves, Granted once
    else saved
        C->>C: receiptSaved - clear gift intent, run afterReceipt
        C-->>R: PurchaseGranted
    end
```

### Idempotency and ledger

- **Ledger:** `d.Receipts` is a set of PurchaseIds and `d.ReceiptList` the FIFO order. The newest `C.RECEIPT_KEEP = 200` are kept (was 50; about 16 KB at most). Both survive an admin reset.
- **Never roll back** (review 2026-10-20, f0b292d): a whole-profile rollback could erase a concurrent receipt's grant. A failed save keeps the grant + receipt in memory and returns NotProcessedYet; the retry grants nothing twice.
- **Serialised per player** (`receiptBusy`), so two receipts for the same player never interleave.
- **Unknown products are never granted** (selftest row, L1985). A product that can't be given after payment (e.g. second Starter Pack) gets minutes of the player's own income instead, because UFO for Eggs has no Gems (`F.productRefused`).
- **Before the prompt:** `H.Robux` refuses Id 0 items ("Coming soon!"), owned passes, paid random items for restricted players, and egg products while egg storage is full.
- **Game passes:** `PromptGamePassPurchaseFinished` is not trusted (exploits can fire it); the server asks `UserOwnsGamePassAsync` up to 3 times. Join-time pass checks also retry 3 times (c1a7330).

> [!warning] Known low-risk leftovers (HANDOFF 2026-10-21)
> - `afterReceipt` doesn't run if the player leaves while a receipt is unsaved.
> - Random receipts wait until rejoin if PolicyService never answers.
> - `UfoPetWalk.luau` and `UfoShopServer.luau` lack `--!strict`.

## PolicyService

- On join `noRandom[p] = true` (fail closed) and `policyKnown[p] = nil`. `F.joinRobux` calls `GetPolicyInfoForPlayerAsync`; only `ArePaidRandomItemsRestricted == false` turns paid random on (UfoServer.luau L1538-1541).
- Items marked `Random = true`: Luck2x pass + gift, BoostLuck15, ServerLuck, Spins3, Spins9, EventEgg. They are hidden or refused for restricted players, and packs swap `RandomReward` for `NoRandomReward`.
- Paid random items show their odds in the Shop (owner rule: "Paid random items need PolicyService checks and shown odds").

## Remote validation and rate limits

```mermaid
flowchart TD
    A["Act.OnServerEvent p, kind, args"] --> B{"kind is a string with a handler?"}
    B -- "no" --> B1["drop + analytics UnknownAct with client build - never a ban"]
    B -- "yes" --> C{"PROMPT_ONLY kind?"}
    C -- "yes" --> C1["drop quietly"]
    C -- "no" --> D{"more than 60 acts this second?"}
    D -- "yes" --> D1["drop, no points"]
    D -- "no" --> E{"profile loaded?"}
    E -- "no" --> E1["drop"]
    E -- "yes" --> F{"per-kind cooldown passed?"}
    F -- "no" --> F1["drop"]
    F -- "yes" --> G["pcall handler - validates type, range, NaN, ownership; refusal = Toast"]
```

Default cooldown 0.2 s (`F.cooldown`, UfoServer.luau L87, L1694). Core values set at L1669; plug-ins add their own:

| Act | Cooldown (s) | Source |
|---|---|---|
| ClaimDaily | 1 | UfoServer L1669 |
| Robux / Gift | 0.5 | UfoServer L1669 |
| Tut (was 0) / Admin | 0.3 | UfoServer L1669 |
| Opened | 0.2 | UfoServer L1669 |
| Setting | 0.1 | UfoServer L1669 |
| PlaceEgg | 0.6 | `C` L1708 |
| Fuse / Wheel spin | 1 | `C.FUSE`, `C.WHEEL` |
| Launch | 1.0 | `LAUNCH_COOLDOWN`, `C` L861 |

Run-kind cooldowns (Board, StopTiming, Resync) live in `UfoRunServer.luau` - exact values **UNVERIFIED** here.

Other remotes: `EscapeState` (unreliable, only accepted in Escaping, max 20 per s, wrong size dropped), `Snap` and `Ghosts` are server-to-client only. There are **no RemoteFunctions** in the template pattern (Security Review 2026-10-10 "clean" list).

## Anti-cheat

> [!example] Owner rule: ban only for the impossible
> Auto-ban is only for things the real client can **never** send. Timing, rate, distance and bad values are just **refused**, because lag and client bugs cause those (UfoServer.luau L900-902).

- `F.cheat(p, pts, why)`: points per player; **10 points = 7-day ban** via `Players:BanAsync` (universe-wide, alts included), recorded in `Bans_v1`. Admins are never banned. In Studio it only records (`WouldBan` attribute).
- Since 2026-10-18 (H2) the **only** Act path to a ban is **repeated admin abuse**: 3 non-admin admin commands within 600 s (`C.ADMIN_ABUSE`). Unknown kinds are dropped and logged because an old client after a publish can still send them.
- **Run cheats** (speed, teleport, corridor) fail the run as "Invalid", never ban. Packet limits in `C.FLIGHT.VALIDATION`. The guardian catch is **swept** against the player's real previous server sample, so lag can't tunnel past it (H1, d460077).
- **Money guard:** `F.add` / `F.spend` refuse NaN and infinity (L7). Collection capped at 200 animals; non-run egg grants respect the pending cap (L8).
- **Escape speed budget:** no per-packet slack; min escape time `returnDist / (vmax x 1.25)` (8a0c7f3).
- **Pay-to-win guard:** Lune test `no_pay_to_escape` - nothing sold touches flight, guardians, escape, zones or the meter.
- **Trade** (OFF) has a replay guard by time (L9, 3ad0c0e).

## Admin locks

1. **Lock 1:** `C.IsAdmin(userId)`. The replicated `UfoConfig` ships **empty** `C.Admins`; the server fills its own copy once from `ServerScriptService.UfoAdmins` (server-only module), then freezes it. Missing module = no admins (fail closed). Clients never see the ids (L14, 2026-10-18).
2. **Lock 2:** `SERVER_ADMINS` table inside `UfoServer.luau`.
3. `isAdmin(p)` needs **both**. Admin subs: `shout` (text filtered), `coins`, `gems`, `give`, `reset` (soft: archives first). Admin abuse by a non-admin counts strikes (above).

## Studio-only surfaces

- `ServerStorage.UfoTest` (selftest + test commands) and `UfoVisServer` / `UfoVisClient` harness verbs are Studio-gated (HANDOFF 2026-10-21).
- `local\prepublish_check.luau` (report only) checks studio-only instances, admin ids server-only, `HttpEnabled`, BindToClose order, product ids / handlers before publishing (d7156f5).
- `Install.luau` turns `HttpEnabled` on only during the install, then off.
- Notifications use an experience secret read only on the server; no key is stored in code or in this vault.

## Review history

| Date | Review | Main fixes |
|---|---|---|
| 2026-10-10 | Security Review 2026-10-10 (Egg VS Egg) | template receipts, trade, session lock - the base this game inherited |
| 2026-10-17 | Security Review 2026-10-17 overhaul | Mystery eggs replicate shell attrs only (646ef71) |
| 2026-10-18 | security review round 1 (d460077) | swept catch, Act ban policy, money guard, caps, soft reset |
| 2026-10-18 | round 2 (42a56c1, 3ad0c0e, 20e5753) | save size + schema gates, BindToClose order, trade replay guard, invite inbox cap, State-driven countdowns |
| 2026-10-19 | AUDITFIX (769ae18) | gift intent, trade commit, placement restore, oversize leave save |
| 2026-10-20 | review fixes (f0b292d) | receipts never roll back, per-player receipt lock, Random waits for policy |

Also see Code Review Full 2026-10-18, Monetization QA 2026-10-18, Shop Finish Audit 2026-10-18 and Security asset 6738245247 (asset scan).

## See also
[[UFO Save Schema]] · Product IDs · [[Swoozy Template Architecture]] · [[Bug and Fix Encyclopedia]] · [[Tools and Scripts]] · [[Owner Rulings Index]] · [[Agent Team and Loop Workflow]]
