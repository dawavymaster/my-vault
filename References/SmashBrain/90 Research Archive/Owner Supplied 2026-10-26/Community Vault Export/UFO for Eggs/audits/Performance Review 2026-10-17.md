> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Performance Review 2026-10-17 (map V8, 815f34b..9c95ada)

Seat: performance reviewer, read-only (no Studio, no edits). Every number below is **ESTIMATE** unless marked otherwise. Nothing here was measured; the measurement plan at the end turns them into VERIFIED numbers.

Budgets used: master prompt Part 24 (30+ FPS low-end phone, <= 800 draw calls, <= 650k tris, < ~1.3 GB client memory; Safe Area <= 4,000 parts, plot <= 700, strip <= 250 parts per 250-stud tile, UFO <= 60, guardian <= 40, animal <= 25).

## 1. Verdict

- **Mid / high phones and PC: ship-safe (ESTIMATE 45-60 FPS in the hub, memory ~500-800 MB).**
- **Low-end phones (2-3 GB Android, iPhone 8 / SE2 class): NOT ship-safe yet (ESTIMATE 25-35 FPS in the hub at Auto quality).** Not memory - the risk is GPU fill rate from a transparent layer over almost every pixel, plus the whole 10,750-stud strip resident with StreamingEnabled OFF.
- Network and server loops are fine (see 5).

## 2. How the checker is made today (`UfoWorldBuilder.luau`)

- `H.checker(p, faces, transp, tile)` (line ~85): **one `Texture` instance per face**, `Texture = rbxassetid://134161170868987`, `StudsPerTileU/V` = 16 (8-stud cells) or 8 (4-stud cells), `Transparency` 0.75 (tops) / 0.8 (sides, sand, props). Tops get world-aligned `OffsetStudsU/V` so seams keep the phase.
- `H.checkerAll(World)` (line ~1290): walks every `Part` (Block, Plastic, Transparency < 0.5) and adds a Texture on Top + 4 sides when both face sides >= 3 studs; Bottom only for "overhang" names (`H.UNDER`). **No check for faces touching other parts, buried in the ground, or facing outside the playable area.** V8 build attr `CheckerFaces` = 10,944 added + the floor/sand ones from `H.P(... "Checker"/"Sand")` ~= 12.5K.
- Every Plastic part also has the owner's `Studs` MaterialVariant (free: material instancing, no extra instance).

## 3. Cost of ~12.5K Textures (ESTIMATE)

| Cost | Estimate | Why |
|---|---|---|
| GPU texture memory | ~1 MB | one shared image, deduplicated |
| Instance memory (client + server) | ~15-30 MB | ~1-2 KB per Texture instance + its property block; > 55 % of all map instances are Textures |
| Geometry | ~12.5K extra quads (~25K tris), ~2-4 MB | small vs the 650k-tri budget |
| Join / place size | +~2 MB serialized, longer join on 4G | every client downloads all of them (StreamingEnabled OFF) |
| **Fill rate (the real problem)** | **+25-40 % fragment cost on floor-heavy views** | every Texture is alpha-blended (Transparency 0.75/0.8) and drawn in the transparent pass, so floors / walls / props draw each covered pixel twice; on a phone the floor + walls cover ~60-80 % of the screen |
| Draw calls | +50-300 | Textures do not merge into the opaque static clusters as cheaply as parts; batched by texture but sorted with other transparent geometry |

Memory is inside budget. Fill rate + transparent sorting is what drops low-end phones under 30 FPS.

## 4. Best way to keep the checker look cheaply

**Bake the checker into the owner's stud material: 2 MaterialVariants, not one per colour.**
- `MaterialVariant.ColorMap` is multiplied by `Part.Color`, so ONE variant covers every colour family. Need only:
  - `StudsCheck16` - owner's Studs ColorMap (10509831729) with the 8-stud checker baked in at the V8 floor contrast (dark cells = the look of the 0.75 overlay), `StudsPerTile = 16`, owner's NormalMap 10509831753.
  - `StudsCheck8` - same at the 0.8 wall/prop contrast, `StudsPerTile = 8` (4-stud cells).
  - (optional `StudsCheck16W` at 0.8 if wall vs floor contrast must differ at 16-stud tiles.)
- Result: **-12.5K instances, zero transparent layer, zero extra draw calls**, same look. The checker becomes part of the opaque material, so the stud pattern and checker can never drift or z-fight.
- Owner rule: the builder never creates or edits MaterialVariants (2026-10-16). So the **owner** makes the 2 variants (ColorMap image we can generate with Pillow from the two owner images, owner uploads + creates the variants in MaterialService, ~5 min). The builder then just sets `p.MaterialVariant = "StudsCheck16"/"StudsCheck8"` instead of calling `H.checker`.
- Caveat to accept or design around: a MaterialVariant's UVs are per part face, not world-aligned, so seams between floor parts may break the checker phase. Fix in the builder: snap floor part sizes to multiples of 16 and their min corners to a 16-stud grid (the world-aligned offsets that `H.checker` does today then happen for free). Small props with odd sizes will show a different phase per part - already true today on sides.
- A/B: build one zone (e.g. Farm) both ways, owner judges screenshots side by side before the full swap.

