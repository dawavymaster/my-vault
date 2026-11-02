> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-24
seat: World/Map (V110)
---
# TAE Distances 2026-10-24 (owner order: even plots, no decor in front, smaller map)

Sources: OBS video `C:\Users\<user>\Videos\OBS\2026-10-23 20-15-06.mp4` (ffmpeg contact sheets at 1-2 fps, 26-40 s, 182-245 s, 259-271 s), owner refs `Reference Images\UFO for Eggs\owner_2026-10-24\` (TAE_halloween_world_hud, TAE_hub_view_small_map, OURS_plots_topdown_decor_in_front), `Reference Images\Throw an Egg\hd\6BC_0040`, `2J_0531`; earlier notes: `TAE OBS Analysis P1` row 9 (11 s walk), `TAE Micro S4` rows 26/31 (Speed 25 = WalkSpeed).
Frames: scratchpad `tae_dist\` (sheet_a..e, a_fine_27to35_2fps, halloween_pens_crop).

## How measured
- **Stud scale:** TAE floor = 1-stud bumps in a 4x4-stud two-tone checker (halloween frame: bump ~10 px, checker ~41-45 px next to the avatar, avatar ~34 px wide = ~4 studs). The checker period was read per screen row with a light/dark crossing scan, so pen widths are counted in 4-stud squares at the fence depth.
- **Walk time:** TAE Speed stat 25 = WalkSpeed 25 studs/s (TAE Micro S4 row 26). Timed from 2 fps frames (+-0.5 s).
- Ours: from `UfoConfig` C.WORLD + `UfoMath` (local tests print door -> pad) at WalkSpeed 22.4 (C.WALK.BASE, owner value).

## Table (studs; time at the game's own walk speed)
| Distance | TAE | Ours before (V108) | Ours now (V110) | Target |
|---|---|---|---|---|
| Plot (start pen) width | ~46 (11.6 checker squares at the fence, EST +-4) | 48 | 48 | ~46-48: keep |
| Gap between plots (start pens) | ~22, **even** (5.5 squares) | 54 / 30 / 30 / 54 (uneven: outer start pens pushed inward) | **40 / 40 / 40 / 40** | even; as close to 22 as the 80-wide max pen allows |
| Plot pitch | ~68 | 102 | 88 | max pen + 8 |
| Max pen | grows deeper (~100 deep walk, ~4 s inside the pen at 34.5-39 s) | 96 x 128 | 80 x 128 (14 slots fit easily) | - |
| Spawn / sand edge -> pen gate | ~3.5 s = ~85 (31.0 -> 34.5 s, past the stalls) | line -> gate 42 (1.9 s); spawn -> middle gate 36 | line -> gate 22 (1.0 s); spawn -> middle gate 16 | <= TAE |
| Stalls -> pens | ~2-3 s = ~50-75 | stall row z 11 -> gate z 70 = 59 | 39 | <= TAE |
| Throw zone -> pen (whole walk home) | ~7.5 s (27.0 -> 34.5) = ~190; P1 note "about 11 s" incl. walking inside the pen | pad -> gate P1 135 / P2 78 / P3 62 = 6.0 / 3.5 / 2.8 s | **P1 123 / P2 72 / P3 42 = 5.5 / 3.2 / 1.9 s** | <= TAE: met |
| Pen -> launch zone | same path reversed (~7.5 s) | as above | as above | met |
| Hub width | ~420-450 (EST: 6 pens x ~68 + corners; whole hub fits in one camera view) | 516 | **480** | <= ~450 later only if leaderboards move |
| Hub depth (line side to back wall) | pens start right behind the stall row, back wall right behind the pens | 206 | **186** | - |

## Findings
1. **Uneven plots = our bug, not a size thing.** `M.plotGateX` pushed the outer start pens 24 studs toward the lane mouth, so the visible pens stood 54 / 30 / 30 / 54 apart. TAE's are even. Fixed: every start pen centred (`C.WORLD.START_INNER = false`), all 5 now 40 apart.
2. **Decor in front of the plots** = the 4 hub groves (2 pines + a blue-purple rock pile each, ORDER 2026-10-23 W1) at x +-113 / +-230, z ~50. TAE keeps that band clear. Removed from the builder.
3. **TAE is not shorter to walk than ours by stopwatch** (its walk home is ~7.5 s at 25 studs/s); it FEELS small because everything (stalls, pens, portal) is in one view and the pens are tight. Our hub was 516 wide with 54-stud empty gaps. Now 480 x 186 and tight even pens; the walk pad -> any gate is <= 5.5 s.
4. Width floor: the 6 leaderboards (3 per corner, ~20 wide, beyond Fuse / Free Rewards at |x| 150) need |x| up to ~234, so the hub walls stop at 240. Going nearer TAE's ~420 needs the boards elsewhere (owner liked them there; not moved).
5. Run maths unchanged: lanes, pads (z 8, x 0 / +-30 / +-60), white Launch line z 28.2, safe gate 60, strip and guardian escape length untouched. No economy change.

## Not measured (UNVERIFIED)
- Exact TAE hub width (no straight wall-to-wall shot) and TAE start-pen depth (fence depth foreshortened).

## Studio verification (V110, 2026-10-24 19:45)
- Rebuilt with Install (WORLD) + builder: doors x -176 / -88 / 0 / 88 / 176 at z 50, start pens 40 apart, SafeArea.Decor empty, 13,308 parts. VERIFIED (Edit query + `Screenshots\V110_map_topdown.jpg`, `V110_map_eye_spawn.jpg`, `V110_map_eye_row.jpg`).
- Map checker (SafeArea root): 0 HIGH, 0 MED; LOW only = gate leaves 0.4 above ground (by design, swing gates), Fuse/leaderboard plinth short falls, front wall tops unreachable (by design). Overlap scan 0 hits.
- Fresh walk in Play (WalkSpeed 22.4, character_navigation): spawn -> Plot1 door **173 studs in 7.8 s**; Plot1 door -> Pad1 **122 studs** (5.4 s at 22.4; the nav run took 7.6 s with path stops). Middle plot: spawn -> door 16, door -> pad 42 (1.9 s). TAE throw zone -> pen ~7.5 s. VERIFIED.
- Selftest PASS 868 (fresh), console: selftest noise only. Saved, not published.
