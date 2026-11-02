---
title: MVP 330 celebration animations
tags: [mvp, animation, r6, cutscene]
date: 2026-10-25
status: offline-authored, not played in Studio
---

# MVP 330 celebration animations (5 variations)

Related: [Reference receipt](RECEIPT.md) · [MVP cutscene](../../../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) · [314 source](../../MVP%20314/source) · [checks](checks_330.json)

Owner request (2026-10-25): "improve the MVP cutscene animations, add like 5 variations." This folder covers the animation part only. The stage, VFX, background and cameras are a separate lane. Nothing here has been installed or played in Studio.

## Files

- `MVPClips330.lua`: the ModuleScript source. It drops in for `MVPClips310` and uses the same RosterMotion format: `tracks[id][joint] = {{t, rx, ry, rz, "l"}, ...}`, plus `Pos`, `length` and `events`.
  - `tracks/events/Meta.Flier/Heavy/Agile` alias V1/V2/V3, so the current `MVPStage310` runs unchanged.
  - New fields: `Variants = {"V1".."V5"}`, `Meta[id]`, and `pick(lastId, rng?)`, which returns a random id other than `lastId`. `rng` is an optional Roblox `Random`.
  - Parse-checked with StyLua (Luau syntax) and selene: 0 errors. It has not been run in Roblox.
- `source/`:
  - `specs330.py`: key poses, the contact ledger and events.
  - `mvp330_anim.py`: the solver, extended from 314.
  - `bake330.py`: bakes the clips, writes the Lua and checks, and renders the evidence.
  - `fk.py`: the 314 independent sampler, unchanged.
  - `dragcheck.py`: the swing-foot drag check.
  - `preview330.py` and `tune.py`: iteration helpers.
- `checks_330.json`: every check result, per variation.
- `evidence/`:
  - `solver Vn ... poses.png`: key poses from 3 views (profile, front, front-left);
  - `strip Vn ... front-left 0.1s.png` and `... profile 0.1s.png`: one frame every 0.1 s at normal timing;
  - `preview Vn ... 30fps.gif`: a real-time preview for a human viewer;
  - `reference/`: the reference sheets I made.

## Meta (clip seconds, 30 fps, length 4.6 s each)

| id | name | flavour | land | impact (hit-stop) | coil | release | hold | extra beats |
|---|---|---|---|---|---|---|---|---|
| V1 | Superhero landing | Flier | 0.55 | 0.55 | 1.74 | 2.00 | 3.40 | look 1.18 (head snaps to the lens), push 1.42, plant 1.82 |
| V2 | Ground-pound roar | Heavy | 0.55 | 0.55 | 1.52 | 1.98 | 3.40 | rise 1.18, stomp 1.94 (second impact accent) |
| V3 | Acrobat | Agile | 0.55 | 0.55 | 1.32 | 1.70 | 3.40 | look 1.20, salute 3.62 |
| V4 | Power-up | Power | 0.60 | nil (soft, no hit-stop) | 1.45 | 2.28 | 3.30 | clench 1.80, liftoff 2.45, hover 2.95 (0.78 studs up, slow bob) |
| V5 | Swagger walk-in | Walk | 0.50 (first plant) | nil | 1.85 | 2.22 | 3.00 | step2 0.95, step3 1.42, settle 1.80, nod 2.75 |

Stage notes for the VFX/stage lane:
- **Times are clip times.** The current stage holds the clip clock at `impact` for its hit-stop, so later scene times are clip time plus the hit-stop. With hit-stops of 0.08-0.12 s plus the 4.6 s clip, every variant ends by 4.72 s of scene time, inside the 5.6 s budget.
- **V4/V5 events.impact.** `events.V4.impact` and `events.V5.impact` hold the land time only so the old stage's code does not break. A new stage should read `Meta.impact` and skip the hit-stop and impact stack when it is nil.
- **Where the root ends up:**
  - V5 starts standing at the back of the podium top (Pos z = +2.5) and ends near z = +0.25;
  - V1 ends 0.7 studs forward (z = -0.7);
  - V4 hovers about 0.8 studs above the podium from 2.95 s.

  Shot framing and floor VFX need to allow for these offsets.
- **Hit-stop on the deepest pose.** V1, V2 and V3 arrive "cannonball" style: the legs are already tucked in the air, so contact is a stop, not a leg snap. The hit-stop at 0.55 freezes the deep landing pose.

## What each variation does