Fallback if the owner says no to new variants: keep Textures, but cull (fix 2) + stream (fix 3).

## 5. Other systems (read from code)

- **72-animal walk loop** (`UfoPlot.luau`, the `task.spawn` loop ~line 895, `stepWalk` ~763, `poseWalker` ~748): one shared 20 Hz loop, culled at `WALK.CULL` = 120 studs, one `workspace:BulkMoveTo(..., FireCFrameChanged)` per animal - good design. Cost: animals <= 43 parts, ~25 avg; within 120 studs of a player ~12-36 animals -> ~300-900 parts x 3-4 CFrame ops per tick = **~0.3-0.8 ms per tick on a low-end phone, ~1-2 % frame time** (ESTIMATE). Moving anchored parts takes them out of the static render clusters, so the render-side cost is similar again. Acceptable; cheap win in fix 5. Note `task.wait(1/20)` = 20 FPS motion (choppy look), not a perf problem.
- **Follow pets**: client clones, one per player, same loop - fine (6 extra walkers).
- **UfoRun / UfoEscape per frame**: zone bar `RenderStepped` (UfoRun ~574, cheap, jan-cleaned), ghosts `Heartbeat` only while connected (~1212), and a permanent `Heartbeat` writing `LocalTransparencyModifier` on every hidden part every frame (UfoRun ~1095) - small but forever; UfoHud cash count-up on `RenderStepped` (UfoHud ~267, only writes text on change) should be `Heartbeat`. UfoClient chevron guide `RenderStepped` (~474): one PivotTo + beam update, cheap. No `GetDescendants` in frame loops found.
- **Network**: `Snap` unreliable 15 Hz to the owner only (UfoGuardianServer), `Ghosts` one unreliable buffer at 10 Hz, 15 B per escaping player (UfoRunServer ~203), `EscapeState` 28 B client->server. **< 2 KB/s per client - fine.**
- **Server**: one guardian loop 15 Hz for all runs, one ghost loop - fine for 6 players.
- **Part counts**: V8 9,256-9,263 parts total, zones 6-8 = 537 / 523 / 547; UFO tier 6 <= 60, guardians 40-58 (Tigerfly 58 > the 40 budget, Lollibat 45, Splashneck 40). Animals 16-43 (> 25 budget for the high rarities, accepted earlier by rarity caps). Per 250-stud tile the strip is well under 250. The Safe Area is the dense zone; confirm it is <= 4,000 with plots populated.

## 6. Ranked fix list

| # | Fix | Where | Expected saving (ESTIMATE) |
|---|---|---|---|
| 1 | Baked checker MaterialVariants (`StudsCheck16`, `StudsCheck8`, owner-made) replace every checker Texture | `UfoWorldBuilder.luau`: `H.checker`, `H.bigChecker`, `H.P` "Checker"/"Sand" branches, `H.checkerAll` -> set MaterialVariant; floor sizes/positions snapped to 16 | -12.5K instances, -15-30 MB, **-25-40 % GPU fill on hub views (+8-12 FPS low-end)**, -2 MB join |
| 2 | (if 1 is refused, or for leftover Textures) cull hidden faces in `H.checkerAll`: skip a face if a thin box just outside it (`workspace:GetPartBoundsInBox`, 0.1 stud deep, 90 % of the face) is filled by another opaque part; skip faces fully below ground y; skip outward faces of `H.bounds` walls and terrace backs beyond the playable area; skip Bottom unless the part's bottom is > 3 studs above whatever is below it | `UfoWorldBuilder.luau` `H.checkerAll` (+ the `H.bounds` part names) | -30-45 % of Textures (~4-5.5K), ~-10-15 % fill |
| 3 | StreamingEnabled ON (plan below) | `UfoWorldBuilder.luau` line ~1386 + client nil-safety | hub-time map memory -35-50 % (zones 3-8 ~3.5K parts + their Textures not resident), faster join |
| 4 | Merge coplanar parts: strip floor tiles, wall runs and terrace steps of the same colour into the longest single parts (<= 2048 studs) | `UfoWorldBuilder.luau` `H.strip`, `H.bounds`, `H.safeArea` floor helpers | -10-20 % parts and the same share of Textures/faces |
| 5 | Walk loop LOD: tick animals > 50 studs at 10 Hz, skip animals behind the camera (dot(look, toAnimal) < -0.2 and > 20 studs), keep the pause/rest early-outs | `UfoPlot.luau` walk loop ~line 910 | -40-60 % of the loop (~0.3 ms/tick low-end) |
| 6 | Small always-on work: UfoRun hidden-char `Heartbeat` only while a hidden list exists (connect/disconnect), UfoHud money `RenderStepped` -> `Heartbeat`; `CastShadow = false` on far strip decor and on big checker props beyond the Safe Area | `UfoRun.luau` ~1095, `UfoHud.luau` ~267, `UfoWorldBuilder.luau` `H.deco` / zone props | ~0.1-0.3 ms/frame + shadow pass cost on High |

