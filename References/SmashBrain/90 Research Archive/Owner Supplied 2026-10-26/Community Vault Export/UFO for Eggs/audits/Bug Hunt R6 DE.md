> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 6
area: D + E (plots, pets, hatch, events, rewards, shop, social)
seat: hunter (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R6, areas D and E (hunter, READ-ONLY)

Read first: [[02 COMMON RULES]], [[32 BUG HUNTER]], R1-R5 Verified (the R1-R5 Verified.md named in the order does not exist as one file; I read the five `Bug Hunt R<n> Verified.md` files and R5 DE). Tree = `.tools\UFOForEggs` HEAD `22a7322` (uncommitted: AGENT_BRIEF.md, STATUS.md, UfoRun.luau, area A; not read).
**Labels:** every verdict is a **code trace** (file:line). No Studio lock, no Lune, no check.ps1 run, nothing edited.

**Result: 0 HIGH, 0 MED, 2 LOW.** Both re-checks come out clean: in the 1 s window the egg cannot be re-placed, sold or hatched twice.

## 1. Re-check of 22a7322 (delayed egg destroy, `P.dropModel(p, id, true)`)

Server code: `UfoPlotServer.luau:927-936` (the egg leaves `animalModels` at once, prompts off, attr `Hatched`, `task.delay(1, destroy)`), called at :1436 after the Fx.

| question | verdict | evidence |
|---|---|---|
| Hatched twice in the window? | **No.** | `P.hatch` has no yield (:1372-1445). It sets `d.Growing[id] = nil` (:1406) before it does anything else with the egg. A second `ClaimEgg(id)` finds no record: `if not g then return 0` (:1378-1379). CLAIM ALL and the 1 s `autoHatch` iterate `d.Growing`, so the lingering model is invisible to them. The model is only a picture. |
| Re-placed? | **No.** | The egg is not in `d.PendingEggs` (removed at place, :1305). `H.PlaceEgg`/`P.place` need `d.PendingEggs[eggId]` (:1256). A same-id egg can't come back either: `F.addPendingEgg` refuses ids in `d.ClaimedEggs`, `d.Growing`, or `a.Egg == eggId` on any animal (:1031-1036), and `P.claimEgg` (:1305) marked the id. The tutorial egg is the one fixed id and is claimed once (:1817). |
| Spot or slot blocked by the lingering model? | **No.** | `P.validSpot` (:1117-1129) and `P.autoSpot` (:1132-1160) read `d.Growing` / `d.Animals` records, never `Runtime.Animals`. `P.floorY` / `P.floorAt` exclude the whole `Animals` folder from the ray (:798, :808). |
| Sold? | **No.** | `P.sell` only takes ids found in `d.Animals` (:1741-1745). The egg id is never an animal id (the animal id is a fresh `GenerateGUID`, :1407), and the egg model has no `AnimalId` attr, so the tap-to-sell path can't pick it. |
| Two models with one name (R3-D2 class)? | **No new case.** | `placeModel` only destroys `list[id]` (:875-876). The lingering egg is out of `list`, but no code can place a second egg with that id (row 2). `makeCopy` also filters on `OwnerUserId` (UfoHatch.luau:489-491). |
| Leave / plot reset / rebirth inside the window | **Clean (cosmetic at most).** | `clearModels` (:772-775) no longer sees the egg, but the delay destroys it anyway (the closure holds `m`; `if m.Parent` guards a double destroy). It can hang about 1 s at a pen that was just cleared or handed over; the new owner's client treats it as non-mine and drops it on the attr. |
| Table keyed by Player / leak | **None added.** | No new table, no new `:Connect` on the server. |

## 2. Re-check of 97606ba (other clients drop Hatched eggs, my copy takes over)

Client code: `UfoPlot.luau:616-622` (tagEgg's `Hatched` listener), `:137` (placement scan), `UfoHatch.luau:480-503` (`makeCopy`).

| item | verdict | evidence |
|---|---|---|
| Other clients drop a Hatched egg | **Holds.** | `GetAttributeChangedSignal("Hatched")` -> not `mine` -> `untag()` then `pcall(m:Destroy)`. The tag, arrow, spark and `eggTags` entry are cleared by `untag` (:605-614). The connection is in `cons`, which `untag` disconnects, so it can't leak. `mine` is read from `OwnerUserId` at tag time, and the server sets that attr before `m.Parent` (UfoPlotServer.luau:873-874). |
| My own egg | **Holds.** | Skipped by the listener. `makeCopy` clones it, then destroys it; `Destroying` runs `untag` (spark counter, arrow, tag all freed). If `makeCopy` returns nil (clone failed, egg not streamed in), my egg stays 1 s and the server destroys it. No stuck state. |
| CLAIM ALL with several eggs | **Holds.** | Each Fx carries its own egg id; `makeCopy` matches on name + owner, so each copy takes its own egg. |
| Placement scan skips Hatched | **Holds.** | :137 adds `Hatched ~= true`, so the ghost can't collide with a dying egg. Other client scans of `Runtime.Animals`: `UfoPetWalk.luau:579` and `UfoVisClient.luau:115` already skip `Growing`, `UfoAlive.luau:565` skips eggs. |
| The copy | **Holds.** | Parented to `workspace`, not `Runtime.Animals`, so no scan re-tags it. It keeps the cloned `Growing`/`Hatched` attrs; nothing reads them there. |

| id | sev | file:line | exact trigger | what goes wrong | conf | fix (owner) |
|---|---|---|---|---|---|---|
| R6-DE-1 | LOW (perf, budget) | `UfoPlotServer.luau:1372-1445` (the tail `F.push(p); P.saveSoon(p)` runs when `n == 0`), reached from `P.autoHatch` (:960-966) via `P.growTick` every `INCOME_PERIOD` = 1 s (:53, :2340) | A player at `C.ANIMALS.CAP` (200 pets) has a ready egg that is NOT auto-sold (a Golden / Big egg, or AutoSell off). It stays Growing until they sell something. Since 22a7322 (DE-2) and before it (break), the refused egg falls through the loop with `n = 0`. | Every second `P.hatch` is called, nothing hatches, and it still calls `F.push` (a full State view with 200 animals through `F.view`, bounded only by `PUSH_MIN_GAP`) and `P.saveSoon` (one DataStore write per `SAVE_THROTTLE` = 6 s, unchanged data). This breaks the "State is change-driven" rule (M6) and eats the write budget for as long as the player sits at the cap, for example idle or AFK. The toast is throttled (30 s); the push and save are not. | 85 % (code certain; cost not measured) | `UfoPlotServer.luau`: before the tail, `if n == 0 and #autoSell == 0 then return 0 end`. Optional: have `P.autoHatch` skip a player whose last attempt hatched nothing until `d.Animals` or the cap changes. Selftest: at the cap with one kept ready egg, stub `F.push` / `P.saveSoon`, call `P.hatch` twice, expect 0 calls. |
| R6-DE-2 | LOW (cosmetic, 1 s) | `UfoPlot.luau:616-622` and `:775` (`tagAnimal` -> `tagEgg`) | Another player's client streams in or joins while an egg is inside its 1 s window (the attr is already `true`, so the changed-signal never fires). A hitch of 1 s or more on any client has the same effect: the Fx handler runs after the data, and for the owner `makeCopy` finds no egg (burst only, as before R5). | A non-owner sees the egg with a "Ready!" tag and wobble for up to 1 s next to the new pet, until the server destroy lands. The owner under a long hitch loses the crack copy for that hatch. No state is lost. | 60 % (timing of the replication stream not observed) | `UfoPlot.luau` `tagEgg`: right after the cons, `if m:GetAttribute("Hatched") == true and not mine then untag(); pcall(function() m:Destroy() end) end`. Owner case: accept, or make `P.crack` fall back to a plain slot burst (already the behaviour). |

## 3. Hard checks, areas D and E (only what changed since R5, plus what I opened)

1. `:Connect`: the new `Hatched` listener is in `cons` and cleaned. No new server connections.
2. Remote handlers: `H.ClaimEgg` (:1445-1448) checks type and length, cooldown 0.3 s; `H.SellAnimals`, `H.PlaceEgg` validate type, range and rate. The rewards handlers (`ClaimDaily`, `ClaimGift`, `ClaimLevel`, :152-195 in UfoRewardsServer) check type and refuse before marking when an egg won't fit (R3-E1 holds).
3. Yields: `P.hatch` and `P.sell` have none; the 1 s delay in `dropModel` touches only the egg model and checks `m.Parent`.
4. Player-keyed tables: `P.fullAt`, `P.overAt`, `P.autoAt`, `P.hatchArm`, `P.lastPlaceAt`, `P.hatchWant`, `P.idxLast` are weak-keyed; the rest are cleared in the `onLeaveFns` block (:2359-2366); `animalModels` is cleared by `P.release` -> `clearModels` (:713-719). `P.thumbs` is keyed by userId, one string per player seen, bounded by a server's players; not a bug.
5. Shown numbers: the hatch Fx and the DE-2 auto-sold decision both come from the server; `AutoSold` is the server's answer.
6. State exits: a failed `makeCopy` has the 6 s failsafe (UfoHatch.luau:513-515) and the server destroy; no stuck state.
7. `FindFirstChild`: `makeCopy` nil-checks `rt`, `folder`, `src`, the clone.

## 4. Other spots opened

| spot | verdict |
|---|---|
| DE-2 `continue` (UfoPlotServer.luau:1397-1405) | Holds: later auto-sold eggs still hatch at the cap; the `cnt -= #autoSell` term is right because the sold records stay in `d.Animals` until :1440. Only R6-DE-1 above is the side effect. |
| `F.productKinds.ClaimGifts` (UfoRewardsServer.luau:222-238) marks a gift taken before `F.give`. Gifts 4, 11, 12 are eggs | Not a bug: the tx is `"IAP"`, so the egg id is `iap-...` and `F.addPendingEgg` skips the storage cap (UfoPlotServer.luau:1037-1043, :2021); `F.give` can't return `""` for a paid egg. |
| `UfoTradeServer.luau` | Out of scope: `C.Features.Trade = false` (UfoConfig.luau:447) and it trades `d.Items`, not pets. Not read for bugs beyond the double-execute lock (`tr.busy`, :299-300), which holds. |
| Studio check still open for the lock holder | Both fixes are UNVERIFIED in Studio. On the client, run `workspace.ChildAdded:Connect(function(c) if c.Name == "UfoHatchEgg" then print("COPY", #c:GetDescendants()) end end)`, hatch 1 egg, then CLAIM ALL with 3 ready eggs: expect one COPY per hatch and no leftover egg on a second client. |

## 5. Fix table by file ownership

| group | files | rows |
|---|---|---|
| Plot server | `UfoPlotServer.luau` (+ a test hunk in `UfoPlotTests.luau`) | R6-DE-1 (early return when nothing hatched) |
| Plot client | `UfoPlot.luau` | R6-DE-2 (late-arriving Hatched egg dropped at tag time) |
