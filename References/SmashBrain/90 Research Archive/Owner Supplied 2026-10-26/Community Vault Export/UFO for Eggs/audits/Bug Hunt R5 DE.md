> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
round: 5
area: D + E (plots, pets, hatch, events, rewards, shop)
seat: hunter (READ-ONLY)
updated: 2026-10-23
---
# Bug Hunt R5, areas D and E (hunter, READ-ONLY)

Read first: [[02 COMMON RULES]], [[32 BUG HUNTER]], R1-R4 Verified. Tree = `.tools\UFOForEggs` HEAD `ed2ada5` (uncommitted: UfoRun.luau, area A, not read).
**Labels:** every verdict is a **code trace** (file:line). No Studio lock, no Lune, no check.ps1, nothing edited.

**Result: 0 HIGH, 1 MED, 1 LOW.** The lead's suspect (07a1373 owner check) is **cleared**; the real cause of "no egg copy, only the burst" is a replication race that predates 07a1373.

## 1. Priority lead: the egg-cracking copy never appears

### The owner check (R3-D2, `UfoHatch.luau:485-492`) is correct

| check | server side | client side | match |
|---|---|---|---|
| attribute name | `m:SetAttribute("OwnerUserId", p.UserId)` `UfoPlotServer.luau:873` (after the attrs loop :872, before `m.Parent` :874) | `m:GetAttribute("OwnerUserId") == LocalPlayer.UserId` `UfoHatch.luau:490` | same name, both numbers |
| model name | `m.Name = id` `UfoPlotServer.luau:846`; egg id = the `d.Growing` key (`P.spawnEgg` -> `P.placeModel(p, eggId, ...)` :910) | `m.Name == eggId`; eggId = Fx arg 2 = the same `d.Growing` key (`UfoPlotServer.luau:1421`) | same string |
| folder | `P.animalsFolder()` = `workspace.Runtime.Animals` (:765-770) | `workspace.Runtime.Animals` (:483-484) | same |
| other writers | nothing on the client reparents or renames Runtime.Animals children (grep `.Parent =` in UfoPlot / UfoHatch / UfoAlive / UfoEggLook) | | |

The old line (`folder:FindFirstChild(eggId)`) would fail in exactly the same way, so reverting 07a1373 would NOT bring the copy back.

### The real bug

| id | sev | file:line | exact trigger | what goes wrong | conf | fix (file owner) |
|---|---|---|---|---|---|---|
| R5-DE-1 | MED (visible wrong state, every hatch) | `UfoPlotServer.luau:1421-1423` (`FxR:FireClient(p, "Hatch", id, ...)` then **`P.dropModel(p, id)` in the same frame**); `UfoHatch.luau:480-503` (`makeCopy` looks the egg up when the Fx handler runs) | Any hatch: CLAIM ALL, tap one ready egg, or the auto-hatch in `growTick` (:955). | The place runs **Deferred** signals (evidence: R1 Studio Console logged "Exponential deferred event growth", `Bug Hunt R1 Integration.md:37`; no code sets `SignalBehavior`). The Fx and the egg's Destroy leave the server in the same frame, so they reach the client in the same replication batch. The Destroy (a property/tree change) is applied at once; the `OnClientEvent` handler (`UfoPlot.luau:257-262` -> `P.crack` -> `makeCopy`) only runs at the next invocation point, **after** the egg is already gone from `Runtime.Animals`. `src = nil`, so `copy = nil`, `rig = nil`: no wobble, no cracks, no crack line, no inner light (`UfoHatch.luau:350, 381, 390`). `box` falls back to the slot part (:357-360), so only the sparkle/shard burst plays. The comment at :478 ("the real egg is about to go") shows the code assumed Immediate signals. | 85 % (logic certain under Deferred; Deferred mode inferred from the R1 console line) | **Server, `UfoPlotServer.luau` (plot server seat):** at :1423, instead of `P.dropModel(p, id)`, detach and destroy late: `local list = P.animalModels[p]; local em = list and list[id]; if em then list[id] = nil; em:SetAttribute("Hatched", true); task.delay(1, function() em:Destroy() end) end`. (`clearModels` / `renderAll` no longer see it, so nothing double-frees; the 1 s destroy runs anyway.) **Client, `UfoHatch.luau` (plot client seat):** in `makeCopy` after the clone (:499), hide the source: `for _, x in src:GetDescendants() do if x:IsA("BasePart") then x.LocalTransparencyModifier = 1 end end` and disable its `BillboardGui`s, so the egg doesn't show twice for that 1 s. The egg-motion loop must skip `Hatched` eggs (else it bounces the hidden source). |

