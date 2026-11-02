---
title: "Flash Ultimate 324 — 02 Build and QA"
tags: [flash, ultimate, cutscene, build, qa, update-324]
date: 2026-10-24
status: installed-edit-only (not Play-tested, not saved)
---

# Flash 324 — fight + kicks rebuild and the revolving run (build and QA)

Related: [01 Reference breakdown](01%20Reference%20breakdown.md) · [The Flash](../The%20Flash.md) · [R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md) · [Spider-Man 323 build log](../Spider-Man%20Ultimate%20323/06%20Build%20log.md)

Owner request (2026-10-24): "Improve the FLash's cutscene, the fighting animations really suck. Kicks really suck, copy some stuff you see online and incorporate that revolving camera technique when he's running."

## What changed

**Fight 1 (0–5.4 s), re-authored.** Near miss → flank speed flurry (6 alternating blows, 2 frames apart) + hook → front flurry + straight to the face → **roundhouse** (coil, high chamber, support-foot pivot, 80° hip turnover, lean away, 2-frame hold, re-chamber and set-down into southpaw) → **jumping spinning hook kick** (head leads, 270° spin in the air, heel to the head) → crouch-loaded leaping **uppercut** launch → air flurry → **tornado kick** (480° airborne spin, the leg fires on the last quarter turn) → **axe kick** spike (leg overhead, heel driven down onto his chest). Hands over to the unchanged circle/run at 5.13–5.43 s.

**Fight 2 (19.9–27 s), re-authored.** Brake plant → three machine-gun bursts with accents (straight, hook to the head, palm) and real flinches → dash behind → **spinning back kick** (180° turn on the planted foot, look over the shoulder, knee to chest, heel driven straight back, torso tips forward) → dash front → **knee** → dash to the flank → **body roundhouse** → final front burst → full-speed **final punch at 25.20** (unchanged) → aftermath drift.

**The revolving run (18.15–19.40 s).** A time-slice orbit: the bodies run on a slowed clock (×0.246, eased in over 0.2 s) while the camera circles Flash 300° on real time, settling at 9 studs with the lens at chest height. At 19.40 a hard cut snaps back to real time (a low front shot of him skidding in to the plant). The clock jump at the cut is exactly 2 sprint strides (26 frames), so his pose is identical across the cut. The director adds: hanging dust and spark bits (2 world emitters, built-in textures, TimeScale near 0), a cooler desaturated grade, DOF with Flash sharp (InFocusRadius 3), a short exposure snap on the cut.

**Cameras.** All fight shots re-staged from the side of the line of action, 10–14.5 studs, FOV 42–46, constant-velocity moves, cuts ≥ 4 frames from contacts. Kick shots pick the side where the striking foot is nearer the lens than the target (so kicks are never hidden behind him). Cuts are now real cuts at runtime (the camera is no longer interpolated across a cut for one 60 Hz frame).

**Target scale 0.8–2.0** (`C.Bind`): his planted feet stay planted (baked offset g), Flash keeps a station-constant push-out fitted at s = 2, each blow is re-aimed at the nearest reachable point of the scaled body, and the fight shots pull back and lift. Clamped (and logged) outside 0.8–2.0.

Contract unchanged: UltimateConfig101 / UltimateService101 untouched; 32 s; one damage event at 25.20; plant 19.90; subtitles and CinemaCues264 `Flash254` cue table reused (event names kept).

**Base data note.** The live place still ran the *pre-compliance* Flash254 data (the 2026-10-17 compliance re-author was never installed). Flash324 keeps the non-fight sections (circle, continents, Earth laps, the Earth zoom, outro) from that 2026-10-17 compliance re-author (run cadence locked to 13 frames per stride, capped push-off acceleration, crane cut, constant-velocity Earth pull-out; the zoom construction is the same). The fights it was held back for are replaced here.

## Studio (Edit only, not saved, no Play)