- **V1 (Flier).** The legs tuck in the air, then a three-point landing: right fist planted, left foot forward, right leg tucked under. The head stays bowed through the hold, then snaps to the lens (1.18-1.27). The body sinks, pushes off, and a short step brings the right foot under. A whip carries the fist to the sky, angled toward the camera side, with an overshoot and settle. The head comes down to the lens, the arm lowers by the side, and he ends in a fists-clenched ready stance. Compared with the 314 Flier, the stance is mirrored, the head acting and decision beat are new, the arrival is tucked and the ending is different.
- **V2 (Heavy).** A hammer fall, then a two-fist smash into a deep tucked crouch, two torso heaves and a hunched rise. The weight goes onto the left foot while the right knee lifts high and the wrists cross low (coil). The right foot **stomps** as the arms fling up and wide and the head throws back (roar), then he holds. The arms swing in and cross, chin down.
- **V3 (Agile).** A tucked front flip, arms wide at the inverted apex, into a square Spider perch: left hand planted between the feet, right arm flung out high. The head scans away, then finds the lens. He sinks, then pops up into a point at the lens with the other fist chambered; the back foot steps under after the point. He ends with a two-finger salute off the brow.
- **V4 (Power).** A slow descent and soft touchdown, already in a wide stance. Gather: fists pulled back, torso curled, head down. Clench accent, then a slow build. Release: the arms spread wide, chest out, head back. Lift-off into a low hover with the legs dangling, a slow float, then an open-palm wide hold.
- **V5 (Walk).** No drop-in. Three steps toward the lens with real plants, the shoulders rolling against the legs and the arms swinging loose, then a settle step into a staggered stance. The shoulders wind away, then turn to the camera: left hand on hip, head tilt, one nod.

## Checks (on the baked keys, fk.py sampler; details in checks_330.json)

| Check | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|
| Max joint change/frame, excluding listed | 26.3° | 23.1° | 29.6° | 25.3° | 23.2° |
| Listed fast intervals | fist whip 33.5° (1 frame, 1.97 s) | arm fling ≤36.5° (1.93-2.00 s); stomp drive-down ≤36.0° (1.83-1.87 s) | flip spin 0-0.56 s (≤48°) | none | none |
| Limb corners more than 0.05 below the floor (all 6 parts) | 0 | 0 | 0 | 0 | 0 |
| Planted soles (ledger), worst per frame / total | 0.007 / 0.001 | 0.012 / 0.002 | 0.008 / 0.001 | 0.010 / 0.004 | 0.007 / 0.002 |
| Swing foot dragging (<0.03 above floor and moving >0.04/frame) | 0 frames | 0 | 0 | 0 | 0 |
| Max hip roll with root >0.6 below standing (owner crouch rule ≤20°) | 7.9° | 10.0° | 16.9° | n/a | n/a |
| Fist on floor during fist contact (gap) | 0-0.22 | 0-0.29 | 0-0.24 (hand) | n/a | n/a |

About the drift rows: `fk.py`'s own planted rule counts any leg within 0.12 of the floor as planted. That rule also catches swing frames, because a rigid R6 leg passes almost vertical under the hip, so the foot skims 0.03-0.12 above the floor for a frame or two. Those values are reported separately in `checks_330.json` as `heuristicLowFootDrift` and `skimFrames`. The planted-sole rows above use the contact ledger's planted intervals on the same baked keys.

## Rebuild

```
cd "SmashBrain/07 Game Design and Combat/SMASH Systems/Media/MVP 330/anim/source"
"C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe" bake330.py          # Lua + checks + evidence
"C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe" dragcheck.py --write # swing-foot drag into checks
"C:/Users/hayks/AppData/Local/Programs/Python/Python312/python.exe" tune.py V3           # quick solver report while editing
```

These scripts need `numpy` and `Pillow`. Edit poses in `specs330.py`; the conventions are in its header.

## Solver changes vs 314 (why)

- **Exact root solve.** One planted foot uses a reach sphere and two use the circle where the spheres meet. Keep modes per interval: `xz` keeps the authored ground position, and `xy` keeps the side position and height so the hips sit back into a crouch. The 314 pattern search stalled; I measured pinned soles sliding up to 0.5 studs with it on these poses.
- **Equal sole heights for two planted feet.** Unequal corner heights tilted the root circle and slid the hips sideways into the splits.
- **Stepping feet.** The swing leg follows the authored keys in mid-air. IK eases it off the start spot and onto the plant point, and the root reaches the plant before the foot lands. Every variant of a "foot path" IK I tried either sank the foot into the floor or flipped it through the hip on rigid R6 legs.
- **New modes and eases.**
  - `reach`: an airborne aim toward a plant point.
  - `hold`: a knee contact becomes a foot plant where it is.
  - The knee/fist contact solve stays on the same solution from frame to frame.
  - A limb leaving a contact eases back into its keys.
  - The `c` ease is Catmull-Rom flow through breakdowns (no stop at every key).

## Known weaknesses (not yet fixed)

- **All three drop-ins land in a very deep tucked crouch** (root about 1.7 below standing). Rigid R6 arms only reach the floor that low. From the stage camera the three landings read as similar compact "balls"; V1, V2 and V3 differ mainly by arm placement.
- **R6 walking.** In V5, and in the V1/V3 steps, the swing foot skims just above the floor when it passes under the hip. No frame drags, but the walk is stiff-legged R6 rather than knee-driven.
- **Subtle beats.** The V4 gather is subtle on R6 (arms swept back) and its hover is only 0.8 studs. The V5 swagger is modest, and its walk covers only about 2.3 studs toward the lens.
- **Fists hover.** Planted fists hover up to 0.2-0.3 studs on a few frames at the start and end of a contact.
- **Torso yaw.** Under the X-Y-Z Euler order, torso yaw on a strongly pitched torso tilts the hips, so the deep poses keep yaw small.
- **Not seen in motion or in game.** I only inspected 0.1 s strips and key-pose sheets, which cannot certify fluid motion. The GIFs are for a human to watch. Nothing has been seen on a dressed hero, with the stage camera, or in Studio Play.
