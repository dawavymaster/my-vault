---
title: "Battle Beast Ultimate 324 — 00 Master brief"
tags: [battle-beast, thragg, ultimate, cutscene, brief, update-324]
date: 2026-10-24
status: phase-a-brief
implementation: false
---

# 00 Master brief — "WORTHY ADVERSARY" (324): "Clash in the Sun"

Related: [01 Chapter plan](01%20Chapter%20plan.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [Battle Beast](../Battle%20Beast.md) · [Thragg](../Thragg.md) · precedent [Spider-Man Ultimate 323](../Spider-Man%20Ultimate%20323/00%20Master%20brief.md)

## 0. How to use this document

This brief is the contract every chapter writer, ledger writer and the Phase C builder works from. It locks the story, the geography, the event table, the screen direction, the module list, the spec format deltas and the acceptance ids. Chapters add numbers and detail; they may not change a **locked (L)** item. A chapter that needs a locked value changed writes the request in its "Conflicts and open questions" section; reconciliation (04) decides, and the build sheet (05) wins over everything.

Ids used everywhere: shots **S00–S09** (sub-shots S04a/b etc. are allowed inside a shot's window), beats **B0–B9** (= shot numbers), contacts **K-01…K-12**, effects **FX-***, cues **AU-***, QA ids **QA-xxx-nn** (section 10). Coordinates are in the **arena space A** (section 4.1) unless marked R (ruins frame) or W (world).

## 1. The request and the governing rules

### 1.1 Owner request (verbatim, 2026-10-24)

> "work on a battle beast cutscene and make sure to use EVERYTHING in the obsidian vault to perfect it, use the research, the knowledge, each note, deploy the professional subagents and make sure to include something like this iconic clash, deploy really cool cinematic effects like maybe once it begins we focus on thrag flying thru and then cut to thragg and then cut to a zoom out of them going towards each other slow moing it once they get close and then resuming into their huge boom where battle beast wins."

The reference image is the Invincible comic splash of the Battle Beast vs Thragg clash (described to us in words; no file): Thragg dives from the upper right toward Battle Beast, fist forward, against a blinding sun flare; Battle Beast leaps up from the lower left to meet him, mane flowing, arms back about to punch; shattered stone pillars and floating debris; a low worm's-eye camera looking up into the sun. The comic shows blood; **ours shows none**.

**The lead's reading of the shot idea** (followed, then refined): (1) open on Battle Beast surging up and flying through; (2) cut to Thragg diving in; (3) cut to a wide zoom-out of the two rushing at each other; (4) slow motion as they get close; (5) back to full speed into the huge boom, and Battle Beast wins.

### 1.2 Owner rules that bind this cut (from `99 Vault Administration/Rules/INDEX.md` and `99 Vault Administration/Rules/Owner preferences.md`)

1. Never save or publish. Remind the owner: **Ctrl+S, then Publish.** Back up every edited script (`ServerStorage.UltimateBackups/<Name>_pre324v`). Only change what was asked.
2. **No gore, no blood, no wounds** (Roblox-safe). Force is told with dust, sand, rock, shockwaves, the sun flare and warm impact light.
3. **No uploads** of any kind (images, meshes, sounds, animations). Existing ids and assets only. If a solid prop mesh is essential, it is built in Blender, exported as FBX and handed to main to import (it is not expected: see 4.2).
4. **Effects are spatial non-mesh 3D** (2026-10-17): ParticleEmitters, Beams and flipbooks with real 3D origins, depth and direction. Solid physical things (pillars, slabs, rocks, the crater floor) are props and stay meshes. No mesh VFX (the 281 RoarCone, ShockRing, ImpactStar, DustWall and SandBlast meshes are not used as effects).
5. Colours match the element: tawny, sand and warm sun. **No blinding white, no heavy bloom, nothing that blocks the screen**; the brightest colour is pale tawny (255, 232, 190). Craters and cracks clear fast (inside the cut, the cut ends before they need to).
6. **Strikes are snappy (4–8 frames)** with real hit reactions; hit-stops instead of slow motion inside the fight; **slow motion is deliberate and brief** (here: the owner asked for it, it is one window, section 8.2). No dead holds, no twitches or pops, planted feet never slide, big moves get anticipation and settle time, never several actions in a blink.
7. R6 craft: crouches tuck the thigh into the torso (no splits); kicks are whole-body ([R6 crouches and kicks owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)). Rigid-R6-compatible mechanics only.
8. Movie letterbox (10 % top and bottom), subtitles plain white (only while a real voice line plays), HUD hidden, no comic treatment (no onomatopoeia, halftone, captions or speed-line overlays).
9. Reference-first: read the relevant vault knowledge **and inspect actual matching media** before authoring; keep receipts ([Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)).
10. Tools: Eclipse Animator for animation review/authoring, VFX Forge for effect presets (authoring only, values typed into our modules), Blender only for justified interchange.
11. No brands or real-world logos in anything we add. No text on any texture.
12. Moderation: no words in any text that moderation reads as harm (no "kill", "blood", "die" in subtitles or names).

### 1.3 Constraints from the lead

- **Studio is staged.** All research, ledgers, chapters and offline authoring happen with no Studio calls. Phase C starts only when main says "go". At most two Studio agents; never start or stop Play; no calls while Studio is in Play; no game-wide `GetDescendants`.
- **Reuse the 323 engine and QA harness** (`SpiderChoreography323`, `SpiderStage323`, `SpiderFX323U`, `SpiderDirector323`, `SpiderUltPreview323`, `QA323`; offline copies in `RobloxGames/Pending323/spider323/src/`). New 324 modules are **copies with the smallest diff**, never edits of the 323 files (Spider-Man's cut must stay byte-identical).
- **Do not edit** `Anim323`, `LocoPack322`, `LocomotionMotion178`, `CombatTiming324`, `HeroPower323` or any Batman file. Reading them as data is fine.
- Asset folders go in `ServerStorage.OnDemand310` following the `AssetStreaming310` pattern.
- Wire to Battle Beast's ultimate: `UltimateConfig101` (a `-- 324v` block with kill switch attribute `BattleBeast324 = false`), `UltimateClient101` (`V132N.BattleBeast`) and `ReplicatedStorage.SpiderCombat.Cutscenes324` (add his director so the owner badge shows CUTSCENE).

## 2. What exists today (offline facts; Phase C verifies in Studio)

- **Battle Beast** (`BattleBeast`, colour 223/201/155, "THRAGG'S RIVAL"): a huge lion warrior with a mace kit (X Skullsplitter, C Lion's Roar, V Bloodlust, G Worthy Adversary, special Predator's Pounce). His hero note says "No cinematic ultimate". An earlier cut, **BattleBeast281 "Worthy Adversary"** (40 s, mace-based, alien colosseum at sunset), was started on 2026-10-17 and **stopped unfinished** by the owner: the set, the solid FX props and its `CinemaCues264.BattleBeast281` audio table were imported/installed in Studio (`BattleBeast281Assets`), the animation candidate failed its fix pass and the game modules (`BeastDirector281` etc.) were never finished (`99 Vault Administration/History/Open issues.md`, 2026-10-17; `Blender/BattleBeast281/`). Battle Beast had **no voice recordings** then; batches 4–5 (2026-10-21/24) may have added `HeroVO_BattleBeast_*` attributes (check in Phase C).
- **Thragg** (`Thragg`, "VILTRUMITE WARLORD", colour 242/225/211) is a roster hero: a flier (Viltrumite Flight), red-and-black Viltrumite look with a pale fur collar. His G is a grab-fly-slam.
- **How ultimates pick the opponent:** every v132+ director is built from the server payload `{caster, target, id}`; `CinematicActors104.new(payload.target)` clones **the actual hit character** into a double (Spider-Man 323, Invincible 279 and the others all do this). The server owns timing, protection and the one damage event (`DamageAt`).
- **The 323 engine** is a data-driven composer: root segments (keys, ballistic, hang, transfer…), body layers (clip, keys, noise) with masks and blends, constraints (plant, hand, strike, look) in two passes, target-scale solving (0.8–2.65), camera rigs (keys, follow, orbit) with shake/DOF/FOV, a grade track, hit-stop holds, FX rows (streams, bursts, ribbons) and a full Edit-mode QA harness (pops, plants, contacts, camera steps, lifecycle, fps). It is Spider-specific only in names, the train integrator and some constants.

## 3. Creative concept

### 3.1 Logline

High above a sun-scorched alien colosseum, Battle Beast vaults the ruin wall, sees his rival waiting in the sun, and the two hurl themselves at each other; time stretches as they close, fists meet in a blinding warm boom, and Battle Beast's second blow drives his foe into the arena floor. He stands over the crater and roars.

### 3.2 The idea

The whole cut is built around one image, the comic splash, and earns it: **approach (two separate heroes), convergence (one frame), suspension (slow motion holds the splash), release (the boom), consequence (the crater and the roar).** Every shot exists to set up or pay off the clash:

- S01 shows Battle Beast's animal power and motive (he is hunting a worthy fight) and plants the geography: the ruin wall behind him, the arena floor, the sun on his left.
- S02 shows the opponent's authority: still, high, in the sun, choosing the moment (the Thragg study: authority through staging, one dominant silhouette, a chosen change of movement).
- S03 makes the collision course legible: both bodies, one line, one point in the sky.
- S04 is the splash: the camera arcs, in slow motion, into the comic's exact composition (worm's-eye, sun between them, Battle Beast lower left rising, the foe upper right diving, debris hanging in the air).
- S05–S06 release it at full speed: two contacts 0.30 s apart ("boom … BAM"), the second one decides it.
- S07–S09 give the result room: the landing, the walk to the crater rim, the roar, and a held final image.

### 3.3 Who is the opponent (decision)

**The opponent is the actual target**, as in every other ultimate in the codebase. Damage lands on that player, so the victim must recognise themselves, and their costume (cape, armour, weapon) is kept. The choreography is **staged after the Thragg clash** and plays identically for every hero; when the target **is** Thragg (`target:GetAttribute("Hero") == "Thragg"`), it *is* the comic's clash with no further change. We rejected presenting a cloned Thragg in place of a non-Thragg target (the hit player would watch someone else take their hit, and it would need a Thragg template double the codebase does not keep). Non-fliers read naturally in this staging: everyone starts the dive from the top of a leap above the colosseum rim.

### 3.4 Length: 18.00 s (argued)

The owner's idea is five beats around one clash. Spider-Man 323 needed 28.5 s for a three-act train story; padding this one to that length would dilute the clash (owner, 2026-10-19: "do not replace careful direction with longer duration"). 18 s gives: 2.3 s for Battle Beast's entrance, 1.8 s for the foe, 2.2 s for the convergence, 2.15 s of slow motion, 0.8 s for the two contacts, 2.2 s of consequence, 2.85 s for the roar and 3.4 s for the final image and return. DamageAt is 9.30 (real), early enough that a cancelled scene still pays out in the middle, late enough to set it up.

### 3.5 Tone, colour and light

Hot late afternoon on an alien world: sandstone, ochre sand, an orange haze, a sun **high enough to stand behind the clash** (elevation about 27°, section 4.4). Battle Beast is warm (tawny key), the opponent is rimmed by the sun. Impacts flash warm (255, 214, 160 → pale tawny core), never white. The 281 sky (orange-red gradient, two moons) and its sunset grade are the starting point; chapter C4 adapts them for the higher sun.

### 3.6 References (chapter C6 owns the breakdowns)

| Id | Reference | What it gives |
|---|---|---|
| M1 | The comic splash (owner's description) | The S04 composition; the two-fist geometry; the debris and sun |
| M2 | Invincible vs Omni-Man frames in the vault (`01 Cutscenes/Cinematic Atlas/Character motion evidence/Frames/R7N_dKZyetI-*`) | Viltrumite flight silhouettes, the drawn-back punch, thin shock rings with dark rims |
| M3 | Thragg teaser samples (`Research/.../Evidence/ZmXJnIGPNh8-s4-overview-sheet.jpg`, local video `ZmXJnIGPNh8.mp4`) | Thragg's frontal flight framing, a cape silhouette against a bright destroyed background |
| M4 | Owner-liked VFX clips (`91 Shared References/Reference Collections/VFX and cinematic research library.md`, `vfx-research-20261014/studies/Owner_01…03`) | Layered curved shapes, expanding rings, brief bright release, fast dissipation |
| M5 | `91 Shared References/Reference Collections/Cutscene and VFX references.md` and the Wydkendrixk reference | The quality bar: strong camera, dynamic angles, readable action, dramatic ending |
| M6 | Bullet-time and super-clash staging in the vault's showcase studies (C6 finds them) | The slow-motion arc and the release |

## 4. World and geography

### 4.1 Coordinate spaces (L)

- **O324** = `CFrame.new(-90000, 1600, 90000)` (world). Nothing else is placed near it (Spider 323 uses (90000, 1600, −90000)).
- **R (ruins frame)** = O324, unrotated. The 281 set is authored in R: sand floor y 0, arena centre (0, 0, 0), flat floor radius 59.5, colosseum podium r 60–63, tiers r 63–82 (top 21.4), arcade r 82–86 (top 38; per-segment caps in the 281 manifest), the gate at a = 180° (R −Z).
- **A (arena space, the one the chapters write in)** = `O324 * CFrame.Angles(0, math.rad(-33.69), 0)`. In R coordinates: **A.x = (0.8321, 0, 0.5547), A.y = up, A.z = (−0.5547, 0, 0.8321)**; A's LookVector (−Z) is the **action axis a = (0.5547, 0, −0.8321)**.
- **Battle Beast travels toward −z; the opponent travels toward +z. The sun is on the −x side.** A camera on the +x side looking −x has screen-right = −z, so Battle Beast enters from screen left and the opponent from screen right, exactly as in the comic.
- Conversion R → A: `xA = 0.8321·xR + 0.5547·zR`, `zA = −0.5547·xR + 0.8321·zR`.

### 4.2 The set: `BattleBeast281Assets` (kept, reused)

Already imported in Studio on 2026-10-17 (exact location to be found in Phase C; expected under `ServerStorage` or `ServerStorage.OnDemand310`). Phase C copies what we need into **`ServerStorage.OnDemand310.Beast324Assets`** (no upload) and streams it like `Spider323Assets`. Groups (`Blender/BattleBeast281/out/BB281_Ruins_manifest.json`): Ground (49 objects, sand floor and far dunes), Colosseum (8), Gate (2), Columns (4 meshes), Rubble (3), Mounds (1), Banners (6, no text), Mesas (10), Cliffs (24); sky textures `BB281_Sky*`; solid props from the FX group: `BB281_PillarCrack` (intact + cracked), `BB281_Crater` (sand, dark sand, crack, stone), `BB281_Slab1–8`, `BB281_Debris1–4`. **Not used as effects:** RoarCone, ShockRing, ImpactStar, DustWall, SandBlast, HeatShimmer, RageEyes (mesh VFX, owner rule 1.2-4). The 281 mace is not used (see 7.4).

Key set positions converted to A (shaft radius about 2.1; tops):

| Thing | R | A (x, z) | Top y |
|---|---|---|---|
| NW column | (−29.57, 35.24) | (−5.1, 45.7) | 23.7 |
| NNW column | (−12.16, 45.4) | (15.1, 44.5) | 23.7 |
| NW lintel (across NW + NNW) | — | from (−5.1, 45.7) to (15.1, 44.5) | centre 24.6, 1.8 thick |
| NE column | (29.57, 35.24) | (44.2, 12.9) | 23.7 |
| SE column | (30.85, −36.77) | (5.3, −47.7) | 23.7 |
| SW column | (−30.21, −36.0) | (−45.1, −13.2) | 21.7 |
| E / W / SSE / NE2 stumps | — | (41.7, −14.1) / (−29.7, 33.8) / (−12.1, −40.2) / (47.0, 28.6) | 7 / 10 / 4 / 5.5 |
| Toppled E / W / N / S | — | (34.9, −16.1) / (−36.6, 10.0) / (33.8, 25.5) / (−45.5, −17.8) | low |
| Free pillar spot (281 PillarCrack) | (0, 0, 31) | (17.2, 25.8) | — |
| Gate opening | (0, 0, −60) | (−33.3, −49.9) | 20 |

Camera-safe volume (281): the lens stays inside r < 58 at y < 7, or above y 40 anywhere inside r < 120. A chapter that needs a lens elsewhere checks it against the meshes (C1 §clearance).

### 4.3 Key points (L unless marked F)

| Point | A | Meaning |
|---|---|---|
| **K** | (0, 28, 0) | The clash point in the sky: above the column tops, over the clear floor |
| **P0** | (0, 36, 90) | Battle Beast in mid-vault over the ruin wall at 0.30 (F ± 2 each axis) |
| **L1** | (0, 0, 56) | His landing inside the arena at 1.43 (F ± 1) |
| **L** | (0, 0, 16) | His launch point at 6.20 (F ± 1.5 in z) |
| **Apex** | (0, 90, −76) | The opponent's apex in the sky at 2.90 (F ± 5) |
| **X** | (0, 0, −24) | The opponent's crash point / crater centre (F ± 2) |
| **L2** | (1.0, 0, −11.5) | Battle Beast's landing after the clash (F ± 1.5) |
| **Rim** | (0.6, 0, −18.5) | His stance at the crater rim for the roar (F ± 1) |

The x = 0 line runs 5 studs east of the NW column and under the NW lintel: Battle Beast sprints under the architrave (a framing gift for S03), never through stone. Chapter C3 solves exact roots so every limb clears every mesh by ≥ 0.3.

### 4.4 Light (act-wide; chapter C4 owns the numbers)

The sun must be on A −x at about **27° elevation** (direction toward the sun in A ≈ (−0.891, 0.454, −0.023); in R ≈ (−0.741, 0.454, −0.494)), the azimuth of the 281 sky's baked glow. Gate G1 measures `Lighting:GetSunDirection()` and picks `ClockTime`/`GeographicLatitude` to hit it within 5°. The visible "sun flare" is our own non-mesh effect far along that direction (FX-SUN), plus `SunRays` at low intensity; the bright core is pale tawny, never white. Lighting, Atmosphere, Sky, post effects and the map's sky are saved and restored exactly as in 323.

## 5. Beat sheet (real time)

| Beat | Real t | What happens | Purpose |
|---|---|---|---|
| B0 | 0.00–0.30 | Black; sting | Clean start; readiness |
| B1 | 0.30–2.60 | Battle Beast flies over the colosseum wall (silhouette against the sky), drops into the arena and lands hard on his feet and his mace head (1.43, sand bursts), rises and lets go of the mace, leaving it standing in the sand (1.80), his head snaps up to the sky (2.25) | His power and intent; the geography; motivates the cut |
| B2 | 2.60–4.40 | The opponent, high in the sun at the top of a leap or hovering, holds a beat (authority), tips forward and commits to the dive, fist forward | The rival; "cut to Thragg diving in" |
| B3 | 4.40–6.60 | Wide, the camera pulls back and down: Battle Beast sprints across the floor under the lintel, crouch-loads and launches from L (6.20), tearing rocks out of the sand; the opponent dives through the frame; both on one line; time starts to slow (6.40) | "a zoom out of them going towards each other" |
| B4 | 6.60–8.75 | Slow motion (rate 0.1): the camera arcs around the pair and arrives on the comic splash (worm's-eye, sun between them); torn rocks and sand hang in the air; both cock their punches; time snaps back (8.50–8.75) | "slow moing it once they get close" |
| B5 | 8.75–9.55 | Full speed: fists meet at 9.00 (K-05, hit-stop 3), the shock ring blows out; Battle Beast's other fist smashes through the foe's guard into the chest at **9.30 (K-06, DamageAt, hit-stop 4)** | "resuming into their huge boom" |
| B6 | 9.55–10.55 | Wide: the boom's dome of dust and sand rolls over the ruins, a column cracks, the foe streaks down into the floor at X (10.20) and a crater bursts | Scale of the boom; Battle Beast wins |
| B7 | 10.55–11.75 | Battle Beast lands at L2 (10.70) in a heavy feral three-point landing, dust rolling around him; he rises | Consequence on him; weight |
| B8 | 11.75–14.60 | He walks to the crater rim (three planted steps), looks down at the beaten foe (no gore: dust, cracked sand), and roars to the sky (13.30–14.20), the roar pushing dust and sand outward | Character (respect and triumph); the roar is his signature (Lion's Roar) |
| B9 | 14.60–18.00 | Final image: low and wide, Battle Beast on the rim against the sun, mane in the wind, the foe in the crater; settle; end cover 17.50, restore under black 17.80, fade up to 18.00 | The held result |

## 6. Shot list (real-time boundaries; chapter C1 owns lens values)

Rig names are the composer's (`keys`, `follow`, `orbit`, `black`). "Clock real" means the shot's camera keys run on real t while the bodies run on τ (needed for the slow-motion arc; section 9.3).

### S00 — Black (0.00–0.30)
Lens parked at S01's first key. Sting at 0.05.

### S01 — Over the Wall (0.30–2.60) · M5, M2
Low inside the arena (y 1–4, r < 58), looking up toward +z at the ruin wall: Battle Beast clears the arcade top in silhouette against the orange sky (0.30–0.70), the camera tilts down with him as he drops (follow, lag), the landing at 1.43 fills the lower frame with a sand burst, and he rises toward the lens; the head-snap up at 2.25 is the cut motivation. Screen direction: he comes toward the camera and slightly screen-left to right is not required here (neutral shot: the camera is on the axis). FOV 50 → 42.

### S02 — Out of the Sun (2.60–4.40) · M3, M2
The opponent high in the sky at the apex, framed against the bright sky beside the sun flare (the camera on the +x side, looking up and toward −x). Hold a beat (2.60–3.00): small breathing motion, the head turning toward Battle Beast (below, +z). Tip-over 3.00–3.40 and the dive commits, fist forward, the body on the diagonal down toward +z. The camera follows the dive briefly (follow, lag) and lets him pass the lens at 4.30. Screen direction: he travels screen right → left (east side law: the camera stays on +x).

### S03 — Collision Course (4.40–6.60) · M1, M6
Wide establishing of both: the camera starts close behind Battle Beast's shoulder as he sprints (4.40) and **pulls back and down** (dolly out + FOV widening 40 → 70) until both fighters, the arena and the clash point are in one frame, with the opponent diving in from upper right and Battle Beast running in from lower left. He launches at 6.20 (rocks tear out of the sand, FX-LAUNCH). The slow-motion ramp starts at 6.40; the camera keeps moving at real speed.

### S04 — The Splash (6.60–8.75) · M1, M6 · clock real
Slow motion. A low worm's-eye lens near A (30, 1.5, 2) arcs (orbit about the pair's midpoint, about 40° of azimuth, real-time speed) while the pair barely move; at 8.10–8.40 it settles on the comic composition: Battle Beast lower left rising, his punching arm drawn back; the opponent upper right diving, fist forward; the sun just below the gap between them (14° under the lens axis), hanging rocks and sand around them, column tops at the frame edges. Optional sub-shot S04b (C1 decides): a close profile of the two fists 0.5 studs apart at 8.40–8.75. Ramp back to real speed 8.50–8.75.

### S05 — Clash (8.75–9.55) · M2, M4
Perpendicular to the axis (camera on +x), medium-wide so both full bodies read: the fists meet at 9.00 (K-05, hit-stop 3, shock ring, warm flash), the foe's arm is driven back, Battle Beast's second fist arrives at 9.30 (K-06, hit-stop 4, the bigger boom), FOV punch-in and a directional shake on each hit. The foe leaves frame screen right-and-down (toward −z… see 7.1: the foe is knocked along −z and down; on a +x camera that is screen right).

### S06 — The Boom (9.55–10.55) · M4
Wide and high (above y 40, or low at r < 58 if C1 prefers): the shockwave dome and the ground ring roll over the arena, sand peels off the column tops, the cracked column (FX-PILLAR) splits, the foe streaks into the floor at X (10.20) and the crater bursts.

### S07 — Landing (10.55–11.75)
Low, near the floor: Battle Beast drops into frame and lands at L2 (10.70), a feral three-point landing that sinks and holds (2–4 frames of contact, then the settle), the dust rolls past the lens. He rises 11.20–11.75.

### S08 — The Roar (11.75–14.60)
Two sub-shots expected (C1): S08a from inside the crater looking up past the downed foe at Battle Beast walking to the rim (three planted steps 11.95–12.95, stop 13.05), S08b frontal-low on Battle Beast for the roar (inhale 13.05–13.30, roar 13.30–14.20, settle 14.20–14.60). The roar's pressure pushes sand and dust outward along the ground (non-mesh, FX-ROAR).

### S09 — Worthy (14.60–18.00)
The final image: low and wide from the +x side, Battle Beast on the rim, the sun behind his shoulder, mane moving in the wind, the foe lying in the crater, haze and floating motes. A slow push-out or crane-up (C1). Cover starts 17.50 (black by 17.80), restore under black at 17.80, fade up to gameplay by 18.00.

## 7. Choreography spine

### 7.1 Both bodies over time (A; τ = body clock, section 8)

| Real t | Battle Beast | Opponent |
|---|---|---|
| 0.30–1.43 | Ballistic vault from P0 to L1 (≈ 30 studs/s along −z, gCine 60), arms out, mane streaming | Apex pose high in the sky (off-screen until 2.60) |
| 1.43–2.25 | Heavy three-point landing (both feet + the mace head driven into the sand), skid ≤ 0.6, rise, lets go of the mace at 1.80 (it stays standing), look up at 2.25 | — |
| 2.60–3.40 | Off-screen: settles into a sprint start | Holds at the apex, then tips forward |
| 3.40–6.40 | Sprint from z ≈ 53 to L (≈ 26 studs/s, LocoPack322 Run2 legs), crouch-load 5.85–6.20, launch at 6.20 (v ≈ (0, 58, −18)) | Accelerating dive along the line from Apex to K (≈ 0 → 40 studs/s) |
| 6.40–8.75 | Rising (slow motion), punching arm (right) drawn back, lead arm (left) forward | Diving (slow motion), lead fist (right) forward, the other arm back |
| 9.00 | **K-05**: his left fist meets the foe's right fist at K | **K-05** |
| 9.00–9.30 | His right arm whips through: the haymaker | The foe's arm is driven back and wide, the guard opens |
| **9.30** | **K-06: his right fist to the foe's chest (damage)** | **K-06**: hit reaction (HitPack323 Heavy or KICKED-style key layer), launched down along −z and down (≈ 45 studs/s at ≈ 50° below horizontal) |
| 9.37–10.70 | Recoil arc, follow-through, falling to L2 | Flight into X; crash at 10.20; bounce ≤ 1.0 and rest |
| 10.70 | Landing at L2 (feral three-point) | Lying in the crater (Downed / custom key pose) |
| 11.20–13.05 | Rise; three steps to the Rim | Lying; small breathing only |
| 13.05–14.60 | Inhale, roar, settle | Lying |
| 14.60–18.00 | Standing on the rim, breathing, mane in the wind; a slow head turn to the sun (C2) | Lying, a weak head lift at ≈ 15.5 (alive, beaten; no gore) |

### 7.2 Arcs (must travel on a clean curve; QA-ANI-14)

The vault (P0 → L1), the launch (L → K), the dive (Apex → K, an accelerating straight or slightly curved line), the knock-down (K → X), Battle Beast's recoil fall (K → L2). Ballistic segments are physical in τ (lateral acceleration ≤ 0.05 studs/s², vertical g ± 1 %).

### 7.3 Contact ledger (master list; chapter C3 owns the numbers)

| Id | Real t | Witness → target | Tolerance |
|---|---|---|---|
| K-01 | 1.43–1.80 | BB soles + the mace head on the sand at L1 (three-point on the mace; palm_R in the fallback); the mace head stays put after the release at 1.80 | plants hold (≤ 0.05/frame, ≤ 0.10 total), declared skid ≤ 0.6 |
| K-02a | 1.70–2.60 | BB soles planted while rising | hold |
| K-03 | 3.40–6.20 | BB sprint foot plants (each ≥ 3 frames) | hold per plant |
| K-04 | 5.85–6.20 | BB crouch-load plants, toe-off at 6.20 | hold, lift |
| **K-05** | **9.00 (hold 3)** | BB fist_L ↔ foe fist_R knuckles | ≤ 0.2 |
| **K-06** | **9.30 (hold 4)** | BB fist_R → foe chest (Torso (0, 0.4, −0.5) at s) | ≤ 0.2 |
| K-07 | 10.20 | Foe back/side on the crater floor at X | lands, ≤ 0.1 penetration |
| K-08 | 10.70 | BB palm_R + soles at L2 | hold, skid ≤ 0.4 declared |
| K-09…K-11 | 11.95, 12.45, 12.95 | BB steps to the Rim | hold per plant |
| K-12 | 13.05–18.00 | BB soles at the Rim (roar braced) | hold |

K-05 is the fist-to-fist clash, K-06 the decisive (damage) blow.

### 7.4 Signature poses (style anchors; C2/C3 own the numbers)

`BB_VAULT` (arms flung forward and wide, legs tucked, mane streaming), `BB_FERAL_LAND` (three-point, thighs tucked into the torso, head up), `BB_LOOKUP`, `BB_SPRINT` (forward lean, LocoPack322 Run2 legs), `BB_LOAD` (deep tucked crouch, arms back), `BB_RISE_PUNCH` (the splash: left arm forward, right arm drawn far back, chest open, rising), `BB_HAYMAKER`, `BB_ROAR` (chest up, head back, arms back and down, fists clenched), `BB_STAND_RIM`; opponent `TG_APEX` (still, upright, arms loose, chin down: authority), `TG_DIVE` (body on the diagonal, right fist forward, left arm back, legs trailing), `TG_RECOIL`, `TG_HIT`, `TG_DOWN`. **Battle Beast fights bare-fisted** in this cut, like the comic, and the cut says why: his mace is welded to his right fist (`Wardrobe134B`, riding `Pack135F`'s `MaceGrip135F` Motor6D, pose key `Weapon`; see `tools/patch324s_bb.py`), so his **landing at 1.43 is a three-point landing on the mace head**: the mace's head drives into the sand as his third point of contact, and as he rises (1.75–1.85) he lets go and leaves it standing in the sand. He meets his rival with his fists; the planted mace stays in the background of S03 and S09 (a storytelling prop). Implementation (C2/C4/C7): on the double only, the mace parts are detached from the fist at the release frame and anchored where they stand (no change to the real character). **Fallback** if the detach cannot pass QA: the mace is hidden on the double for the whole scene and the landing is a palm three-point. The costume and mane are kept either way.

## 8. Event table (authoritative)

### 8.1 Clocks

- **Real t** (server clock, 0–18.00): cuts, audio, subtitles, fade, flash, shake, letterbox and the slow-motion camera arc (S04) run on real t.
- **τ (body clock)**: bodies, ballistic physics, body-space effects, grade-on-body and particle `TimeScale` run on τ. τ advances at the rate r(t) of section 8.2 and stops during hit-stop holds. `C.Tau(t)` and `C.TauToReal(τ)` are exact inverses outside holds.

### 8.2 Slow motion and hit-stops (L)

| Item | Real t | Rate | τ at the end |
|---|---|---|---|
| Real speed | 0.00–6.40 | 1 | 6.4000 |
| Ramp in (smootherstep) | 6.40–6.60 | 1 → 0.1 | 6.5100 |
| Slow | 6.60–8.50 | 0.1 | 6.7000 |
| Ramp out (smootherstep) | 8.50–8.75 | 0.1 → 1 | 6.8375 |
| Real speed | 8.75–9.00 | 1 | 7.0875 |
| **Hold K-05** (3 frames) | 9.0000–9.0500 | 0 | 7.0875 |
| Real speed | 9.05–9.30 | 1 | 7.3375 |
| **Hold K-06** (4 frames) | 9.3000–9.3667 | 0 | 7.3375 |
| Real speed | 9.3667–18.00 | 1 | 15.9708 (= t − 2.0292) |

No catch-up after holds (τ simply loses the held frames). The total real slow-motion window is 2.35 s (6.40–8.75), of which 1.90 s at full slow. This is the owner's requested slow motion; it is the only one in the cut.

### 8.3 Events (real t; L = locked, F± = may move within)

| Event | Real t | Lock |
|---|---|---|
| start / sting / fadeUp | 0.00 / 0.05 / 0.30 | L / L / F+0.70 (readiness) |
| cut S01 | 0.30 | L |
| vaultCrest (BB over the arcade top) | 0.55 | F±0.10 |
| land1 (K-01) | 1.43 | F±0.08 |
| rise / maceRelease / headSnap | 1.75 / 1.80 / 2.25 | F±0.10 / F±0.05 / F±0.10 |
| cut S02 | 2.60 | L |
| apexHold / tipOver / diveCommit | 2.60–3.00 / 3.00–3.40 / 3.40 | F±0.10 |
| cut S03 | 4.40 | L |
| sprint (BB) | 3.40–5.85 | F±0.10 |
| load / **launch** | 5.85 / **6.20** | F±0.05 / L |
| slowIn / slowFull | 6.40 / 6.60 | L |
| cut S04 | 6.60 | L |
| splashFrame (the composition holds) | 8.10–8.40 | F±0.10 |
| slowOut / realtime | 8.50 / 8.75 | L |
| cut S05 | 8.75 | L |
| **clash (K-05, hold 3)** | **9.00** | **L** |
| **blow (K-06, hold 4) = DamageAt = ImpactAt** | **9.30** | **L** |
| cut S06 | 9.55 | L |
| crash (K-07) / crater | 10.20 | F±0.10 |
| cut S07 | 10.55 | L |
| land2 (K-08) | 10.70 | F±0.05 |
| rise2 | 11.20–11.75 | F±0.10 |
| cut S08 (and sub-cuts chosen by C1) | 11.75 | L |
| steps (K-09…K-11) | 11.95, 12.45, 12.95 | F±0.05 |
| inhale / **roar** / roarEnd | 13.05 / **13.30** / 14.20 | F±0.05 / L / F±0.10 |
| cut S09 | 14.60 | L |
| foeStir (weak head lift) | 15.50 | F±0.30 |
| returnCover / restore under black / end | 17.50 / 17.80 / 18.00 | L |

Damage: **one** event at 9.30 (`DamageAt = ImpactAt = 9.30`). The clash at 9.00 deals nothing.

## 9. Technical architecture

### 9.1 What to create and what to modify

**Create** (copies of the 323 modules with the smallest diff; chapter C7 lists every line that differs):

| Instance | From | Purpose |
|---|---|---|
| `RS.SpiderCombat.BeastChoreography324` | `SpiderChoreography323` | Composer: data module `BeastData324`; constants 18.0 / 9.30; the τ rate map (8.2); the `arena` static space (A) and `ruins` (R) replacing `train`/`city`; camera `clock = "real"` per shot; everything else unchanged |
| `RS.SpiderCombat.BeastStage324` | `SpiderStage323` | Places the 281 ruins and props at O324 from `Beast324Assets`; readiness; stand-ins; the light save/restore; hides other players |
| `RS.SpiderCombat.BeastFX324` | `SpiderFX323U` | Non-mesh effects (C4): sun flare, dust, sand, torn rocks, shock rings, boom dome, crater burst, roar push, motes; prop motion (rocks, slabs, the cracked column) |
| `RS.SpiderCombat.BeastDirector324` | `SpiderDirector323` | Participant director: lease, UI, grade, flash, DOF, letterbox, subtitles, readiness, watchdog, restore; preload; fallback (section 9.8) |
| `SS.OnDemand310.BeastData324` (+ children `poses`, `beast`, `target`, `camera`, `fx`) | `SpiderData323` layout | The spec |
| `SS.OnDemand310.Beast324Assets` | copies of `BattleBeast281Assets` parts | Set + props (no upload) |
| `SS.BeastUltPreview324` (+ `QA324`, `ActorsShim324`) | `SpiderUltPreview323`, `QA323` | Edit harness and probes |
| `CinemaCues264.Q.Beast324` | new table | Audio (C5) |

**Modify** (each backed up first as `UltimateBackups/<Name>_pre324v`):

| Instance | Change |
|---|---|
| `RS.SpiderCombat.UltimateConfig101` | Append a `-- 324v` block: `Config.Heroes.BattleBeast` (new, or cloned from an existing entry if one exists) with `Name = "WORTHY ADVERSARY"`, `AuthoredDuration = Duration = 18.0`, `ImpactAt = DamageAt = 9.30`, `Timing = nil`, `Staging = nil`, clamp mappings; Range/aim/damage values copied from the existing BattleBeast entry if any, else from the roster default the codebase uses for new cinematic heroes (C7 decides from the live file). **Kill switch:** attribute `BattleBeast324 = false` skips the block. |
| `StarterPlayerScripts.UltimateClient101` | `V132N.BattleBeast = {"BeastDirector324"}` (one line, placed like the others) |
| `RS.SpiderCombat.Cutscenes324` | Add Battle Beast with `BeastDirector324` following that module's existing format (read in Phase C) |
| `RS.SpiderCombat.CinemaCues264` | Add `Q.Beast324` |
| `RS.SpiderCombat.AssetStreaming310` | `Folders.BattleBeast` gains `Beast324Assets`; the BattleBeast data list gains `BeastData324` (following the SpiderMan rows) |

Nothing else changes: not `UltimateService101`, not `CinematicActors104`, not the kit, not other heroes, not any 323 module.

### 9.2 Runtime flow

As 323 (Spider brief 9.2) with the 324 names: server `Start` → `UltimateClient101` → `BeastDirector324.new(payload)` (participants only) → lease, stage at O324, both doubles (`CinematicActors104.new`), dress (hide held weapons; warm key on Battle Beast, sun rim on the foe), UI and post, `FX.new`, `CinemaAudio264.Attach(self, C.AudioView, Cues.Beast324)`, watchdog (18 + 4) → per frame: `τ = C.Tau(t)` → stage update → `C.Spider(τ)`/`C.Target(τ)` (the caster actor key may stay `spider` inside the composer copy; C7 decides) → poses → `C.Camera(τ, t, flags)` → FX → grade/flash/letterbox/subtitles/fade → restore under black at 17.80.

### 9.3 The spec format (`BeastData324`): deltas from `SpiderData323`

Everything in Spider brief §9.3 holds (root segments `keys`/`ballistic`/`hang`/`follow`/`transfer`, layers `clip`/`keys`/`noise`, constraints `plant`/`hand`/`strike`/`look`, camera rigs, fx rows), with these differences:

1. `version = 324, duration = 18.0, contact = 7.3375` (τ of the damage frame; `contactReal = 9.30`).
2. `consts`: `origin = {-90000, 1600, 90000}`, `arenaYaw = -33.69`, the key points of 4.3, `gCine = 60`.
3. **No `train` table.** Spaces: `arena` (A, static) and `ruins` (R, static). `space = "train"` and `"city"` are not used.
4. `timeRate = { {0, 1}, {6.40, 1}, {6.60, 0.1, "smooth"}, {8.50, 0.1}, {8.75, 1, "smooth"} }` (real t → rate), plus `events.holds = { {9.00, 3}, {9.30, 4} }` (real t, frames). `C.Tau` integrates both.
5. Times: **body data (root, layers, constraints, body-space fx) are written in τ**; camera shots, cuts, audio, subtitles, flashes and shakes in real t. Chapters write real t in tables and convert with 8.2; C7 publishes the conversion table.
6. Camera shot field `clock = "real"` (default `"tau"`): the shot's keyed paths are evaluated on real t.
7. Actors: `actors = { beast = …, target = … }` in the data (the composer copy may map `beast` to its internal `spider` key).

### 9.4 Clip libraries (already in the place)

`LocoPack322/<Walk|Run|Run2>` (the sprint legs and the rim walk), `MovePack323/<Jump|Land|Leap|Crouch|Fall>`, `HitPack323/<Heavy1|Heavy2|Middle|Downed|DownedHit|GetUp>` for the foe, `TacPack323/*`. Battle Beast's own kit clips (Motion134B/135F) may be read as data if a decoder exists (C2 checks); otherwise key poses carry his style. Read-only; nothing is edited.

### 9.5 Pose convention

Identical to 323 (Spider brief §9.5): joint values in torso space applied as `C0rot⁻¹ · pose · C0rot`; facing −z: Root +X leans back, Root +Y turns to his own left; Shoulder/Hip +X swings the limb forward; Right Shoulder +Z raises the right arm sideways; Left Shoulder −Z raises the left arm sideways; Neck +X lifts the chin.

### 9.6 Actor sizes

- **Battle Beast** may be a scaled avatar (281 assumed about 1.5×, about 7.5 studs tall). G1 measures his double's scale `sB`; chapters author his root heights and reach as functions of `sB` (nominal 1.5) or the composer scales his authored positions about his feet (C7 decides and documents).
- **The foe** can be any hero (0.8–2.65 scale range, 323's solver). K-05/K-06 must land at every scale in {0.8, 1.0, 1.3, 1.6, 2.0}; above 2.0 they are reported (323's known limit).

### 9.7 Camera lease, readiness, fallbacks

As 323 (lease attribute `CameraLease324`, `Cinematic101Active`; black hold until the stage is ready, max 1.00 s; stand-ins if `Beast324Assets` is missing). **Fallback:** a spec that fails strict validation or a setup error plays a minimal safe version (black fade, letterbox, a fixed wide camera on the two doubles performing K-06, then restore) on the same clock so the server damage at 9.30 still reads; if that also fails, the director restores and exits. Kill switch path: with `BattleBeast324 = false`, the config block is skipped and Battle Beast's ultimate is exactly as before this change.

### 9.8 Performance budget

Composer ≤ 0.25 ms, director ≤ 0.6 ms average and ≤ 1.5 ms worst; `new()` ≤ 60 ms; ≤ 600 live particles; ≤ 3 lights, brightness ≤ 2; bloom threshold ≥ 1.25; Low graphics / ReducedFlashes halve particles and drop the FX light.

### 9.9 Build order (vertical slices; each ends with a harness run)

1. Backups; G1 (set copy, sun measurement, BB scale, clearance); stage at O324; camera-only pass with mannequins (geography and screen direction reviewed before any animation).
2. Composer copy (rate map, spaces, clock real) with validator self-tests.
3. Bodies B3–B6 (the clash) with effects off; then B1–B2; then B7–B9.
4. VFX and light; audio; config, client, Cutscenes324 and streaming edits; full QA; owner Play checklist.

## 10. Acceptance tests (chapter C8 turns each into a probe or a manual step)

Reused from 323 with 324 values (Spider brief §10 and 05 B10):

- **Contract:** QA-CON-01 Duration = AuthoredDuration 18.0, DamageAt = ImpactAt 9.30, Name "WORTHY ADVERSARY"; -02 spec contact τ ↔ real 9.30 via `C.TauToReal`, cuts and holds equal 8.3; -03 `V132N.BattleBeast[1] = "BeastDirector324"` and Cutscenes324 lists him; -04 `UltimateService101` unchanged (bytes/FNV); -05 no fidelity writes, no remotes, no Animation/Animator/AnimationTrack, no stray `rbxassetid` outside the allow-list, no mid-line comments, no edits to the protected modules (bytes/FNV before = after).
- **Lifecycle:** QA-LIF-01 full run clean; -02 teardown leaves nothing, Lighting equals the snapshot; -03 interrupts at 1.0, 6.5 (inside the slow ramp), 8.99, 9.31, 13.0 restore fully; -04 two runs identical counts; -05 foreign lease → our restore skips the camera only; -06 missing `Beast324Assets` → stand-ins, completes; -07 kill switch → old behaviour.
- **Motion:** QA-ANI-01 **0 frames over 30°/frame outside declared hit snaps** (both actors, every scale); -02 declared snaps ≤ 45°, ≤ 3 frames; -03 root ≤ 20°/frame outside declared spins; -05 **plants ≤ 0.05/frame and ≤ 0.10 total** (declared skids excepted); -06 skids ±15 %; -07 feet ≤ 0.1 below / ≤ 0.06 above the sand while planted; -08 hip roll ≤ 20° in crouches; -09 R6 crouch/kick standard; **-10 K-05 and K-06 within 0.2 at scales 0.8/1.0/1.3/1.6/2.0**; -12 no interpenetration > 0.2 outside contacts; -13 no limb inside set meshes; -14 arcs physical; -16 no one-frame jitter; -18 reactions at or after contact; **-19 (new) slow motion: body angular speed in τ obeys -01 when expressed per τ-frame; no body moves during holds.**
- **Camera:** QA-CAM-01 cuts exactly on the 8.3 frames; -02 aim ≤ 6°/frame (S05 ≤ 9 at the hits); -03 position ≤ 2.5 studs/frame; -04 clearance 0.6 to the set and 0.5 to actors; -05 witnesses inside NDC at 16:9, 4:3, 21:9, 19.5:9; **-06 screen direction: Battle Beast's travel reads left → right and the foe's right → left on every shot from S02 to S05**; -07 roll ±0.5° unless authored; -08 shake/punch 0 with CameraShake off or ReducedMotion; **-10 (new) the S04 splash frame (8.10–8.40): Battle Beast's torso in the lower-left third, the foe's torso in the upper-right third, the FX-SUN core between them, lens pitch ≥ 25° up.**
- **FX:** QA-VFX-01 no mesh effects, allow-listed texture ids only; -02 flashes only at 9.00 and 9.30, transparency ≥ 0.75, warm; -03 30/60/144 Hz and irregular agree within 10 %; -04 ≤ 600 particles, ≤ 3 lights, brightness ≤ 2, bloom threshold ≥ 1.25; -05 nothing of ours left after Destroy; -06 zebra ≤ 0.5 % at the hits (no white blow-out); **-07 (new) no red in any effect (no blood reading): hue of every emitter colour outside 340°–20° unless saturation < 0.35.**
- **Audio:** QA-AUD-01 ids in the bank or existing VO attributes; -02 captions only while a started line plays; -03 the hush before 9.30 (beds silent in [9.18, 9.30)); -04 one-shots within one frame.
- **Timing:** QA-FPS-01 frame patterns agree; -02 dτ/dt equals the rate map (0 in holds); -03 random-order sampling equals the forward pass.
- **Performance:** as 9.8.
- **Visual (QA-VIS):** effects-off pass at normal speed from the shot cameras; stills at every K-id, the vault crest, the apex, the splash, the roar and the final image, each beside its reference receipt.

## 11. Rules of authority (what wins)

1. Owner rules (`99 Vault Administration/Rules/`), then this brief's locked items, then 05 Build sheet (once written), then 04 Reconciliation, then the chapters, then the ledgers.
2. Newer owner rules beat older notes (for example, non-mesh VFX 2026-10-17 beats geometry-only advice; the movement pack 322 beats Loco190).
3. A measured value (G1) beats a nominal value; the build log records both.
4. When a chapter and a ledger disagree, the chapter's choice stands unless reconciliation adopts the ledger proposal with a reason.

## 12. Change control and reporting

Every deviation from a chapter or the build sheet is logged in `06 Build log.md` (date, step, id, before, after, reason). The final owner report uses **FIXED • IMPROVED • TESTED • FOUND • NEXT** and says what was verified statically, in Edit and in Play. It ends with "Press Ctrl+S, then Publish."

## Appendix A — Glossary

τ: body clock. A: arena space. R: ruins frame. K: the clash point. sB: Battle Beast's double scale. Hit-stop: frames where τ stops. Splash frame: the S04 composition matching the comic. Declared snap/skid/spin: motion exempt from a probe because the data declares it.