| Item | Where | Note |
|---|---|---|
| `FlashDirector324` | RS.SpiderCombat | **Kill switch: attribute `Enabled` = false → the v254 cutscene plays** (also on any build error). Verified in Edit. |
| `FlashChoreography324`, `FlashFX324` | RS.SpiderCombat | FX324 = FX254 reading the 324 choreography (no other change). Stage254 reused. |
| `Flash324Data` (+ caster, target, camera, head, shell) | ServerStorage.OnDemand310 | streams with Flash |
| `Cutscenes324` | Chain `Flash={"FlashDirector324","FlashDirector254"}` | backup `UltimateBackups.Cutscenes324_pre324z` |
| `AssetStreaming310` | `Data322.Flash={"Flash254Data","Flash324Data"}` | backup `UltimateBackups.AssetStreaming310_pre324z` |

Sources and tools: `RobloxGames/Blender/Flash324/` (`anim/flash324_anim.py` fights, `build324.py` run/cameras/shell, `scale324.py` runtime mirror, `qa*.py` probes, `emit_lua.py`; `game/*.lua`, `game/harness324.lua` real-rig harness, `game/preview324.lua` Edit preview).

## QA (C8 probes from Spider-Man 323: 60 Hz, runtime sampler)

Before = the live Flash254 data. After = Flash324, measured offline (numpy mirror) **and** in Studio on real posed R6 doubles through `CinematicActors104` (identical numbers). Pops exclude the unchanged in-game sprint-clip windows (counted separately).

| Probe | Before (live 254) | After (324) |
|---|---|---|
| Pops > 30°/frame (fights, orbit) | Flash 76, target 8 | **0 / 0** |
| Pops in the unchanged sprint clip | 116 (live run) | 8 at 60 Hz in-engine sample of the fight/orbit windows' edges; 72 over the whole run (compliance run, unchanged clip; none inside the slowed orbit) |
| Plants (step ≤ 0.05, drift ≤ 0.10) | 42/59 | **55/55** |
| Contacts at s = 1 (gap ±0.25, no deep pass, hold drift ≤ 0.05) | 13/39 | **48/48** |
| Kicks, owner standard (≥ 15° yaw/pitch in last 0.3 s, support slide < 0.05) | 1/5 | **7/7** |
| Camera in fights/orbit (aim ≤ 6°, pos ≤ 2.5 per 60 Hz frame) | 14 aim / 13 pos | **0 / 0** (14 real cuts) |

Target scale (contacts / plants / pops):

| Scale | Before contacts | After contacts | After plants | After pops |
|---|---|---|---|---|
| 0.8 | 12/39 | 45/48 | 55/55 | 0 |
| 1.3 | 11/39 | 46/48 | 55/55 | 0 |
| 1.6 | 4/39 | 45/48 | 55/55 | 1 (30.1° at 4.883 s) |
| 2.0 | 0/39 | 41/48 | 54/55 | 0 |

Remaining scale fails are approach grazes (the fist/foot cuts the corner of the bigger body in the last 0.1 s before landing; the landing itself is inside ±0.25) plus the 2.0 knee/uppercut reach; 1 plant at 2.0 (target left foot 728–756, drift 0.118).

Evidence: previs sheets in `04 Characters and Pop Culture/SMASH Roster/Media/Flash 324/` (fights from the side, the data cameras, kick shots, the orbit); Edit viewport stills of the roundhouse, spinning hook, orbit (18.7 / 19.1 s) and the final punch were checked during the build. Particles do not simulate in Edit, so the hanging debris, lightning and grade are **unverified until Play**.

## Owner Play check (please)
1. Ctrl+S first. Play, pick Flash, fire the ultimate on a bot.
2. Watch: the flank flurry, the roundhouse at ~2.3 s, the spinning hook at ~3.0 s, uppercut → tornado kick → axe kick (3.5–5 s).
3. At ~18.2 s the world slows and the camera circles him (debris hanging, him sharp), then the cut at 19.4 s snaps to real time.
4. Fight 2: back kick ~22.5 s, knee ~23.2 s, roundhouse ~24 s, final punch 25.2 s (damage as before).
5. Try a big target (Hulk / a giant ability) once.
6. If anything is wrong: set `ReplicatedStorage.SpiderCombat.FlashDirector324` attribute `Enabled` to false — the old cutscene plays.