## 7. StreamingEnabled ON plan

Settings (Part 24.3): `ModelStreamingBehavior = Improved`, `StreamingIntegrityMode = PauseOutsideLoadedArea` (or `MinimumRadiusPause` - test both on the launch), `StreamingMinRadius = 128` (hub fits: plots + pads within ~230 studs of spawn -> use Persistent for those), `StreamingTargetRadius = 1024`.

ModelStreamingMode:
- `Persistent`: each `PlotBase` plot model (tagged, scanned by `UfoPlotServer P.scan`), launch pads, trainers, the leaderboards + podium, `Runtime.ParkedUFOs` - the client reads these at any time.
- `Atomic`: every animal model in `Runtime.Animals` (the walk rig breaks if half the parts arrive), egg models on slots, each UFO in `Runtime.UFOs`, the showcase plinth models.
- `Default` (streamed): each strip zone model under `World.Strip` and its decor; set `ModelLevelOfDetail = StreamingMesh` on each zone model so the far strip still shows as an imposter from the hub.
- Guardian: client clone from `UfoAssets` in ReplicatedStorage - not streamed, no change.

Landing: the real character stays in the hub (replica pattern), so the landing site is never loaded. In `UfoRunServer.luau R.resolve` right after `M.landing(...)` (~line 654) call `task.spawn(p.RequestStreamAroundAsync, p, landingPos, 4)` and `p:AddReplicationFocus(<invisible focus part moved with the replica>)`; remove the focus at Delivering / any terminal state (all 9 terminal paths in `F.transition`). Client `UfoRun.luau` launch/extract: wait <= 2 s for the zone floor (raycast hit) then fall back to the server ground height (`groundAt`), never error.

Code that must become nil-safe (client):
- `UfoClient.luau` `cached(name, fn)` (~line 149): cached plot children go stale when streamed out - re-check `.Parent` / `IsDescendantOf(workspace)` before use.
- `UfoPlot.luau` `addWalker` (~644) snapshots `GetDescendants` once - requires Atomic animals; `tagged` cleanup already listens to `Destroying` (streaming out = removal, fine). `P.slotPart` / `FindFirstChild("Pens", true)` already return nil safely.
- `UfoRun.luau` `workspace:WaitForChild("Runtime", 60)` ok; any `FindFirstChild` on strip zone parts during flight (landing glow, dirt FX at `groundAt`) must tolerate nil.
- `UfoTrain.luau` trainer `Adornee` billboards: trainers Persistent, or re-adorn on `ChildAdded`.
- Map-checker and selftests that read `World.Strip` on the client side.
- Server code is unaffected (server sees everything).

## 8. Studio measurement plan (integrator, lock holder)

Run each on a fresh Play, 1 player, plots populated (use the existing selftest / cheat hooks to fill 12 animals per plot on all 6 plots = 72), then repeat with **Test > Clients and Servers, 4 players** for the network rows. Record in `TUNING.md` under "Perf 2026-10-17".

1. **Render Stats** (Ctrl+Shift+F2): at spawn facing the plots, at the pads, facing down the strip from the start line, at Farm 450 landing, in escape with guardian. Write Draw calls, Triangles, and the scene/shadow/transparent pass numbers. Repeat with `Settings > Rendering > Quality Level 1` (Graphics 1 = low-end proxy).
2. **MicroProfiler** (Ctrl+F6, Ctrl+P to pause a frame): same 5 spots. Note frame time, `Render/Present`, `Perform/Scene/queryFrustumOrdered`, transparent pass width, `Heartbeat` script time. Add `debug.profilebegin("PetWalk")/profileend()` around the walk loop body temporarily (local copy only) to read its cost.
3. **Developer Console F9 > Memory**: `PlaceMemory`, `Instances`, `GraphicsTexture`, `GraphicsMeshParts`, `LuaHeap` at spawn, after 5 runs, after 10 min idle (LuaHeap must not grow).
4. **A/B for fix 1/2**: in a copy of the place, delete every `Texture` named `Checker` under `workspace.World` (command bar, EDIT, unsaved) and re-run steps 1-3. The delta = what the Textures cost. Then undo / discard.
5. **F9 > Network**: KB/s in/out per client during 4 simultaneous escapes (expect < 2 KB/s).
6. **Server**: F9 > Server Stats heartbeat with 4 concurrent runs (expect 60 Hz steady).
7. **Device emulator** iPhone 8 / low-end Android for layout only - its memory and FPS are not trustworthy; the owner measures on a real low-end phone (F9 on device) before ship: target 30+ FPS in hub and escape.

Mark every row VERIFIED (Studio, how) or UNVERIFIED (real phone pending).