**How to verify (lock holder):** command bar `print(workspace.SignalBehavior)` (expect Deferred or Default). In Play, client command bar before a hatch: `workspace.ChildAdded:Connect(function(c) if c.Name == "UfoHatchEgg" then print("COPY", #c:GetDescendants()) end end)`. Today: no print. After the fix: one print per hatch, and the wobble + 3 crack lines show on a full event. Check any selftest that expects the egg model gone right after `P.hatch` (a check on `P.animalModels[p][id] == nil` still passes; a check on `Runtime.Animals:FindFirstChild(id) == nil` needs a 1 s wait).

## 2. Re-check of 0b82da5 (CLAIM ALL auto-sell, R4-D1)

| item | verdict | evidence |
|---|---|---|
| auto-sold hatch never takes a pen slot | **Holds.** | `autoSold` is now decided (:1400-1402) before `d.Active[aid]` (:1405 `if not autoSold and ...`). `P.sell` (:1733-1752) removes the sold ids from `Animals` + `Active`, so no kept pet is pushed out. No yield inside `P.hatch`. |
| no "resting in Pets" note for a sold pet, kept pet gets one only when really inactive | **Holds.** | :1408 `d.Active[aid] ~= true and not autoSold`. |
| `cnt -= #autoSell` | **Holds** (the sold records are still in `d.Animals` until :1427, so subtracting them is right; it can't go negative because each entry is also counted in `cnt`). | :1384 |
| Fx `Active` / `AutoSold` | **Holds.** | :1421-1422: `Active = P.isActive(d, aid)` is false for a sold pet, `AutoSold` from the server. |
| selftest R4-D1 | **Holds** (restores `P.activeMax` at :2731). Not run by me. | :2712-2729 |

| id | sev | file:line | exact trigger | what goes wrong | conf | fix |
|---|---|---|---|---|---|---|
| R5-DE-2 | LOW | `UfoPlotServer.luau:1382-1388` (cap check) vs :1400-1402 (`autoSold` decided after it) | Collection at `C.ANIMALS.CAP` (200) with AutoSell on for Common. A Normal Common egg is ready. CLAIM ALL or the auto-hatch. | The cap check runs before `autoSold` is known, so an egg that would be sold at once is refused: "Pets full! Sell some." and it stays Growing (and blocks the CLAIM ALL loop for every egg after it, `break`). The result is fully known from the egg record (`P.core(g)` copies Species/Rarity/Mutation/Size; `rollPet` only adds weight/gender), so the server could decide first. Player can sell by hand, so no loss. | 90 % | `UfoPlotServer.luau`: compute `keep`/`autoSold` from `g` before the cap check and skip the cap when `autoSold`. |

## 3. ed2ada5 (newest client, area E) spot check

| item | verdict | evidence |
|---|---|---|
| `U.eggFull` / `U.eggRefused` (R4-DE-2) | **Holds.** Same cap as the server: client counts `U.S.Pending` (one entry per `d.PendingEggs`, `UfoPlotServer.luau:2600-2606`), server `F.eggStorageFull` counts `d.PendingEggs` (:1012-1015), same `C.RUN.PENDING_EGG_CAP`. Owned-skin fallback egg matches the server's `got == ""` rollback path. | `UfoUI.luau:1641-1656`, `UfoSocial.luau:397`, `UfoHud.luau:1119` |
| OfflineCash zeroed in `collectOffline` + 1 s poll | **Holds.** Zeroed before the Act, so the poll can't reopen "Hey!" with stale cash; a refused Act gets the real value back at the next State push. | `UfoPlot.luau:1121-1123, 1268-1275` |
| dim ignores NOCLOSE | **Holds.** | `UfoUIWindow.luau:371` |
| code text kept on Redeem | **Holds.** | `UfoSocial.luau:151, 214` |

## 4. Hard checks (only what changed since R4)

1. Connections: new 1 s poll (`UfoPlot.luau:1268`) session-long on purpose. No new server connections.
2-4. No new remote handlers or Player-keyed tables in 0b82da5 / ed2ada5 for D/E.
5. Shown numbers: the hatch event shows the right animal; only the egg animation is missing (R5-DE-1).
6. State exits: R5-DE-1 has none stuck (fallback box + 6 s failsafe, `UfoHatch.luau:460`).
7. FindFirstChild: `makeCopy` nil-checks every step.

## 5. Fix table by file ownership

| group | files | rows |
|---|---|---|
| Plot server | `UfoPlotServer.luau` | R5-DE-1 server half (late egg destroy), R5-DE-2 (auto-sell before the cap) |
| Plot client | `UfoHatch.luau` | R5-DE-1 client half (hide the source after the clone, motion loop skips `Hatched`) |
