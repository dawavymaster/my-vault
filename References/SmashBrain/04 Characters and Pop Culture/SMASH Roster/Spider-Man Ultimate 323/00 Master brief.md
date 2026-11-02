---
title: "Spider-Man Ultimate 323 — 00 Master brief"
tags: [spider-man, ultimate, cutscene, master-brief, update-323, cinematography, animation, r6, non-mesh-vfx]
date: 2026-10-22
status: phase-a-authority
implementation: false
---

# 00 Master brief — WEB OF MANHATTAN (323): "The Last Train"

Related: [01 Chapter plan](01%20Chapter%20plan.md) · [02 Note ledger plan](02%20Note%20ledger%20plan.md) · [03 Current cutscene teardown](03%20Current%20cutscene%20teardown.md) · [Hero record](../Spider-Man.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md)

## 0. How to use this document

This is the **authority document** for the remake of Spider-Man's T ultimate. Three phases use it:

- **Phase A (this folder):** diagnosis ([03](03%20Current%20cutscene%20teardown.md)), this brief, the [chapter plan](01%20Chapter%20plan.md) and the [note ledger plan](02%20Note%20ledger%20plan.md).
- **Phase B:** eight chapter writers expand each section of this brief into a build-ready specification (about 10,000–12,000 words each), and six ledger writers record how every animation, choreography, director and camera note in the vault applies (1,451 notes). Together they exceed the owner's 100,000-word prompt.
- **Phase C:** one Studio integrator builds exactly what this brief and the chapters specify, verifies it with the acceptance tests in section 10, and reports.

"Follow it to the dot" (owner) means: Phase C does not improvise. Where a chapter is silent, this brief decides. Where the brief and a chapter disagree, section 11 decides. A change that Phase C finds necessary (a pose that clips, a camera that cannot clear a wall) is made with the smallest possible deviation and logged in `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/build log.md` with the reason, the before value and the after value.

All times in this document are **real seconds** on the cutscene clock (0 = the server's `startedAt`). Frames are 60 fps (`frame = round(t × 60)`). Coordinates are in studs.

**Studio status (2026-10-22):** Studio closed the place after the owner's account received a one-day ban, part-way through Phase A (all live reads were already done and were re-verified offline, see [03](03%20Current%20cutscene%20teardown.md) §0). Until Studio is available again, nobody makes Studio calls: Phase B reads the game **offline** from `Archive/SmashUniverse_AutoRecovery_20261022_2145.rbxl` with `%LOCALAPPDATA%\Temp\su323anim\tools\rbxl.py` (add the tools folder to `sys.path`, `rbxl.read(path)` returns `insts, roots, proptypes`; scripts carry their code in the `Source` property; run Python with `-I`; dump to a short work folder because paths over 260 characters fail). Phase C starts only when the lead confirms Studio is back, and first re-checks that the place still matches the recovery save for every module it will touch.

## 1. The request and the governing rules

### 1.1 Owner request (verbatim, 2026-10-22)

> "the cutscene for spiderman is terrible, make it better. Write a 100k word prompt for spiderman, and then follow it to the dot, use movie scenes please. Make the animation fluid, use EVERY single animation node in obsidian vault. Every choregraphy and director note too."

How this brief answers each clause:

| Clause | Answer |
|---|---|
| "terrible, make it better" | A clean-sheet cut that fixes every measured defect in [03](03%20Current%20cutscene%20teardown.md) (pops, cut bleed, rushed follow-through, missed contacts, eight empty seconds, black opening) and gives the scene one strong spine. |
| "100k word prompt" | This brief + eight chapters (≈ 88,000 words) + six note ledgers (≈ 65,000 words). |
| "follow it to the dot" | Section 0 and the build/acceptance rules in sections 9–12. |
| "use movie scenes" | The cut is built from named film and game scenes, adapted in our own words (section 3.3 and the per-shot "Reference" lines). |
| "fluid animation" | A new runtime composer that uses quaternion poses, professional clip libraries already in the game, explicit blend windows, contact constraints and measured acceptance thresholds (sections 7, 9, 10). |
| "EVERY single animation node … every choreography and director note" | The ledger plan maps every one of the 1,451 matched notes to a shot, beat or module, or records why it does not apply ([02](02%20Note%20ledger%20plan.md)). |

### 1.2 Owner rules that bind this cut (all from `99 Vault Administration/Rules/`)

These outrank everything else in this folder.

1. **Never save or publish.** Back up every edited script to `ServerStorage.UltimateBackups/<Name>_pre323s`. Remind the owner: Ctrl+S, then Publish.
2. **Moderation:** no URLs, handles, social names, phone numbers, dating/romance, diet, self-harm or gambling words in any text or texture. Marvel/DC names are allowed.
3. **Non-mesh VFX for everything** (2026-10-17): every effect (webs, sparks, dust, streaks, rings, flashes) is ParticleEmitters, Beams, Trails or flipbooks with real 3D origins. Physical props and sets (the train, the track, the city) stay meshes.
4. **No comic treatments** (Spider-Man 317, 2026-10-20): no onomatopoeia cards, halftone, Ben-Day puffs, comic panels, caption boxes or squiggle spider-sense lines. "Regular hit effects."
5. **Webs are opaque off-white** (`SpiderWebs316`, #F2F2EE, LightEmission .04) and skin-tinted by `W.colorFor`.
6. **Never blinding white.** Key lights peak at about 2. Bloom threshold ≥ 1.25. Hit flashes are warm and two frames long; `ReducedFlashes`/`HitFlash` off give a soft vignette pulse instead.
7. **Animation:** no twitches or pops; planted feet never slide (deliberate, declared slides excepted); readable pacing with anticipation and settle time; snappy strikes (4–8 frames); flurries with real hit reactions; "boom boom bam" — short beats and hit-stops rather than slow motion.
8. **R6 crouches and kicks standard** (2026-10-17): crouches tuck the leg up into the torso (hip roll ≤ 20° when the root is more than 0.6 studs below standing); every kick has 0.15–0.3 s of whole-body anticipation, 3–6 strike frames with 30–90° of root yaw or 15°+ torso pitch change, a 2-frame contact hold and a 0.2–0.4 s recovery to a planned foot placement.
9. **Cutscene presentation:** movie-style black letterbox bars; subtitles are plain white text; the HUD and other UI are hidden.
10. **Costume integrity:** the double keeps the player's selected costume; never replace the mask or eyes; no second head under the mask.
11. **Reference-first:** read the vault, inspect actual media, keep a reference receipt per shot (source, time, review mode, what was taken, limitation).
12. **Studio safety:** at most two agents in Studio; agents never start or stop Play; no Studio calls while Studio is in Play; Edit-mode previews only, cleaned up in the same call; no game-wide `GetDescendants`; no plugin-only property writes at runtime (CollisionFidelity, RenderFidelity); no inline `--` comment mid-line.

### 1.3 Constraints from the lead (Phase A instructions)

- R6 rig through the game's own procedural pose pipeline (Motor6D transforms from baked clip data). **No uploaded Animation assets.**
- Non-mesh VFX only; **reuse existing texture ids; no new uploads** (this also rules out new mesh uploads; existing meshes may be cloned and reused).
- The camera uses a cinematic lease and returns cleanly.
- Keep the server contract: `Ultimate101:FireServer("Activate", {origin, direction})`, one damage event at `DamageAt`.
- Arena-safe: works in any map.
- Length "about 8–14 s unless the brief argues otherwise" — this brief argues otherwise (section 3.4).
- Skippable or interruptible per the existing system — the existing system has **no skip**; the cut is interruptible exactly as today (server `Stop`, actor removed, respawn, render error).

## 2. Diagnosis in one page

Full evidence: [03 Current cutscene teardown](03%20Current%20cutscene%20teardown.md). The v319 cut (26 s, damage at 16.3 s) is terrible for ten reasons, the first four measured on the live data:

1. **Pops at the strikes:** 81 frames with a joint or root rotation step over 30°/frame; a 179° hip flip at 12.03 s (the spinning heel kick), a 116° whole-body flip at 8.33 s (the zip), a 104° shoulder throw at 13.13 s. Cause: Euler-degree rows re-composed with a different decomposition than the bake.
2. **Camera whips across cuts:** five of thirteen cuts interpolate for one frame across the shot change (up to 62 studs and 125°).
3. **Rushed follow-through:** a time map that speeds every hit's recovery up by 1.36× and the finisher's aftermath by 1.2× for a second.
4. **Missed contacts:** the jab and cross end about 0.9 studs short of the head surface (1.44 studs from its centre); the brawl's bodies overlap into one silhouette.
5. **Eight empty seconds:** no contact until 8.97 s; the target is off screen through the swings; the swing camera looks up at facades with no destination in frame.
6. **A black opening** on cold clients: the readiness hold runs while the clock runs (up to 3 s).
7. **Small figures and flat light:** blue hour, red/blue suit against cool facades, wide lenses on tiny bodies.
8. **No movie moment:** generic actions, nothing staged as a recognisable film scene.
9. **Dialogue out of context.**
10. **Frame-rate-dependent effects** (hit light decay, wind streaks).

Kept from today: the server contract and HOLD310 trip, the participant-only director pattern and restore list, `SpiderWebs316`, `CinemaAudio264`, the canyon set `Spider255Assets.City`, the owner's recorded lines, the warm flash and ReducedFlashes path, letterbox and subtitles.

## 3. Creative concept

### 3.1 Logline

> Spider-Man drops into a fight on the roof of a speeding elevated train, reads his enemy's attack in slowed time, wins the brawl the hard way, and finishes it with one perfect kick — then the train runs away, and he stops it at the very end of the line with a fan of webs strung across the avenue: a web over Manhattan.

### 3.2 The idea

The previous cuts asked "what can Spider-Man do?" and answered with a list. This cut asks one question the audience understands instantly — **can he stop the train?** — and spends everything on it.

- **One moving set, one direction.** A three-car elevated train runs south down the canyon from start to finish. Everything happens on it, above it, beside it or in front of it. The train gives every shot speed (the city streams past), scale (a known-size object between towers) and geography (forward is always the nose, always screen-right in side shots).
- **Three acts with a turn in each.**
  - **Act I — The Leap (0–5.35 s):** the train, the enemy on its roof, Spider-Man high on a tower, the leap of faith, the swing, the landing.
  - **Act II — The Train Fight (5.35–17.55 s):** the standoff and a quip, the spider-sense slow motion, the exchange, **the reversal** (he is knocked off and dragged along the outside of the car), the recovery vault, the finisher (**damage at 17.00 s**). The enemy crashes onto the cab: the train goes runaway.
  - **Act III — The Stop (17.55–28.50 s):** the end of the track ahead, the run to the front, the stitching of webs to both walls, the strain, lines snapping, the stop at the edge, the exhausted hero, the final image of the web fan over the avenue.
- **The title pays off.** The final image is literally a web over Manhattan: eight strands radiating from Spider-Man at the nose of the stopped train to both canyon walls.
- **Character.** Observant (spider-sense), inventive (the city and the train's own speed become tools), quippy (the owner's five recorded lines, each placed where it means something), heroic (he stops the train even after the fight is won), never cruel (the enemy ends webbed, safe, defeated).

### 3.3 Movie and game scenes used (described in our own words)

Each borrowed idea is cited by film and scene, and adapted to two R6 bodies, a canyon set and non-mesh effects. No dialogue, music or text from these works is reproduced anywhere in the game. The per-shot "Reference" lines in section 6 point back to these ids.

| Id | Source | The idea we borrow | Where |
|---|---|---|---|
| M1 | *Spider-Man 2* (2004), the elevated-train fight | A fight carried out on the roof and outside of a speeding train; long-lens side tracking with the city streaming behind; the hero thrown off and clinging to the outside of the car as walls rush past. | S05–S10 |
| M2 | *Spider-Man 2* (2004), the train stop | The hero braced at the front of a runaway train, arms spread, webs fanned back to buildings on both sides; the strain; strands giving way one after another; the train halting at the very edge of the track; the exhausted hero. | S11–S16 |
| M3 | *Spider-Man: Into the Spider-Verse* (2018), the "leap of faith" | A hero stepping off a skyscraper into a fall filmed with the frame upside down so the city hangs overhead like a ceiling, then rotating back as he takes control and fires his first web. Held, poster-like poses. | S03 |
| M4 | *The Amazing Spider-Man 2* (2014), the Times Square spider-sense sequence | Time slows to a crawl; the camera glides at normal speed around the hero while debris hangs in the air; he reads the danger calmly; real time snaps back. | S06 |
| M5 | *Spider-Man: Homecoming* (2017), the ferry | Rapid alternating web shots stitched across a gap, each one adding strain to a structure that is coming apart. | S13 |
| M6 | *Marvel's Spider-Man* (Insomniac, 2018) and *Marvel's Spider-Man 2* (2023) | The swing camera low behind the swinger with the field of view breathing with speed; the web-yank into strike; finishers where the camera snaps to a dramatic angle and holds the contact for an instant; the superhero landing. | S04, S10 |
| M7 | *Spider-Man* (2002), rooftop perches | The hero crouched on a high ledge over the city, head turning before the body. | S02 |

Considered and **not used** (reasons are binding):

- *Spider-Man: No Way Home* (2021) multiverse team-up and Statue of Liberty scaffold: variant Spider-Men would need costume dressing that only exists server-side (`RosterWardrobe` lives in ServerScriptService) and a scaffold set that does not exist; tinted clones of the caster are the "cheap copy" look the owner rejected for the Flash. The bridge fight needs a bridge and cars the set does not have.
- *Into the Spider-Verse* comic panels, captions, onomatopoeia and halftone: removed by the owner in 317. Smear frames become short limb Trails; held poses are used; **stepped (on-twos) animation is not used** because the owner reads uneven motion as twitching.

**Evidence status (reference-first rule).** The vault holds no film footage of M1–M5 and M7. Those references are description-level, from memory, and must be labelled "memory" in receipts. The inspectable media are: *Marvel's Spider-Man 2* gameplay reveal frames (`01 Cutscenes/Cinematic Atlas/Showcase staging studies/Frames/ZRhJT2nmvA4/` and `…/Cutscene contact and continuity studies/Frames/spider-rescue-impact/`), the Marvel Rivals *Friendly Neighborhood* trailer (`04 Characters and Pop Culture/Directed Production/Character Direction/Media/sP5IMuE_wCM.mp4`, its frame sheets in `…/Character Direction/Frames/`, and the traced sheets in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 319/`), and the owner's `01 Cutscenes/References/cutscene-vfx/` quality-bar videos. Pose receipts for swings, landings, kicks and hangs must come from those files.

### 3.4 Length: 28.50 s (argued)

The lead suggested 8–14 s. This brief sets **28.50 s** because:

1. **The owner set a floor for this exact ultimate:** "at least 25 seconds" (Spider-Man makeover request, 2026-10-20), after an earlier "make it 40 seconds" (2026-10-16). No newer owner statement lowers it.
2. **Roster parity:** in `UltimateConfig101` every other hero's ultimate runs 30 s or longer (most 30–40 s: Sukuna 30, Flash 32, Gojo 38, Superman/Batman/Vader/Green Lantern 40; a few far longer: Darkseid 54, Kratos 72.5, A-Train 83.2). A 12-second Spider-Man would read as a lesser ultimate.
3. **The request is for movie scenes.** A train fight and a train stop cannot be told in 12 seconds without becoming the cramming the owner rejected on 2026-10-16.
4. **Length is not the defect.** The v319 problems are pops, empty travel and missed contacts; the 2026-10-19 rule says not to replace direction with duration — and this cut has no travel-only shots: every shot carries the train, the enemy or the stakes.

If the owner later asks for a shorter version, Act II's reversal (S08–S09, 2.9 s) and the crossing wide (S12a, 0.8 s) are the designed cut points; nothing else changes.

### 3.5 Tone, colour and light

- **Golden hour going to sunset**, the sun low and straight down the avenue ahead of the train (south). Warm key, cool sky fill, long shadows across the tracks. The suit's red reads warm, the blue reads cool, the webs read cream against the sky.
- **The enemy is lit cool** (a cool rim PointLight on the double), Spider-Man warm (a warm key), so look-alike costumes (bots often wear Spider-Man) separate.
- **Kid-friendly impact:** sparks, dust, rings, warm flashes, camera punches; no blood, no injury detail, no civilians in danger.
- **Sound:** the train is the bed (rumble, wind, motor whine rising in the runaway, brake screech in the stop); hits are punchy; the slow motion drops the world to a muffled hum; two silences frame the climaxes (the finisher contact and the stop).

## 4. World and geography

### 4.1 Coordinate spaces

| Space | Origin and axes | Used by |
|---|---|---|
| **city** | The set frame `O = CFrame.new(90000, 1600, −90000)` (same as v319). +x east, +y up (street surface y = 0), +z north. The avenue runs along z. | The city, the track, world-fixed web anchors, world cameras, every actor while not on the train. |
| **train** | Origin at `(0, ROOF_Y, zNose(t))` in city space, axes equal to city axes (no rotation; the train faces −z). `ROOF_Y = BEAM_TOP + ROOF_H`, `zNose(t)` = the city z of the nose car's front face. The roof surface is train y = 0. Car spans along +z: **Nose [0, 22.4]**, gap 0.8, **Mid [23.2, 45.6]**, gap 0.8, **Rear [46.4, 68.8]**. | Everything on or attached to the train: both fighters from 5.10 s to the end, the riding cameras, the pins, the cocoon. |
| **actor** | An actor's root position, yaw-aligned to its heading. | Follow-camera offsets only. |

Body heights: a standard R6 double has its root (HumanoidRootPart centre) 3 studs above the soles. Every height in this brief assumes scale 1; the composer multiplies actor-relative distances by the double's scale (section 9.6).

### 4.2 The set: `Spider255Assets.City` (kept)

Measured from the city heightmap (`Blender/Spider316/ult/v319/hmap.json`, 2-stud grid) and the mesh bounds:

- **Street:** road |x| ≤ 12, sidewalks to |x| = 18, y = 0. Lamp heads at x ±8.6, y 17.3. Some west/east cornices protrude to |x| = 16 at 76–106 studs high (cameras and webs must raycast them).
- **Hero blocks** (layered, detailed meshes) for |z| ≤ 400 on both sides; beyond |z| = 400 the canyon walls are the low-detail `Fill*_01_Far` meshes. **All close shots stay inside |z| ≤ 400.** Long-lens and wide shots may see the fill zone in the distance.
- **Cross streets (open gaps):** z 140..158 ("north crossing") and z −194..−178 ("south crossing"). Open sky and open road.
- **Tower for the perch:** the west block at z 360–380 rises to y ≈ 200 at x ≤ −24 (a 156-high setback sits in front of it at x −18..−22).
- **Ends:** `FarEndN` (z 890–930) and `FarEndS` (z −890..−930) close the canyon.

### 4.3 New set dressing: the elevated line and the train

Built only from meshes that already exist in the place (`ServerStorage.Monorail188Assets`, the Metropolis monorail, owner-approved art). They are **copied** (not moved) into a new streamed folder `ServerStorage.OnDemand310.Spider323Assets/Train` and `…/Track`, scaled, with an `Offset` attribute per part like the 255 convention. No upload.

| Element | Source meshes | Placement |
|---|---|---|
| Beam | `M188_MR_Beam_06/13/14/15_Concrete` + `_Steel` (straight, 92 studs long) | Centreline x = 0, **beam top `BEAM_TOP = 48.0`**, from z = +905 (inside the FarEndN face) to **`Z_END = −400.0`**, which is an open end over the street. Cross-section scaled ×1.6 to match the cars. |
| Pylons | `M188_MR_Pylons_4_Stone/Bronze/Gold` (a straight row) | Under the beam about every 40 studs, scaled so their tops meet the beam. **No pylon inside either cross-street gap.** The last pylon stands 6–10 studs short of `Z_END`, so the end is a visible cantilevered stub. |
| Cars | `M188_MR_Car_Nose_*` and `M188_MR_Car_Mid_*` (Body, Chrome, Glass, Stripe, Undercarriage) | Nose (facing −z) + Mid + Nose rotated 180° (rear), **scale ×1.6** (car ≈ 8.0 wide, 22.4 long, ≈ 10.7 tall including the undercarriage that straddles the beam), gaps 0.8. Materials as `Monorail188Server.prep` (Body/Stripe/Undercarriage SmoothPlastic, Chrome Metal reflectance .35, Glass transparency .1 reflectance .3); body colour light silver (keep the mesh grey), stripe texture kept. |

`ROOF_H` (roof surface height above the beam top) and `ROOF_HW` (half-width of the walkable flat roof) are **measured** by Phase C on the scaled car (raycasts) before any choreography is authored. Expected ROOF_H ≈ 9.4, ROOF_HW ≈ 3.2–3.8. Every train-space height in this brief is relative to the measured roof.

**Gate G1 (first Phase C task):** place one scaled car in an Edit preview next to a dressed R6 double and capture stills at 4, 12 and 40 studs under the 323 lighting. If the car reads as untextured or toy-like, adjust only scale (1.4–1.8) and colour; if it still fails, stop and report to the lead before building anything else.

### 4.4 The train's motion (authoritative)

The train moves south (−z) along x = 0. Its speed `v(t)` (studs/s) is the master clock of the world:

| Time (s) | Speed | Why |
|---|---|---|
| 0.00–7.95 | 36 (`V_C`) | Cruise. Fast against the walls 14 studs away; readable for a roof fight. |
| 7.95–8.05 | ease 36 → 3.6 | Spider-sense: the world slows (M4). |
| 8.05–8.95 | 3.6 | Slow motion holds. |
| 8.95–9.05 | ease 3.6 → 36 | Real time snaps back. |
| 9.05–17.60 | 36 (0 during hit-stop holds) | The fight. |
| 17.60–19.10 | ease 36 → 54 (smoothstep), with the lurch at 17.60 | Runaway after the cab is hit. |
| 19.10–20.60 | 54 | Runaway. |
| 20.60–22.20 | 54 → 47 (linear) | The first strands take load. |
| 22.20–22.90 | 47 → 30 (ease-out) | Full strain. |
| 22.90–23.05 | 30 → 33 | A strand snaps; the train surges. |
| 23.05–23.65 | 33 → 18 | Strain. |
| 23.65–23.80 | 18 → 20 | A second strand snaps. |
| 23.80–24.95 | 20 → 0 (ease-out, quadratic) | The stop. |
| 24.95–28.50 | 0 | Stopped. |

- `zNose(t) = Z0 − ∫₀ᵗ v` with `Z0` solved so that **`zNose(24.95) = −398.5`** (the nose stops 1.5 studs short of `Z_END`). Expected `Z0 ≈ +484`.
- The hit-stop holds (section 8.2) freeze the train with everything else.
- **The lurch (17.60):** all cars pitch nose-down 1.5° and recover over 0.35 s (smooth), the train shifts −0.3 studs in y and back. **The stop settle (24.95):** the cars surge 0.15 studs forward and return over 0.3 s.
- Derived positions to check the geography (Phase C recomputes exactly): the nose passes z = 372 (under the perch) at ≈ 3.1 s; at the landing (5.10 s) the Mid car spans z ≈ 324–346; the fighters cross the north crossing (z 140–158) at ≈ 11.0–11.8 s; the nose crosses the south crossing at ≈ 19.2 s; the stitching happens with the nose between z ≈ −265 and −340.
- **`V_C` is the one tunable speed.** The cruise value 36 may be changed to anything in 32–40 by the geometry solver (4.6); every cruise segment (0–7.95 and 9.05–17.60) uses the same `V_C`, the slow-motion level stays 10 % of `V_C`, and the runaway peak stays 1.5 × `V_C`. The stop position and the stop time never change.

### 4.5 Light (Act-wide)

From the v255 golden hour, reused: `ClockTime 17.6`, `GeographicLatitude 41` (the sun low toward −z, down the avenue), `Brightness 2.0`, `Ambient (120,105,110)`, `OutdoorAmbient (165,140,135)`, `ColorShift_Top (255,200,140)`, `ColorShift_Bottom (80,90,140)`, `EnvironmentDiffuseScale .6`, `EnvironmentSpecularScale 1`, `FogStart 0`, `FogEnd 100000`. The map's Atmosphere/Sky/Clouds are parked; the stage adds an Atmosphere (`Density .30, Offset .12, Haze 1.4, Glare .3, Color (236,182,150), Decay (110,96,150)`) and uses the default Roblox sky (no cubemap, no new texture). Post: Bloom `Intensity .3, Size 22, Threshold 1.25`; ColorCorrection `Saturation +.08, Contrast +.08, Tint (255,244,232)`. Doubles: Spider-Man warm key `PointLight (255,196,160) brightness .7 range 7` in front of the torso; the target cool rim `(120,150,255) brightness 1.0 range 7` behind the torso. At most three lights at once including the hit light. Chapter 4 owns per-shot adjustments within these bounds.

### 4.6 Geometry solving order (Phase C, done once, results written into the spec and the build log)

1. Measure `ROOF_H`, `ROOF_HW` and the nose-front stand point (gate G1, 7.4).
2. Fix the stop: `zNose(24.95) = −398.5`. Integrate the speed profile backwards to get `Z0` for `V_C = 36`.
3. Place the perch P on the west 200-high block (z 360–380) by raycast (capstone top, outer edge).
4. Solve the leap and swing (S03–S04) with g_c (60, may rise to 120) and the leap's initial velocity so that: he clears the 156 setback with ≥ 3 studs of horizontal margin; web A fires at 4.25 ± 0.10 to a raycast-valid vertical face on the **east** side (x > 0) between z 290 and 380 that is ≥ 20 studs above his hand with a clear line (starting guess: the east tower's setback face near (23.9, 185, 312), with rope shortening ≤ 12 %); he releases at 4.90 ± 0.10 and lands at **5.10 ± 0.10 on the Mid car at train (−0.4, 0, 37.0)** with a city velocity within 15 % of the train's plus at most 8 studs/s forward.
5. If step 4 has no solution, change `V_C` within 32–40 (which moves `Z0` and so the train's position under the perch) and repeat. Record `V_C`, `Z0`, P, g_c, anchor A and the landing velocity in the build log.
6. Raycast every other world anchor (web V, stitch strands) and every world camera position against the placed city and track; adjust within the shot's stated tolerances; log.

## 5. Beat sheet

| Beat | Time (s) | Purpose (what the audience must understand) |
|---|---|---|
| B0 Cold open | 0.00–0.30 | A spider-sense sting in the dark. Something is about to happen. |
| B1 The train | 0.30–1.70 | An elevated train is racing through a city canyon. An enemy rides its roof. |
| B2 The hero | 1.70–2.60 | Spider-Man, high above, has seen it. |
| B3 The leap | 2.60–4.20 | He commits: a leap of faith off the tower. |
| B4 The arrival | 4.20–5.35 | One web, one swing, a landing on the moving train. |
| B5 The standoff | 5.35–8.00 | The two face off on the roof; he jokes; the enemy attacks. |
| B6 The sense | 8.00–9.25 | Time slows; he sees the punch coming and slips it. |
| B7 The exchange | 9.25–12.75 | He out-fights the enemy and launches them into the air over an intersection. |
| B8 The reversal | 12.75–14.55 | The enemy hits back from above; Spider-Man is knocked off and dragged along the outside of the train. |
| B9 The vault | 14.55–15.95 | He uses a passing wall and the train's own speed to fling himself back up and over. |
| B10 The finisher | 15.95–17.55 | Web-yank, flying kick (**damage at 17.00**); the enemy crashes onto the cab. |
| B11 The runaway | 17.55–19.10 | The cab sparks, the train surges, and the track ends ahead. |
| B12 The run | 19.10–20.65 | He races to the front, pins the dazed enemy, drops onto the nose. |
| B13 The stitch | 20.65–22.25 | Web after web to both walls. |
| B14 The stop | 22.25–25.25 | Strain, strands snapping, the train halting at the very edge. |
| B15 The edge | 25.25–26.55 | Silence, exhaustion, the drop below; the enemy cocooned. |
| B16 The web | 26.55–28.50 | The final image: a web over Manhattan; the quip; fade. |

## 6. Shot list

Conventions for every shot:

- **Lens** is vertical field of view in degrees (Roblox `FieldOfView`, vertical). The letterbox bars cover 10 % of the screen height top and bottom; compose inside the remaining 80 %.
- **Camera rigs:** `keys` (position and aim keyed in a space, Catmull–Rom between keys, the stated easing per segment), `follow` (an offset from an actor in that actor's yaw frame, the actor sampled `lag` seconds in the past — deterministic, frame-rate independent, scrubbable), `orbit` (angle/radius/height keyed around an actor or point).
- **Screen direction law:** from S05 to S16, every side-on camera sits on the **east** side (x > 0) looking west, so the train's travel (−z) is **left to right** on screen, Spider-Man is screen-left of the enemy until the vault, and the finisher sends the enemy to screen-right. Shots looking along the track (north or south) are neutral and may be used between side angles. No west-side angle is allowed after S04.
- **Clearance:** the lens keeps ≥ 0.6 studs from any city/train/beam surface and ≥ 0.5 studs from any actor part over the whole swept path (sampled at 240 Hz), unless the shot says otherwise.
- **Shake:** impulse-only, decaying, respecting `CameraShake` (off → none) and `ReducedFlashes` (×0.4). No continuous random shake except the declared S14a handheld drift.
- **Information** is the one thing the shot must deliver; if it fails, the shot fails acceptance.

### S00 — Cold open (0.00–0.30)

- **Picture:** black, letterbox already in place.
- **Audio:** spider-sense sting at 0.05 (a short high shimmer: `B.shimmer` at 0.5 volume, speed 1.3) and the train rumble bed fading in from 0.10.
- **Readiness:** if the set or train are not ready, black continues up to **1.00 s** maximum while the clock runs; S01 then fades up from black over 0.20 s. After 1.00 s the scene plays regardless (fallbacks, section 9.8).
- **Information:** something is about to happen (sound only).

### S01 — The Line (0.30–1.70) · Reference M1

- **Rig:** `keys`, space **city**. Position (2.5, 66.0, 300.0) at 0.30 → (2.5, 65.6, 303.5) at 1.70 (linear: a slow drift back). Aim: the target's chest with lag 0.08 s. Lens 12° → 14° (ease-in-out). Roll 0.
- **Subject:** the train racing toward the lens down the canyon (nose ~170 → 120 studs away), the target standing on the **Mid** car's roof braced against the wind, the towers compressed by the long lens, the low sun behind the camera lighting the train's face. The far background is the low-detail fill zone (z > 400); at this distance it should read as skyline. If the review finds it flat, the only allowed alternate is a side-on pass-by from the east at z ≈ 380 (the train crossing left to right with hero-zone facades behind), same times.
- **Action:** target: wind-braced stance (TacPack `StanceA` loop at 0.8 speed, torso pitched 8° forward into the wind, a slow head turn left-right scanning at 0.9–1.5 s). Spider-Man: not in frame (he is on the perch).
- **VFX:** heat-shimmer-free; a few dust motes and wind streak particles along the roof edge (sparse, `TimeScale` 1); faint sparks where the undercarriage meets the beam (≤ 8/s).
- **Audio:** rumble bed rising; wind.
- **Information:** an elevated train in a city canyon, at speed, with an enemy on top.

### S02 — The Perch (1.70–2.60) · Reference M7, vault SM2 reveal frame 120 s

- **Rig:** `keys`, city. Spider-Man crouches on the parapet corner of the west tower at **P = (−24.5, ≈200, 372)** (Phase C raycasts the capstone top and outer edge), facing east-south-east into the canyon. Camera behind-right of him at P + (−3.2, +1.1, +3.4) at 1.70 → P + (−2.6, +1.5, +2.8) at 2.60 (a 0.8-stud push and a small rise), aim at a point 1.5 studs above his head offset 6 studs toward the canyon, then blending (2.20–2.60) to his torso. Lens 50°. Roll 0.
- **Subject:** his silhouette on the left third; the canyon dropping away on the right; far below, the train's roof sliding into frame from the north.
- **Action:** `PERCH_CROUCH` (owner crouch standard: root dropped, thighs tucked into the torso, feet planted hip-width on the capstone, right hand on the capstone edge). 1.85 head snaps down toward the train (head leads; shoulders follow 4 frames later; Neck yaw 35°, pitch −25°). 2.20–2.50 he rises into `LAUNCH_COIL` (root up 0.9, arms swing back, weight forward over the toes, right hand leaves the stone at 2.25). Breathing noise layer on the torso (0.8° at 0.4 Hz) during the hold.
- **VFX:** a few motes drifting past the lens (depth); wind flutter of nothing (no cloth on R6).
- **Audio:** wind high up; the rumble far below; a cloth rustle at 2.20.
- **Information:** Spider-Man, very high, has seen the train.

### S03 — Leap of Faith (2.60–4.20) · Reference M3

- **Rig:** `keys`, city. The frame is **upside down** (roll 180°) from the first frame. Camera starts at P + (−4, +6, +5) looking at him and past him down into the canyon (pitch never steeper than 70° down); it falls with him at 85 % of his vertical speed so he pulls away below, staying 6 → 14 studs from him. Aim: his torso plus 2 studs along his velocity. Lens 58° → 64°. **Roll:** 180° held until 3.85, then 180° → 0° by 4.20 (smootherstep), rotating about the view axis with an explicitly authored up-vector (no look-at singularity).
- **Subject:** in the inverted frame the street and the train are at the top like a ceiling, the sky at the bottom; he "rises" into the city.
- **Action:** 2.65 he steps off (last contact: right toe on the capstone at 2.70) and pitches forward. 2.70–3.30 rotation into `SWAN` (arms spread wide, back arched, head up, legs together and straight — no scissoring), held 3.30–3.60 as a poster pose with only wind micro-motion. 3.60–4.10 he tucks toward head-down, brings the left arm forward and up toward the coming anchor. Root: ballistic with **cinematic gravity g_c = 60 studs/s²** (documented film gravity; the solver in 4.6 may raise it to at most 120), starting guess initial velocity (+9, +4, −4); he clears the 156 setback with ≥ 3 studs of horizontal margin. The train passes beneath him during the fall (the nose passes z 372 at ≈ 3.1 s).
- **VFX:** wind streaks along his body (speed-based), a few motes; no trail.
- **Audio:** the wind rises with speed; the rumble passes below; at 3.30 the mix thins to the wind alone (the held pose); at 3.85 a whoosh as the frame rights.
- **Information:** he commits; the height; the train under him.

### S04 — The Swing (4.20–5.35) · Reference M6, Rivals trailer 18.3–19.3 s (traced sheet)

- **Rig:** `follow` Spider-Man, city space: offset behind and below in his velocity frame (−0.0, −3.0, +9.0), lag 0.10 s; at 4.95–5.20 the offset blends to (0.8, 2.4, 7.0) in **train** space behind his landing point (the camera lands with him). Aim: his torso; 4.25–4.45 the aim blends 30 % toward the web anchor so the anchor is in frame; from 4.70 30 % toward the Mid car's roof ahead (his landing spot). Lens 62° → 74° with his speed (map 40–90 studs/s to 62–74), back to 60° by 5.30.
- **Action:** 4.25 **web A** from the **left** wrist to an east-side facade anchor solved in 4.6 (a raycast-valid vertical face ≥ 20 studs above his hand, clear line; starting guess the east tower setback face near (23.9, 185, 312)); stick 4.35; taut 4.40. 4.40–4.90 the pendulum (simulated with g_c, rope shortening ≤ 12 %): left arm straight up the line, right arm out for balance, legs together swept back on the downswing, a knees-up tuck at the bottom (≈ 4.65), the reach at the release. 4.90 release (`snap`); 4.90–5.05 one forward tuck flip; **5.10 lands** on the **Mid** car roof at train (−0.4, 0, 37.0), behind the target, in `THREE_POINT_LAND` (right hand and both feet down, left arm back, head up), arriving with a forward relative velocity that becomes a **declared skid** of 1.2 studs toward −z (to z 35.8, 5.10–5.25) with sole and palm sparks and dust; 5.25–5.35 the hold.
- **Velocity match:** at 5.10 his city velocity must be within 15 % of the train's (36 south) plus at most 8 studs/s relative.
- **VFX:** web A (fire, stick splat on the facade, tension, snap whip); wind streaks; landing dust + sparks under the hand and soles (non-mesh); small roof dust ring.
- **Audio:** `zip` at 4.25, `rope` at 4.40, `whoosh` at 4.90, `thud` + `dirt` at 5.10, a short skid scrape (`sawScrape` at low volume, speed 1.6) 5.10–5.25.
- **Information:** he arrives on the moving train, in control.

### S05 — "Rooftop fight? Real original." (5.35–8.00) · Reference M1

- **Rig:** `keys`, train space. One continuous move: from over Spider-Man's left shoulder (behind him, +z side) to a side-on view from the east. Start: Spider-Man's root + (−1.3, +1.4, +3.6); end: (12.5, 2.4, z_mid) where z_mid is the midpoint between the fighters (lag 0.15 s). The path is an arc around z_mid at radius 9 → 13, height 1.8 → 2.4 above the roof, angular speed eased (slow-in, slow-out). Aim: the target's chest, drifting to the midpoint by 7.40. Lens 40° → 36°.
- **Action — Spider-Man:** 5.35–5.60 rises from the landing into `READY` (Spider316_Idle base, torso pitched 6° into the wind); 5.30 **DLG_01 "Rooftop fight? Real original."** (2.69 s, ends 7.99); 6.20–6.50 a wrist flick (right forearm rotates, a small shake out); 7.00 a head tilt (Neck roll 8°).
- **Action — target (front half of the Mid car, train z ≈ 26):** 5.40–6.00 turns 180° in place with two pivot steps (plant the left foot, pivot, plant the right) to face him; 6.00–6.60 `StanceA`; 6.60 and 6.95 two advancing steps (planted, no slide; root to z ≈ 28.5, 7.3 studs from him); 7.30–7.75 the wind-up of a **lunging strike** (TacPack `Slash1` played from 0.00, the right arm cocked, weight loaded on the back foot); 7.75 the lunge launches (front foot pushes; it plants at z ≈ 31 at 7.85, inside the slow motion). Positions are the blocking map in 7.5.
- **VFX:** wind streaks along the roof edges both sides; motes; the city streaming past.
- **Audio:** the rumble bed; wind; the line; cloth at 5.40; footsteps on metal at 6.60 and 6.95 (`thud` at 0.25, speed 1.8).
- **Information:** the opponent, the distance, the threat.

### S06 — Spider-Sense (8.00–9.25) · Reference M4

- **The slow motion (authored, not a clock warp):** from 7.95 to 9.05 the train runs at 10 % (section 4.4), the target's `Slash1` plays at 0.1× speed, particles run at `TimeScale` 0.1, and Spider-Man's own motion is authored slow. The **camera moves at full speed.**
- **Rig:** `orbit` around Spider-Man's head on his **east** side (never between the fighters), train space: start at azimuth 35° from his facing toward his right (an east-front three-quarter of his face) at radius 3.2, height +0.3; sweep 75° to azimuth 110° (just behind his east profile) at radius 3.6, height +0.8; ease in-out over 8.00–9.00; at 9.00–9.25 a gentle settle into a profile two-shot (the target's arm entering frame right). The lens stays ≥ 0.5 studs from the target's arm and body throughout. Aim: his head plus 0.4 studs toward the fist. Lens 38° → 34°. Depth of field: focus on his head, `InFocusRadius` 1.5, far intensity .25 (the fist and the target soft behind him until 8.9, then focus pulls to the fist).
- **Action:** 8.15–8.55 his head turns slowly toward the coming fist (Neck yaw 40°, eyes-first read through the head), 8.55–9.00 his body begins a **lean-back slip** to his left (west, away from the camera side; about 14° of lean and 12° back — chapter 2 sets the signs from 9.5), his right shoulder dropping back — slow, graceful, readable. **9.00–9.05 real time snaps back**; the fist whips past his head at **9.10** with 0.5 studs of air between the fist and the head surface (it crosses between his face and the east camera for a few frames); he completes the slip (9.05–9.25) with weight on the left foot, his root 0.9 studs west of where it was.
- **VFX:** a single soft **sense ripple** at 8.02 — a pale, low-alpha ring (`VFX_shockwave_ring`, transparency ≥ .75, warm white) expanding from his head once; dust motes and wind streaks hang in the air (TimeScale 0.1), then resume; a short blur trail on the fist at 9.05–9.12 (Trail, 0.06 s life).
- **Grade:** saturation −0.25 and the vignette tightening (to .45) from 7.95 to 9.0, released by 9.15.
- **Audio:** every bed ducks to 20 % and is low-passed in feel (swap to `B.airyHum` at .25, speed .6) from 7.95; at 9.05 a hard `whoosh` (speed .8) and the full mix returns. Heartbeat id is a named gap (nil) — do not invent one.
- **Information:** he sees everything; he is faster than the enemy.

### S07 — The Exchange (9.25–12.75) · Reference M1, M6; Rivals trailer 14.8–16.9 s

- **Rig:** `keys`, train space, side-on from the east. Position (11.5, 2.6, z_mid) with z_mid lagged 0.15 s; aim at the midpoint at chest height (y 3.0). Lens 30° (long lens, the west facades and the north crossing compressed behind them). 10.95–11.80: tilt up and dolly back 2 studs to follow the launched target (aim blends to the target's chest), lens 30° → 40°. 11.80–12.75: settle with both in frame (Spider-Man crouched low, the target at the top of the arc).
- **Action:** **DLG_02 "Little too slow!"** at 9.15 (2.04 s). The target recovers from the miss into a guard (`BlockStart` 9.25–9.35, then `BlockIdle`).
  - **Jab** (Spider316_M1 from 9.30, contact **9.40** on the guard): the target's guard recoils (block impact), slides back 0.3 studs.
  - **Cross** (Spider316_M2 from 9.59, contact **9.70** on the guard): the target slides back 0.3 studs.
  - **Spinning back heel** (owner kick standard): anticipation 9.95–10.24 (weight onto the left foot, torso coils away, arms load, kicking leg chambers), Spider316_M3 from 10.24, contact **10.40** on the target's guarded forearms (2-frame hold) — **the guard breaks** (`BlockBreak` + HitPack `Medium1`); recovery to a planned stance by 10.70.
  - **Web-pull:** 10.70 right-wrist web into the target's chest (Spider316_WebPull from 10.60), stick 10.75, **yank 10.85** — the target stumbles toward him (HitPack `Light2` forward lurch + one step).
  - **Two-hand web uppercut:** anticipation crouch 10.95–11.13, Spider316_M4 from 11.13, contact **11.25** under the target's chin/chest (2-frame hold) — the target is **launched up** (HitPack `Heavy1`, then an airborne arc: up 18 studs/s, back 2.5 studs toward the nose, apex 4.5 studs above the roof at 11.75). The fighters are over the **north crossing**: open sky behind the launch.
  - 11.55–12.75 Spider-Man stays low (`READY_LOW` crouch, owner standard), head tracking the target, coiling to spring after them.
- **VFX:** small spark puffs on the two block impacts; a medium hit stack (flare, ring, sparks, dust) on the heel and the uppercut; limb Trails (smear) on the heel 10.24–10.52 and the uppercut 11.13–11.33; the web-pull line (fire, stick, yank vibration, release 11.00).
- **Audio:** `punch` 9.40 (.6), `punch2` 9.70 (.65), `whoosh` 10.24, `punch3` + `body` 10.40, `zip` 10.70, `rope` 10.85, `punch3` + `whooshSlam` 11.25, cloth at 11.55.
- **Information:** Spider-Man out-fights the enemy and puts them in the air.

### S08a — The Hammer (12.75–13.40) · Reference M1

- **Rig:** `keys`, train space, side-on east, continuing S07's axis at a slightly wider lens: (12.5, 3.2, z of Spider-Man − 1.0), aim between them, lens 42°.
- **Action:** at the apex the target turns over (11.75–12.40), raises both fists overhead (`HAMMER_RAISE` 12.40–12.80) and drops onto Spider-Man, who is just starting to spring: a **double-fist hammer** strike 12.80–12.95, **contact 12.95** on his shoulders/upper back (2-frame hold). Spider-Man takes it: HitPack `Heavy2` from its impact frame, his root thrown east (+x) at ≈ 16 studs/s and down; he crosses the roof's east edge at 13.15; his **left hand catches the edge at 13.30** (hand contact C-16). The target lands on the roof at 13.25 (MovePack `Land` from its impact frame, a planted crouch).
- **VFX:** medium hit stack on his back; a dust puff where his body scrapes the roof edge.
- **Audio:** `heavySwing` 12.80, `punch3` + `body3` 12.95, `thud` 13.25, a metal scrape (`sawScrape` .3, speed 1.4) 13.15–13.35.
- **Information:** the enemy hits back hard; Spider-Man goes over the side.

### S08b — Dragged (13.40–14.55) · Reference M1

- **Rig:** `keys`, train space, low on the car's east side near its rear: (5.6, −4.6, z_hand + 6.0) looking forward along the side (toward −z), ultra-wide lens 80° (speed), slight roll 4° (authored, constant). Aim: his head and hand; the target's silhouette appears at the top of frame at 14.0.
- **Action:** Spider-Man hangs by the left hand from the roof edge, body along the car side, angled back 35° by the wind (in train space the wind blows toward +z at the train speed), legs trailing together (no scissoring), a damped sway (secondary, settles in 0.5 s); 13.90 his right hand reaches for the edge and misses, 14.30 pulls back to fire. The target rises (13.25–13.60), steps to the edge (13.75 left, 14.05 right, planted), and lifts the right foot to **stomp his hand** (wind-up 14.20–14.50).
- **VFX:** heavy wind streaks along the car side; facade windows streaming past; sparks at his toes when they brush the undercarriage (two short bursts).
- **Audio:** the wind loud; the rumble close; the target's footsteps.
- **Information:** he is in real danger; the train's speed is the threat.

### S09 — The Vault (14.55–15.95) · Reference M6, M1

- **Rig:** `follow` Spider-Man in train space, east-rear three-quarter: offset (9.5, 1.0, 7.5) rising to (9.5, 7.0, 7.0) with his arc (lag 0.12 s), aim at his torso, lens 55°. The target stays in frame.
- **Action:** 14.55 **web V** from the **right** wrist **back and up to the west facade behind** (anchor ≈ city (−17.9, 100, his city z + 30); Phase C raycasts; the line crosses over the roof **north of the target** with ≥ 1 stud clearance from every part of the target). **DLG_04 "Heads up!"** at 14.60 (0.91 s). Stick 14.63; the train carries him away from the anchor and the line goes **taut at 14.70**. 14.72 he lets go of the edge; **14.75 the stomp lands on empty metal** (sparks). 14.72–14.95 the line hauls him up the car's side: two climbing steps on the side wall (MovePack `Climb`, feet contacts at 14.80 and 14.90). 14.95 he clears the edge and rises backward in an arc over the roof (north-west, up). **15.20 release** (`snap`, the line whips back to the wall). 15.20–15.55 a back-tuck somersault (one rotation, legs together). **15.60 lands** on the roof about 10 studs north of the target (train z ≈ 42, at least 1 stud from the car gap), facing south, in `READY_LOW` (owner crouch standard), feet planted.
- The target misses the stomp (stumble 14.75–15.0), looks up at him passing over (Neck aim 14.90–15.40) and starts turning (15.70).
- **VFX:** web V (fire, stick splat on the west wall, taut, snap whip); sparks at the stomp; limb Trails on the somersault; landing dust.
- **Audio:** `zip` 14.55, `rope` 14.70, `clang` 14.75 (stomp on metal), `whoosh` 15.20, `thud` 15.60.
- **Information:** he turns the train's speed into a weapon and gets behind the enemy.

### S10a — The Yank (15.95–16.80) · Reference M6 (web-yank into strike)

- **Rig:** `keys`, train space, east-front three-quarter: (8.5, 2.2, z_target − 4.0) → (8.8, 2.4, z_target − 3.0), aim at the midpoint, lens 48°.
- **Action:** the target finishes turning to face him (15.70–16.15, pivot steps). **16.05 twin webs** from both wrists into the target's chest (stick 16.10). **16.20 yank:** both arms pull back, his torso leans back 18°, the target is jerked off balance toward him and staggers two steps (16.20–16.55, HitPack `Light1` + steps; root from train z ≈ 32 to ≈ 34). He runs two steps (right 16.30, left 16.45; from z ≈ 42 to ≈ 39), **springs at 16.60** (last contact: left toe, 5 studs from the target), tucks (16.60–16.80). The twin lines release at 16.80 (plain release, 0.12 s fade).
- **VFX:** the twin lines with yank vibration; footstep dust; smear Trails from 16.60.
- **Audio:** `zip` ×2 at 16.05 and 16.09, `rope` 16.20, cloth 16.30, `whoosh` 16.60.
- **Information:** he pulls the enemy into the finishing blow.

### S10b — The Finisher (16.80–17.55) · Reference M6 (finisher camera)

- **Rig:** `keys`, train space, low east-front three-quarter of the contact point K (the target's chest at contact): start K + (5.5, −0.6, −4.0) at 16.80, **push-in** to K + (3.4, −0.4, −2.4) arriving **exactly at 17.00** (ease-in cubic: the "snap"); hold through the 3-frame hit-stop; 17.05–17.55 pull back 4 studs and pan with the flying target (aim lag 0.08 s). Lens 44° with the punch (FOV −12 % at 17.00 decaying over 0.25 s).
- **Action:** 16.80–17.00 he extends from the tuck into the **two-foot flying kick** (`FLYING_KICK_EXT`: both legs straight, together, soles forward; torso back at 35° as counterweight; arms swept back), **contact 17.00 — DAMAGE** (both soles on the target's chest, 3-frame hold). The target: HitPack `Middle` from its impact frame, then a flat launch toward the nose (≈ 33 studs/s forward relative to the train, 9 up, half a tumble) from train z ≈ 34, over the car gap, and **slams onto the Nose car's roof at 17.50** at z ≈ 19 (on the back, HitPack `DownedHit` from its impact frame, a declared 3-stud skid to z ≈ 16 by 17.65). Spider-Man rotates out of the kick and lands in `THREE_POINT_LAND` on the Mid car at 17.25–17.30.
- **VFX:** the big hit stack at K at 17.00: warm 2-frame flash (or vignette pulse), flare, shock ring, sparks (scale 1.45), a warm PointLight peaking at 2 for 0.3 s; the camera punch and trauma 0.55; at 17.50 a second burst on the nose roof (metal sparks, dust); limb Trails on the kick.
- **Audio:** **hush** (beds out 0.12 s before 17.00), `punch3` 1.0 + `cracky2` .8 + `deepBoom` .8 + `sub` .6 at 17.00; `clang` + `debris` at 17.50.
- **Information:** the decisive blow lands, exactly when the server applies the damage.

### S11a — Runaway (17.55–18.25) · Reference M2

- **Rig:** `keys`, train space, low on the nose roof's front-left looking back along the train: (−2.0, 1.2, 7.0), aim (0, 2.0, 30), lens 58°. The camera rides the lurch (the car's pitch applies to it).
- **Action:** the target lies dazed in the mid-foreground at z ≈ 16 (DownedHit end pose with a 40 % `Stunned` upper-body layer: the head lolls). **17.60 the lurch:** sparks burst from the cab seams under the target, the cars pitch, the train surges. Spider-Man rises on the Mid car (17.55–17.95), looks forward (head first, 17.95).
- **VFX:** cab sparks (two bursts, then a 20/s trickle until 19.1); wind streaks double in rate.
- **Audio:** `arcing` at 17.60, `discharge` at 17.62, the motor whine bed (`servo`) rising in pitch 17.60–19.10.
- **Information:** the impact broke something; the train is out of control.

### S11b — End of the Line (18.25–19.10) · Reference M2

- **Rig:** `keys`, city. A fast push down the track ahead of the train: (0, 58, −240) at 18.25 → (0, 55, −352) at 19.10 (ease-out), looking south along the beam (pitch −8°), lens 54° → 48°.
- **Subject:** the beam running ahead and **ending** at z −400 over the street, the last pylon, the 48-stud drop, `FarEndS` far beyond in haze.
- **Audio:** **DLG_03 "Got a plan. Mostly."** at 18.45 (1.88 s), over the reveal; the whine climbing.
- **Information:** the track ends; the train will go over.

### S12a — The Crossing (19.10–19.90)

- **Rig:** `keys`, city, in the **south crossing** on the east side: (70, 40, −186) looking west at (0, 55, −195); a slight pan following the nose (lead 20 studs). Lens 60°.
- **Subject:** the train bursting across the open intersection span left to right, sparks trailing from the cab, a small figure (Spider-Man) running along the Mid car's roof toward the front.
- **Information:** scale and speed; he is going for the front.

### S12b — To the Front (19.90–20.65)

- **Rig:** `follow` Spider-Man, train space, side-on east: offset (10.5, 3.2, 0), lag 0.10 s, aim his torso + 2 studs ahead, lens 45°.
- **Action:** he started running at 19.00 (off screen; the movement pack's Run2 legs, accelerating, arms pumping), crossed the car gap at ≈ 19.80, and at 19.90 runs on the Nose car's rear section (train z ≈ 21). **19.95 web Z** from the **right** wrist to the nose's front roof edge (train (0, 0, 0.5)); he **zips** forward low over the roof (Spider316_Zip, 19.97–20.30), passing over the lying target, and at **20.12 fires one pin shot** from the left wrist onto the target's chest (the shot line releases, leaving a splat that holds them down until the cocoon). **20.30 he lands on the front edge**, drops over it with his hands on the edge behind him, and sets his feet on the nose front, back to the windshield, facing south: `TS_BRACE` by **20.60** (see 7.4 for the measured stand point).
- **VFX:** web Z (fire, stick, taut, release on arrival); the pin splat; landing dust; wind streaks.
- **Audio:** footsteps (run), `zip` 19.95, `zip2` 20.12, `goo` at the splat, `thud` 20.30.
- **Information:** he secures the enemy and takes the front of the train.

### S13 — The Stitch (20.65–22.25) · Reference M5, M2

- **Rig:** `keys`, train space, **in front of the nose looking back**: (0, Y_SP + 0.5, −9.0) → (0, Y_SP + 0.3, −8.0), where Y_SP is his chest height in train space; aim his chest; lens 50° → 46°. The classic train-stop frame: the hero, arms spread, the train behind him, the strands fanning back to both walls.
- **Action:** eight web shots, alternating, each a sharp arm snap from `TS_BRACE`: **R1 20.70, L1 20.90, R2 21.10, L2 21.30, R3 21.50, L3 21.70, R4 21.90, L4 22.10** (fire; R = right wrist to the east wall, L = left wrist to the west wall), each sticking 0.08 s later on the passing facade at y 55–85 (raycast-valid vertical faces). Each line goes taut 0.3–0.4 s after sticking as the train carries him past its anchor; each taut moment jerks that arm back (2–4° shoulder recoil) and the train sheds speed (54 → 47).
- **VFX:** eight lines (≤ 16 cap respected) fanning back; splats on the walls; sparks begin under the nose at 21.8.
- **Audio:** `zip2` per shot (speed spread), `goo` per splat, `rope` per taut; the screech bed (`sawScrape` .25) starts at 21.80.
- **Information:** his plan: a web brake.

### S14a — Strain (22.25–23.05) · Reference M2

- **Rig:** `keys`, train space, close front: (0.6, Y_SP − 0.3, −4.5), aim his chest, lens 34°. The only allowed handheld drift in the cut: smooth noise ≤ 0.25° at 0.7 Hz, no jitter.
- **Action:** `TS_STRAIN`: arms dragged back and out by the taut strands, torso arched back against the windshield, head bowed, shoulders trembling (noise layer 0.6° at 9 Hz on Root and both shoulders), feet braced with a **declared slide** of 0.4 studs. **22.90 strand L1 snaps** (the line whips back toward its wall); his left arm flies back and out (22.90–23.00); the train surges (section 4.4). **23.00 he re-fires L5** (left).
- **VFX:** strands thinning and vibrating (yank); the snap whip; brake sparks pouring from under the nose (≤ 60/s).
- **Audio:** screech bed at .45; `whipSwish` at 22.90; `zip2` 23.00; strain on `rope` (looping one-shots every 0.2 s at .25).
- **Information:** it is costing him everything.

### S14b — The Fan (23.05–24.10) · Reference M2

- **Rig:** `keys`, city, high on the east side near the end of the line: (14.0, 64.0, −372.0), aim at the nose with lag 0.1 s, lens 48° → 52°. (Raycast the cornices; keep 1 stud from the wall.)
- **Subject:** the whole train decelerating toward the camera, the fan of eight strands from his hands back to both walls, the sparks.
- **Action:** **23.65 strand R1 snaps**; the train keeps sliding; **23.75 he re-fires R5** (right) and holds — eight strands again.
- **Information:** the size of what he is holding; still not enough.

### S14c — The Stop (24.10–25.25) · Reference M2

- **Rig:** `keys`, city, low at the beam end: (2.0, 49.5, −404.0) looking north up the beam at the coming nose; aim blends from the nose front to his chest; lens 40° → 44°. The nose stops 5.5 studs from the lens.
- **Action:** the nose fills the frame as it slows; his silhouette straining at its front; **24.95 the stop** (1.5 studs from the end); the settle surge 24.95–25.25; he does not move for the length of the settle.
- **VFX:** sparks die out by 25.1; a last puff of dust off the beam end drifting down.
- **Audio:** **hush at 24.83** (everything out); 24.95 a single deep `thud` (.7, speed .7); 25.00 `steam` (.35) — the release.
- **Information:** he did it — at the very edge.

### S15 — The Edge (25.25–26.55)

- **Rig:** `keys`, city, below and beside the beam end: (−5.0, 46.0, −401.5), looking up at him, the drop to the street visible in the lower frame, lens 58°, a 0.6-stud push.
- **Action:** 25.30 his arms drop; the strands lose tension and sag (tension 1 → 0 over 0.3 s, then gravity sag); he slumps forward, hands to knees (`SLUMP`, TacPack `HurtIdle` torso and arms over planted legs) 25.50–26.20; **25.60 the cocoon** wraps the pinned target on the roof (`W.cocoon`, life to the end); **DLG_05 "That should hold. Nice view, though."** at 26.05 (2.35 s, ends 28.40) — on "That should hold" he looks back up over his shoulder at the cocooned enemy (26.10–26.50); 26.30–26.55 he straightens.
- **VFX:** the strands sag; dust motes; nothing loud.
- **Audio:** wind; distant city; the line.
- **Information:** exhausted, safe, wry.

### S16 — Web of Manhattan (26.55–28.50)

- **Rig:** `keys`, city, the final crane in front of the train looking north: (0, 62, −420) → (0, 90, −432) (ease-out over the whole shot), aim (0, 58, −385) → (0, 66, −365), lens 44° → 48°. The low-detail fill walls south of z −400 stay out of frame (at most the outer 5 % at the very end); chapter 1 verifies at 16:9 and 4:3.
- **Subject:** the stopped train at the end of the track, Spider-Man standing at its nose, **eight strands radiating from him to both canyon walls** like the spokes of a web, the cocoon on the roof, the avenue receding north in warm haze.
- **Action:** he stands in `HERO_EASE` (weight on one leg, relaxed arms); on "Nice view, though" (≈ 27.20) he turns his head out to the city; **27.40 a relaxed two-finger salute** toward the camera; settles.
- **Fade:** cover from **28.00** to black at 28.50 (`returnCover = 28.00`); letterbox and subtitles go with the fade; the director restores at ≥ 28.15 under black.
- **Information:** the payoff image; the title; the character.

## 7. Choreography spine

### 7.1 Both bodies over time

"Support" lists what carries weight. "Root owner" says which track moves the root (one owner at a time). Clip names refer to section 9.4.

| Time (s) | Spider-Man: support / root owner / source | Target: support / root owner / source | Contacts (section 7.3) |
|---|---|---|---|
| 0.00–2.65 | Both feet + right hand on the perch / keys (city) / `PERCH_CROUCH`, breathing, head snap 1.85, rise 2.20 | Both feet on Mid roof / keys (train) / `StanceA` 0.8×, wind lean | C-01, C-02 |
| 2.65–2.70 | Right toe push-off / keys | — | C-03 |
| 2.70–4.40 | Airborne / ballistic (g_c 60) / keys `SWAN`, tuck | Same | — |
| 4.40–4.90 | Web A / pendulum (city) / Spider316_Swing + keys | Same | W-A |
| 4.90–5.10 | Airborne / ballistic / tuck flip keys | Same | — |
| 5.10–5.35 | Right hand + feet on the Mid car, declared skid 1.2 / keys (train) / `THREE_POINT_LAND` | Same | C-04 (slide) |
| 5.35–8.00 | Feet planted / keys / Spider316_Idle + flick + tilt | Feet: pivot turn, steps 6.60, 6.95 / keys / turn keys, `StanceA`, walk steps, `Slash1` wind-up | C-05..C-08 |
| 7.75–9.10 | Feet planted, slow lean / keys (slow) | Lunge: front foot plant 7.85 / keys / `Slash1` at 1× then 0.1× then 1× | C-09 (near-miss) |
| 9.25–10.70 | Planted stance, steps forward with jab/cross / clips M1, M2, keys, M3 | Guard / `BlockStart`, `BlockIdle`, block impacts, `BlockBreak` + `Medium1` | C-10..C-12 |
| 10.60–11.55 | Planted / WebPull, crouch keys, M4 | Stumble step / `Light2` → `Heavy1` → airborne (train ballistic) | W-P, C-13 |
| 11.55–12.95 | Crouched planted / keys `READY_LOW` | Airborne arc, turn over, `HAMMER_RAISE`, strike | — |
| 12.95–13.30 | Knocked: airborne sideways / ballistic (train) / `Heavy2` | Lands 13.25 / `Land` | C-14 (hit), C-15 |
| 13.30–14.72 | Left hand on the roof edge / hand constraint (root hangs from the hand) / hang keys + wind sway | Feet planted, steps 13.75, 14.05, stomp wind-up | C-16 (hand), C-17, C-18 |
| 14.72–15.20 | Web V + side wall (feet 14.80, 14.90) / pendulum in city space blended into train space / `Climb` + keys | Stomp lands 14.75 (on metal), stumble | W-V, C-19, C-20 |
| 15.20–15.60 | Airborne / ballistic (train) / back-tuck keys | Looking up, turning 15.70 | — |
| 15.60–16.60 | Feet / keys / `READY_LOW`, twin fire, yank lean, two run steps | Turn, stagger steps / `Light1` + steps | W-Y1, W-Y2, C-21..C-24 |
| 16.60–17.30 | Airborne / ballistic + keys / tuck → `FLYING_KICK_EXT` → rotation out | Hit 17.00 / `Middle` → launched (train ballistic) | **C-25 (DAMAGE)** |
| 17.30–19.95 | Lands Mid car 17.30 / keys / `THREE_POINT_LAND` → rise → look forward 17.95 → braced against the surge → run from 19.00 (Run2 legs) | Lands nose roof 17.50 (`DownedHit`), skid to z 16, lying, stunned | C-26, C-27 |
| 19.95–20.60 | Web zip over the roof 19.97–20.30, land on the front edge 20.30, drop to the nose front / zip path (train) + `Spider316_Zip`, keys | Lying; pinned by the shot at 20.12 | W-Z, W-N1, C-28, C-29 |
| 20.60–25.30 | Feet braced on the nose front, back on the windshield / keys (train) / `TS_BRACE` → `TS_STRAIN` | Pinned, small struggle 21.0–21.6 | C-30 (declared slide 0.4), W-S1..W-S10 |
| 25.30–28.50 | Feet / keys / `SLUMP` (HurtIdle) → straighten → `HERO_EASE` → salute | Cocooned 25.60, still | C-31 |

### 7.2 Arcs (what must travel on a clean curve)

- **The dive (2.70–4.40):** one parabola, no wobble; the body's long axis rotates smoothly from upright to swan to head-down (accumulated pitch ≈ 110°, one direction only).
- **The swing (4.40–4.90):** a true pendulum around anchor A; the line length never grows; the body's long axis stays within 20° of the line.
- **The landing (4.90–5.25):** the tuck flip is exactly one forward rotation; the skid is a straight line along −z.
- **Every punch:** the fist travels a slight upward arc into the contact point; the shoulder leads the fist by 1–2 frames; the hips lead the shoulder.
- **The heel kick:** the striking foot travels a horizontal circle around the support foot; root yaw ≥ 300° total over 9.95–10.52 in one direction.
- **The target's launch, hammer and falls:** ballistic arcs in train space (the train is inertial except during holds and the lurch); no sideways curve.
- **The vault (14.72–15.60):** the pendulum around V (city) while attached, then a parabola in train space; the somersault is one rotation.
- **The flying kick (16.60–17.00):** a shallow parabola rising 1.8 studs; the legs extend along the travel direction.
- **The target's flight (17.05–17.50):** one flat parabola, half a tumble.
- **The zip (19.97–20.30):** a straight, slightly rising line toward the anchor, body tucked, no wobble.

### 7.3 Contact ledger (master list)

Every contact has an owner, a witness point and a tolerance. "Hold" means the witness stays within 0.05 studs/frame of its world (or train) point for the interval. Chapter 3 expands every row with per-frame witnesses.

| Id | Time (s) | Who / what | Witness | Tolerance |
|---|---|---|---|---|
| C-01 | 0.00–2.25 | Spider-Man right hand on the perch capstone | palm centre on the capstone top | hold |
| C-02 | 0.00–2.65 | Spider-Man both soles on the capstone | sole centres | hold |
| C-03 | 2.65–2.70 | Right toe push-off | toe corner on the capstone edge | hold, then lift |
| C-04 | 5.10–5.30 | Right palm and both soles on the Mid roof | soles/palm | **declared slide** 1.2 studs along −z, then hold |
| C-05..C-08 | 5.40–7.00 | Target pivot and steps on the Mid roof | sole centres | hold per plant |
| C-09 | 9.10 | Target fist passes Spider-Man's head | fist end to head surface | **0.5 ± 0.15 studs air** (a near miss, never a touch) |
| C-10 | 9.40 | Spider-Man right fist on the target's guarding forearm | fist end to forearm surface | ≤ 0.25 |
| C-11 | 9.70 | Left fist on the guard | same | ≤ 0.25 |
| C-12 | 10.40 | Right sole (heel) on the guard | sole to forearm | ≤ 0.25, 2-frame hold |
| C-13 | 11.25 | Both fists under the target's chin/chest | fists to torso front | ≤ 0.25, 2-frame hold |
| C-14 | 12.95 | Target's fists on Spider-Man's upper back | fists to torso back/shoulders | ≤ 0.3, 2-frame hold |
| C-15 | 13.25 | Target lands on the Mid roof | soles | hold after landing |
| C-16 | 13.30–14.72 | Spider-Man left hand on the roof's east edge | palm to the edge line | hold (train space) |
| C-17, C-18 | 13.75, 14.05 | Target steps to the edge | soles | hold |
| C-19 | 14.75 | Target's stomp on the roof edge (miss) | sole to roof | touches the roof; ≥ 0.5 studs from Spider-Man's hand (gone) |
| C-20 | 14.80, 14.90 | Spider-Man's soles on the car side wall | soles to the side surface | ≤ 0.1, 2 frames each |
| C-21..C-24 | 15.60–16.60 | Spider-Man landing and run steps; target stagger steps | soles | hold per plant |
| **C-25** | **17.00** | **Both of Spider-Man's soles on the target's chest — DAMAGE** | sole centres to torso front | **≤ 0.2, 3-frame hold** |
| C-26 | 17.30 | Spider-Man lands (three-point) on the Mid roof | soles/palm | hold |
| C-27 | 17.50–17.65 | Target's back on the Nose roof | torso back to roof | **declared slide** 3 studs, then hold |
| C-28, C-29 | 19.95, 20.30 | Spider-Man's last foot contact before the zip; landing on the nose's front edge | soles | hold |
| C-30 | 20.60–25.30 | Spider-Man's soles on the nose front, back on the windshield | soles; torso back to glass | **declared slide** 0.4 (22.30–23.05), else hold |
| C-31 | 25.30–28.50 | Spider-Man's soles at the nose front | soles | hold |

Web endpoints (W-*) are in section 6 and chapter 4: A (swing), P (web-pull), V (vault), Y1/Y2 (twin yank), Z (zip to the nose), N1 (pin shot), S1–S10 (stitch R1, L1, R2, L2, R3, L3, R4, L4 and the re-fires L5, R5) plus the cocoon. Every web leaves the correct wrist (`W.wrist`) and ends on a raycast-valid surface or a named body part.

### 7.4 Signature poses (style anchors; chapter 2 owns the numbers)

Angles use the measured convention (section 9.5): degrees, `CFrame.Angles(rx, ry, rz)` in torso space; Root in root space with an optional translation.

| Pose | Description and anchor values |
|---|---|
| `PERCH_CROUCH` | Root down ~1.4, Root X −18° (forward); thighs pitched up ~60–75° and translated up into the torso (the owner's tucked-leg read); feet hip-width under the body; right arm forward-down to the capstone; left arm loose; head forward. Hip roll ≤ 20°. |
| `LAUNCH_COIL` | Root down 0.5, Root X −28°; arms swept back (Shoulder X −55°); weight over the toes; head up toward the target. |
| `SWAN` | Root pitch following the fall; arms out sideways (Right Z +85°, Left Z −85°) slightly back; back arched (Root X +10° relative to the body axis); head up (Neck X +20°); legs straight and together. |
| `THREE_POINT_LAND` | Root down 1.6, Root X −30°; right arm straight down to the roof; left arm back and out; legs tucked (owner standard); head up looking forward. |
| `READY` / `READY_LOW` | Spider316_Idle; `READY_LOW` adds Root −1.0 and the tucked-leg crouch. |
| `FLYING_KICK_EXT` | Body nearly horizontal; both legs straight and together toward the target (Hip X ≈ +80° relative to the torso); torso back 35°; arms swept back; head up watching the target. |
| `HANG_ONE_HAND` | Left arm straight up to the edge (Left Shoulder X ≈ +180°); body along the car side angled back 35° by the wind; legs together trailing. |
| `TS_BRACE` | Facing forward; back against the windshield; arms spread wide and slightly back (Shoulder Z ±80°, X −10°); feet braced forward and apart (no splits); head level. |
| `TS_STRAIN` | `TS_BRACE` with arms dragged back to Shoulder X −35°, torso arched back 15°, head bowed (Neck X −20°), the tremble noise layer. |
| `SLUMP` | TacPack `HurtIdle` torso/arms (hands toward the knees) over planted legs; head down; one slow breath. |
| `HERO_EASE` | Weight on the left leg, right knee relaxed (hip pitch +8°), arms loose, head turned 25° to the city. |

**Stand point on the nose (C-30):** Phase C measures the nose front profile. Preferred: both soles on the lowest near-horizontal surface of the nose front (≤ 50° slope) with the torso back within 0.3 studs of the windshield. If no such surface exists, the fallback is braced on the roof's front edge facing forward, leaning back. Record the choice in the build log; chapter 1 adjusts S13–S16 framing heights accordingly (Y_SP).

### 7.5 Blocking map (train space, roof y = 0; x east, z toward the rear)

Nominal root positions at key instants (chapter 3 refines to witnesses; every plant stays ≥ 0.6 studs from a car gap and ≥ 0.5 from the roof edge unless it is the edge contact).

| Time (s) | Spider-Man | Target | Distance |
|---|---|---|---|
| 0.00–5.40 | — (perch, dive, swing) | (0.3, 26.0), facing south (−z), braced | — |
| 5.10 → 5.25 | lands (−0.4, 37.0), skids to (−0.4, 35.8), facing south | (0.3, 26.0) | 9.8 |
| 6.00 | (−0.4, 35.8) | turned to face north at (0.3, 26.0) | 9.8 |
| 6.95 | (−0.4, 35.8) | after two steps (0.3, 28.5) | 7.3 |
| 7.85 | (−0.4, 35.8) | lunge foot planted at z ≈ 31.0, root ≈ 30.4 | 5.4 |
| 9.25 | slipped west to (−1.3, 35.6) | recovered (0.2, 31.0), guard up | 4.8 |
| 9.40–9.70 | steps in to (−0.9, 34.4) | slides back to (0.2, 30.4) | 4.0 |
| 10.40 | heel kick from (−0.6, 34.2) | guard broken, staggers to (0.4, 29.6) | 4.6 |
| 10.85–11.25 | steps in to (−0.4, 32.6) | yanked to (0.2, 30.8), uppercut at 11.25 | 1.8 (contact) |
| 11.75 | crouched (−0.4, 32.6) | apex 4.5 above the roof at z ≈ 28.5 | — |
| 12.95 | struck at (−0.2, 32.8) | hammering from above at z ≈ 31.5 | contact |
| 13.30 | left hand on the east edge at (ROOF_HW, 33.0) | landed (0.8, 31.5) | — |
| 14.05–14.75 | hanging at the east side, hand at z 33.0 | steps to the edge, stomps at (ROOF_HW − 0.2, 33.0) | — |
| 15.60 | lands (−0.6, 42.0), facing south | (0.6, 32.0), turning | 10.0 |
| 16.55 | after two run steps, (−0.4, 39.0) | yanked to (0.2, 34.0) | 5.0 |
| 17.00 | kick contact, root ≈ (−0.2, 36.0), soles at z ≈ 34.6 | chest at z ≈ 34.5 | contact |
| 17.50 → 17.65 | landed (−0.3, 35.0) | slams at (0.0, 19.0), skids to (0.0, 16.0) | — |
| 19.90 → 20.30 | running at z ≈ 21 → zip → lands on the front edge (0, 0.8) | lying at (0.0, 16.0) | — |
| 20.60 → 28.50 | braced on the nose front (stand point, z < 0) | pinned, then cocooned, at (0.0, 16.0) | — |

## 8. Event table (authoritative)

### 8.1 Events

`Lock`: **L** = exact (never moves); **F±x** = may move up to x seconds in Phase C if a solver or clearance requires it, carrying its dependants with it (and logged).

| Event | Time | Frame | Lock | Notes |
|---|---|---|---|---|
| start | 0.00 | 0 | L | server `startedAt` |
| sting | 0.05 | 3 | L | audio |
| fadeUp | 0.30 | 18 | F+0.70 | readiness may delay to ≤ 1.00 |
| cut S01 | 0.30 | 18 | L | |
| cut S02 | 1.70 | 102 | L | |
| headSnap | 1.85 | 111 | F±0.05 | |
| rise | 2.20 | 132 | F±0.05 | |
| cut S03 | 2.60 | 156 | L | |
| stepOff | 2.65 | 159 | F±0.05 | |
| swanHold | 3.30–3.60 | 198–216 | F±0.1 | |
| rollBack | 3.85–4.20 | 231–252 | F±0.05 | |
| cut S04 | 4.20 | 252 | L | |
| webA fire/stick/taut | 4.25 / 4.35 / 4.40 | 255 / 261 / 264 | F±0.1 | solver |
| releaseA | 4.90 | 294 | F±0.1 | solver |
| land | 5.10 | 306 | F±0.1 | |
| cut S05 | 5.35 | 321 | L | |
| DLG_01 | 5.30 | 318 | L | 2.69 s |
| targetTurn | 5.40–6.00 | 324–360 | F±0.1 | |
| steps | 6.60, 6.95 | 396, 417 | F±0.05 | |
| lungeWind / lunge | 7.30 / 7.75 | 438 / 465 | F±0.05 | |
| slowIn / slowFull / slowOut / realtime | 7.95 / 8.05 / 8.95 / 9.05 | 477 / 483 / 537 / 543 | L | |
| cut S06 | 8.00 | 480 | L | |
| senseRipple | 8.02 | 481 | L | |
| fistPass | 9.10 | 546 | L | C-09 |
| DLG_02 | 9.15 | 549 | L | 2.04 s |
| cut S07 | 9.25 | 555 | L | |
| jab | 9.40 | 564 | L | C-10 |
| cross | 9.70 | 582 | L | C-11 |
| heelAnticipation | 9.95 | 597 | L | |
| heel (hold 2f) | 10.40 | 624 | L | C-12, guard break |
| webPull fire / yank | 10.70 / 10.85 | 642 / 651 | L | |
| uppercut (hold 2f) | 11.25 | 675 | L | C-13 |
| apex | 11.75 | 705 | F±0.05 | |
| cut S08a | 12.75 | 765 | L | |
| hammer (hold 2f) | 12.95 | 777 | L | C-14 |
| edgeCatch | 13.30 | 798 | L | C-16 |
| cut S08b | 13.40 | 804 | L | |
| cut S09 | 14.55 | 873 | L | |
| webV fire / taut | 14.55 / 14.70 | 873 / 882 | L | |
| DLG_04 | 14.60 | 876 | L | 0.91 s |
| letGo / stomp | 14.72 / 14.75 | 883 / 885 | L | |
| wallSteps | 14.80, 14.90 | 888, 894 | F±0.03 | C-20 |
| releaseV | 15.20 | 912 | L | |
| landBehind | 15.60 | 936 | F±0.05 | |
| cut S10a | 15.95 | 957 | L | |
| twinFire / yank | 16.05 / 16.20 | 963 / 972 | L | |
| spring | 16.60 | 996 | L | |
| cut S10b | 16.80 | 1008 | L | |
| **contact = DamageAt = ImpactAt** | **17.00** | **1020** | **L** | **C-25, hold 3f** |
| spiderLand | 17.30 | 1038 | F±0.05 | |
| noseSlam | 17.50 | 1050 | L | C-27 |
| cut S11a | 17.55 | 1053 | L | |
| lurch | 17.60 | 1056 | L | |
| cut S11b | 18.25 | 1095 | L | |
| DLG_03 | 18.45 | 1107 | L | 1.88 s |
| cut S12a | 19.10 | 1146 | L | |
| cut S12b | 19.90 | 1194 | L | |
| runStart | 19.00 | 1140 | F±0.10 | off screen |
| zipFire | 19.95 | 1197 | F±0.05 | W-Z |
| pinShot | 20.12 | 1207 | F±0.03 | W-N1 |
| noseLand | 20.30 | 1218 | F±0.05 | C-29 |
| braced | 20.60 | 1236 | L | |
| cut S13 | 20.65 | 1239 | L | |
| R1 L1 R2 L2 R3 L3 R4 L4 | 20.70, 20.90, 21.10, 21.30, 21.50, 21.70, 21.90, 22.10 | 1242 … 1326 | L | |
| cut S14a | 22.25 | 1335 | L | |
| snapL1 / refireL5 | 22.90 / 23.00 | 1374 / 1380 | L | |
| cut S14b | 23.05 | 1383 | L | |
| snapR1 / refireR5 | 23.65 / 23.75 | 1419 / 1425 | L | |
| cut S14c | 24.10 | 1446 | L | |
| hushStop | 24.83 | 1490 | L | |
| **stop** | **24.95** | **1497** | **L** | zNose = −398.5 |
| cut S15 | 25.25 | 1515 | L | |
| armsDrop / cocoon | 25.30 / 25.60 | 1518 / 1536 | L | |
| DLG_05 | 26.05 | 1563 | L | 2.35 s |
| cut S16 | 26.55 | 1593 | L | |
| salute | 27.40 | 1644 | F±0.1 | |
| server bodies return (RETURN310) | 27.50 | 1650 | L | server |
| returnCover | 28.00 | 1680 | L | |
| end = Duration | 28.50 | 1710 | L | |

### 8.2 Hit-stop holds

`holds = { {10.40, 2}, {11.25, 2}, {12.95, 2}, {17.00, 3} }` (time, frames). During a hold the choreography clock τ stops at the hold time for every body, the train, the camera path and the FX bursts' particle `TimeScale` (set to 0.05); the camera **shake** and the audio stay on real time. After the hold, τ catches up gently over **0.5 s** (2-frame holds) or **0.6 s** (the 3-frame hold): catch-up speed ≤ 1.09×, below what the eye reads. No other time warp exists in this cut; the slow motion of S06 is authored directly in the tracks.

Clock ownership: **cuts, audio, subtitles, the fade and the camera shake run on real time t**; bodies, the train, camera paths, web states and FX bursts run on τ. Spec times are τ-times. Outside the catch-up windows τ = t; inside them the difference starts at the hold length (≤ 0.05 s) and shrinks to zero, so every event in 8.1 lands within one frame of its listed real time except during the holds themselves.

## 9. Technical architecture

### 9.1 What to create and what to modify

**Create:**

| Instance | Kind | Purpose |
|---|---|---|
| `RS.SpiderCombat.SpiderDirector323` | ModuleScript | Participant director (from SpiderDirector319): lease, UI, grade, flash, DOF, subtitles, readiness, watchdog, restore. Calls the composer and the stage. |
| `RS.SpiderCombat.SpiderChoreography323` | ModuleScript | The runtime **composer**: reads the spec, evaluates bodies, constraints, train, camera at time t; same public API shape as 319 (`C.Duration`, `C.Events`, `C.Webs`, `C.Subtitles`, `C.Spider(t)`, `C.Target(t)`, `C.Camera(t)`, `C.Beats(t)`) plus `C.Train(t)`, `C.Tau(t)`, `C.Shot(t)`. |
| `RS.SpiderCombat.SpiderStage323` | ModuleScript | City + track + train placement (streamed assets with Offset), golden-hour lighting, readiness, fallbacks, hides other players. `Stage:Frame("city")`, `Stage:Frame("train", tau)`, `Stage:Train(tau)` positions the cars. |
| `RS.SpiderCombat.SpiderFX323U` | ModuleScript | Webs (through `SpiderWebs316`), hits, slow-motion particles, train sparks, wind, dust, cocoon. Frame-rate independent. |
| `SS.OnDemand310.SpiderData323` | ModuleScript (+ children) | The **spec** (section 9.3), streamed by `AssetStreaming310`. Children: `poses`, `spider`, `target`, `camera`, `webs`, `fx` modules. |
| `SS.OnDemand310.Spider323Assets` | Folder | `Train` (Nose, Mid car parts, scaled ×1.6, `Offset` attributes, `Role`) and `Track` (beam segment and pylon-row parts). Copies of `ServerStorage.Monorail188Assets` meshes; no upload. |
| `SS.SpiderUltPreview323` | ModuleScript | Edit-mode harness + QA probes (section 10), copied from `SpiderUltPreview319`. |

**Modify (each backed up first as `UltimateBackups/<Name>_pre323s`):**

| Instance | Change |
|---|---|
| `RS.SpiderCombat.UltimateConfig101` | Append a `-- 323` block **after** the 319 block: clone `Heroes.SpiderMan`, set `Name = "WEB OF MANHATTAN"`, `AuthoredDuration = Duration = 28.5`, `ImpactAt = DamageAt = 17.0`, `Timing = nil`, `Staging = nil`, `RealToAuthored = AuthoredToReal = clamp(t, 0, 28.5)`. Range, aim, damage, splash and destruction values unchanged. |
| `StarterPlayerScripts.UltimateClient101` | `V132N.SpiderMan = {"SpiderDirector323", "SpiderDirector319", "SpiderDirector316", "SpiderDirector255", "SpiderDirector197"}` (one line). |
| `RS.SpiderCombat.CinemaCues264` | Add `Q.Spider323` (chapter 5). |
| `RS.SpiderCombat.AssetStreaming310` | `Folders.SpiderMan = {"Spider255Assets", "Spider323Assets"}`; the SpiderMan data list gains `"SpiderData323"` first. |
| `RS.SpiderCombat` attributes | Add `SpiderVO_DLG01 = "rbxassetid://77175360359742"` and `SpiderVO_DLG04 = "rbxassetid://111000855586601"` (the owner's 2026-10-11 uploads, recorded in `Blender/Spider197/AUDIO_IDS.md`; DLG02/03/05 attributes already exist). |

Nothing else changes: not the server service, not `CinematicActors104`, not `SpiderWebs316`, not the kit, not other heroes.

### 9.2 Runtime flow

1. Server `Start` → `UltimateClient101.start` → `SpiderDirector323.new(payload)` (participants only; bystanders see nothing, as today).
2. `new`: acquire the camera lease (9.7); build the stage (city + track + train) at `O`; clone both doubles (`CinematicActors104.new`); dress (head under the mask, warm/cool lights); build UI and post; `FX.new`; `CinemaAudio264.Attach(self, C, Cues.Spider323)`; start the watchdog (`END + 4`).
3. Every rendered frame `Update(t)`: `tau = C.Tau(t)` → `stage:Train(tau)` places the cars → `C.Spider(tau)`, `C.Target(tau)` give each actor's root CFrame (city space) and pose table → `actor:Pose()` → `C.Camera(tau, t)` gives camera CFrame and FOV (shake on real t) → `FX:Update(t, tau)` → grade, flash, letterbox, subtitles, fade, readiness.
4. `t ≥ 28.15` (under the cover): restore; `t ≥ 28.50`: `UltimateClient101` calls `Destroy` on completion; the server's `Stop` also arrives.

### 9.3 The spec format (`SpiderData323`)

All chapters write data in this schema. Angles in degrees, distances in studs, times in seconds (real time unless a layer says "local").

```lua
return {
  version = 323, fps = 60, duration = 28.5, contact = 17.0,
  consts = { origin = {90000, 1600, -90000}, beamTop = 48.0, zEnd = -400.0, trainScale = 1.6,
             roofH = nil, roofHW = nil, -- measured by Phase C (gate G1) and written here
             gCine = 60 },
  train = { cars = {"Nose", "Mid", "NoseRear"}, gap = 0.8, stopNoseZ = -398.5, stopT = 24.95,
            speed = { {0, 36}, {7.95, 36}, {8.05, 3.6, "smooth"}, ... },            -- section 4.4
            lurch = { t = 17.60, pitch = 1.5, dy = -0.3, dur = 0.35 },
            settle = { t = 24.95, dz = -0.15, dur = 0.30 } },
  events = { start = 0, contact = 17.0, stop = 24.95, returnCover = 28.0, ...,          -- section 8.1
             cuts = { 0.30, 1.70, ... }, hits = { 9.40, 9.70, 10.40, 11.25, 12.95, 17.00 },
             holds = { {10.40, 2}, {11.25, 2}, {12.95, 2}, {17.00, 3} },
             swings = { 4.40 }, releases = { 4.90 } },
  poses = { PERCH_CROUCH = { Root = {rx, ry, rz, x, y, z}, Neck = {rx, ry, rz}, Right = {...},
                             Left = {...}, RLeg = {...}, LLeg = {...} }, ... },
  actors = {
    spider = { root = { --[[ segments ]] }, body = { --[[ layers ]] }, cons = { --[[ constraints ]] } },
    target = { root = {...}, body = {...}, cons = {...} },
  },
  camera = { shots = { { id = "S01", t0 = 0.30, t1 = 1.70, rig = "keys", space = "city",
                         pos = { {0.30, {2.5, 66, 300}}, {1.70, {2.5, 65.6, 303.5}, "linear"} },
                         aim = { actor = "target", part = "Torso", lag = 0.08 },
                         fov = { {0.30, 12}, {1.70, 14, "smooth"} }, roll = { {0.30, 0} } }, ... } },
  webs = { { id = "A", hand = "L", kind = "swing", fire = 4.25, stick = 4.35, taut = 4.40, release = 4.90,
             mode = "snap", to = { space = "city", pos = {23.9, 185, 312} --[[ solved in 4.6 ]], normal = {-1, 0, 0} } }, ... },
  fx = { { at = 5.10, kind = "landDust", actor = "spider", parts = {"Right Arm", "Left Leg", "Right Leg"} }, ... },
}
```

**Root segments** (one active at a time per actor; adjacent segments must meet in position and velocity within 0.05 studs and 5 % at the boundary):

| `kind` | Fields | Meaning |
|---|---|---|
| `keys` | `space`, `keys = { {t, pos, yaw, pitch, roll, ease} }` | Hermite/Catmull–Rom position; rotations as quaternions built from yaw/pitch/roll (YXZ order), slerped; `ease` per segment: `linear`, `smooth` (smootherstep), `in`, `out`, `hold`. |
| `ballistic` | `space`, `p0`, `v0`, `g`, `spin = {axis, turns, ease}` | `p0 + v0·u + ½·g·u²`; orientation from `spin` or `velocity` alignment. |
| `pendulum` | `anchor`, `p0`, `v0`, `g`, `shorten`, `release` | Simulated once at `new()` at 240 Hz into a table, then sampled (deterministic). |
| `hang` | `space`, `hand`, `point`, `sway = {amp, hz, decay}` | The root is placed so that the given hand's palm is at `point` (the body hangs from the hand). |
| `follow` | `space`, `of = {actor, part, off}` | Used for the pinned/cocooned target. |
| `transfer` | `from`, `to` | Converts a city-space segment end into train space at a boundary (keeps world continuity). |

**Body layers** (any number overlap; evaluated in order; each has `t0, t1, blendIn, blendOut, mask, weight`):

| `kind` | Fields | Meaning |
|---|---|---|
| `clip` | `src`, `from`, `speed` (number or `{ {t, s} }` keys), `mirror`, `loop` | Samples a library clip (section 9.4) at local time `from + ∫speed`. |
| `keys` | `keys = { {t, pose = "NAME" or {overrides}, ease, hold = frames} }`, `mode = "override" or "additive"` | Key poses interpolated with spherical cubic (squad) or slerp + the given ease. |
| `noise` | `joints`, `amp`, `hz`, `seed` | Bounded smooth noise (summed sines), for breathing, tremble and wind flutter. Never above 2° amplitude. |

`mask`: `"full"`, `"upper"` (Root, Neck, Right, Left), `"lower"` (RLeg, LLeg), `"arms"`, `"head"`, or a list of joint keys.

**Constraints** (applied after layers, in this order):

| `kind` | Fields | Meaning |
|---|---|---|
| `plant` | `foot`, `space`, `at` (`"auto"` = the foot's position at `t0`), `blendIn`, `blendOut` | Rotates the hip so the rigid leg's sole stays at `at` (leg aim); reports the residual error. |
| `hand` | `hand`, `at` (point or `{actor, part, off}`), `weight` keys | Shoulder aim so the palm reaches the point. |
| `strike` | `limb`, `at = {actor, part, off}`, `t`, `window` | Aims the striking limb at the contact witness around `t` (weight peaks at `t`, bell-shaped over `window`), so contacts land exactly at the declared time even for scaled targets. |
| `look` | `at`, `lead` (frames), `maxYaw`, `maxPitch` | Neck (and up to 30 % Root yaw) aims at a point; the head leads the body by `lead` frames. |

### 9.4 Clip libraries (all already in the place; licences permit in-game use)

| Prefix in `src` | Loader | Notes |
|---|---|---|
| `SpiderClips316/<name>` | `SpiderMotion316.Clips()` decode | Spider316_Idle, M1, M2, M3, M4, WebPull, Zip, ZipLand, Swing, WebJump, Sling, Slam, Tornado, Arachnid, FeralIdle, FeralRun. |
| `BlenderClips177/SpiderMan/<clips|combos|abilities>/<name>` | `BlenderMotion174.Data("SpiderMan")` | Apex, Fall, Idle, Land, Rise, Run, Walk; SpiderManMelee1–3; AerialLand, AirBound, DiveKick, Uppercut, WebBound, WebSwing, WebZip, ZipLand… |
| `BlenderClips178/SpiderMan/<name>` | `require` + decode | Apex, Fall, Jog, Land, Rise, Run, Sprint, Walk. |
| `HitPack323/<key>` | `Anim323.Clip("HitPack323", key, mirrored)` + `Anim323.Sample` | Light1/2, Medium1/2, Heavy1/2, Middle, Stunned, Downed, DownedHit, GetUp, Died. |
| `MovePack323/<key>` | same | Boost, Climb, Crouch, CrouchWalk, DashF/L/R, Fall, Jump, Land, Leap, SlideStart/Loop/Cancel, WallJumpOff. |
| `TacPack323/<key>` | same | Bash, BlockStart, BlockIdle, BlockBreak, HurtIdle, Slash1–5, StanceA/B, MeleeIdle1/2. |
| `LocoPack322/<key>` | `LocoPack322.Load` | Walk, Run, Run2 (sprint). |

The composer maps game-convention keys to `CinematicActors104` joint names (`Root→RootJoint, Neck→Neck, Right→Right Shoulder, Left→Left Shoulder, RLeg→Right Hip, LLeg→Left Hip`). Clips are decoded once at `new()` and cached; nothing is decoded per frame.

### 9.5 Pose convention (measured in Studio)

Each joint value is a CFrame in torso space (Root in root-part space) applied as `C0rot⁻¹ · pose · C0rot` (identical in `CityDirectionalAnimation.apply` and `CinematicActors104.Pose`). With the character facing −z: **Root +X leans back, Root +Y turns to his own left; Shoulder/Hip +X swings the limb forward/up (X +90° = horizontal forward); Right Shoulder +Z raises the right arm sideways, Left Shoulder −Z raises the left arm sideways; Right Hip +Z splays the right leg out; Neck +X lifts the chin.** Rigid R6 limbs pivot 0.5 studs below the arm top (arms) and at the leg top (legs); the palm/sole witness is the limb's far end. Poses may carry translations (the tucked-leg crouch translates the thighs up into the torso).

### 9.6 Target size and two-actor contact

The target can be any hero. At `new()` the composer reads the target double's scale (`Model:GetScale()` and the torso size) and:

1. scales every target-relative offset (contact witnesses, stance distances) by the target's scale;
2. keeps Spider-Man's own motion unchanged and lets the `strike` constraints re-aim his limbs to the scaled witnesses;
3. shifts the target's train-space stance along z so the guard/chest distance at each contact is preserved (± 0.25 studs);
4. clamps scale effects to 0.8–1.6; outside that range it uses the clamped value and logs once.

### 9.7 Camera lease

- **Acquire** in `new()`: save CFrame, Focus, FieldOfView, CameraType, CameraSubject, MouseBehavior, MouseIconEnabled; set `Cinematic101Active = true` and `CameraLease323 = <guid>` on the player.
- **Update:** every frame write `CameraType = Scriptable`, `CFrame`, `FieldOfView`, `Focus`.
- **Release** in `_restore()` (idempotent): if `CameraLease323` still equals our guid, restore every saved value (the subject falls back to the current character's Humanoid if the saved one is gone), clear the lease and `Cinematic101Active`; otherwise skip the camera restore but still remove everything this director created. All post effects, lights, sky, atmosphere, other players' hidden parts, CoreGui and ScreenGuis are restored on every path (completion, `Stop`, error inside `Update` (pcall), watchdog, `Destroy` called twice).

### 9.8 Readiness and fallbacks

- `SpiderDirector323` preloads `Spider255Assets.City` and `Spider323Assets` meshes and textures (`ContentProvider:PreloadAsync`) as soon as the module loads and the folders exist (the 322h lazy loader loads the director when Spider-Man is first seen in the server).
- Black hold: until `Stage:Ready()` (city complete, train and track placed, all their mesh fetches no longer Loading/None), **maximum 1.00 s**, then play.
- Missing train assets: three grey SmoothPlastic stand-in blocks per car (8 × 9 × 22.4, a darker stripe block) and a 5 × 7 beam Part; warn once. Missing city groups: v319's `Fallback316` slabs. Both are degraded modes, not the design.
- Any error inside `Update`: warn once, restore everything, end the scene for this client (the server still completes and applies damage).

### 9.9 Performance budget (measured in the harness and on a client)

| Item | Budget |
|---|---|
| Composer + director per frame | ≤ 0.6 ms average, ≤ 1.5 ms worst (two actors) on the owner's PC; no per-frame table allocation in the composer hot path |
| `new()` total | ≤ 60 ms including both `CinematicActors104.new` calls (measure; if the workspace scans dominate, report — do not edit the shared module in this task) |
| Live web lines | ≤ 10 at once (cap 16) |
| Live particles | ≤ 600; bursts as v319 (flare 1, dots ≤ 9, ring 1, sparks ≤ 26 at scale 1.45) |
| Continuous emitters | wind ≤ 45/s, brake sparks ≤ 60/s, motes ≤ 30 live |
| Lights | ≤ 3 at once, brightness ≤ 2 |
| Local parts | city 89 + track ≈ 45 + train 15 + carriers |
| Low graphics / ReducedFlashes | halve particles, drop the hit light, `W.lowFn` halves web segments |

### 9.10 Build order (vertical slices; each ends with a harness run)

1. Backups; gate **G1** (train look-dev); assets copied into `Spider323Assets`; stage with the track and train moving on the speed profile; camera shots only (mannequin doubles standing on the roof). Review the 22 shots for geography, clearance and screen direction **before any animation**.
2. The composer core: root segments, clip layers, key layers, holds, constraints; signature poses; QA probes running.
3. Act II bodies (S05–S10) — the fight — reviewed with effects off.
4. Act I bodies (S02–S04).
5. Act III bodies (S11–S16).
6. Webs and VFX; lighting.
7. Audio (`Q.Spider323`, the two new VO attributes).
8. Config, client routing and streaming edits; full QA (section 10); stills and filmstrips into `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/`; hero record and history entries.

## 10. Acceptance tests

Every test has an id; chapter 8 turns each into a runnable harness command or a manual procedure. "Fail" blocks completion.

### 10.1 Contract and lifecycle

| Id | Test | Pass |
|---|---|---|
| QA-CON-01 | `UltimateConfig101.ForHero("SpiderMan")` | Duration 28.5, DamageAt = ImpactAt = 17.0, Staging nil, Name unchanged |
| QA-CON-02 | `SpiderData323.contact == DamageAt` and `events.contact == 17.0` | equal |
| QA-CON-03 | `V132N.SpiderMan[1]` | `"SpiderDirector323"` |
| QA-CON-04 | Server sequence unchanged (diff `UltimateService101` against its source before this task) | identical |
| QA-LIF-01 | Harness full run 0 → 28.5 at 60 Hz, no errors or warnings except declared ones | pass |
| QA-LIF-02 | Teardown leaves nothing in Workspace, Lighting, Camera, PlayerGui, SoundService; Lighting values and post effects equal the pre-run snapshot | pass |
| QA-LIF-03 | Interrupt (`Destroy`) at 3.0, 12.0, 17.02 and 24.0 s | full restore each time |
| QA-LIF-04 | Two runs back to back | identical object counts before/after |
| QA-LIF-05 | Lease: a second lease written mid-run → our restore skips the camera but cleans our objects | pass |
| QA-LIF-06 | Missing `Spider323Assets` → stand-ins, scene completes | pass |
| QA-LIF-07 (Play, lead) | Activate on a bot and on a player; damage number at 17.0 s ± 1 frame of the kick | pass |

### 10.2 Motion (computed by the harness at 60 Hz; contacts at 240 Hz)

| Id | Test | Pass |
|---|---|---|
| QA-ANI-01 | Max joint rotation step per frame, both actors, excluding declared snaps | ≤ 30° |
| QA-ANI-02 | Declared snaps (strike frames only, listed in the spec) | ≤ 45°, ≤ 3 consecutive frames |
| QA-ANI-03 | Root rotation step per frame (outside declared spins) | ≤ 20° |
| QA-ANI-04 | Root acceleration spikes (outside contacts, landings, holds) | none > 400 studs/s² |
| QA-ANI-05 | Planted sole drift (every plant interval of section 7.3) | ≤ 0.05 studs/frame and ≤ 0.10 total |
| QA-ANI-06 | Declared slides | within ±15 % of the declared distance, straight |
| QA-ANI-07 | Sole penetration below any support surface | ≤ 0.1 studs |
| QA-ANI-08 | Crouch standard: when Root is > 0.6 studs below standing, hip roll | ≤ 20° per leg |
| QA-ANI-09 | Kick standard (C-12, C-25): root yaw or torso pitch change ≥ 15° within the 0.3 s before contact; support foot ≤ 0.05/frame | pass |
| QA-ANI-10 | Contact witnesses at their times (C-10…C-14, C-25) | within the ledger tolerance |
| QA-ANI-11 | Near miss C-09 | 0.35–0.65 studs |
| QA-ANI-12 | Body interpenetration between actors (bounding-box overlap) outside contacts | ≤ 0.2 studs |
| QA-ANI-13 | Bodies inside city/train/beam geometry | 0 frames |
| QA-ANI-14 | Arcs (section 7.2): ballistic segments have no lateral acceleration in their space | ≤ 0.05 studs/s² |
| QA-ANI-15 | Legs together in every airborne key (no scissoring) unless the pose says otherwise | pass |

### 10.3 Camera

| Id | Test | Pass |
|---|---|---|
| QA-CAM-01 | Cuts exactly at the shot boundaries; no interpolation across a cut | pass |
| QA-CAM-02 | Inside a shot: aim change per frame | ≤ 6° (declared exceptions: S10b push-in ≤ 9°) |
| QA-CAM-03 | Inside a shot: position step per frame | ≤ 2.5 studs (S11b ≤ 2.5 at its speed) |
| QA-CAM-04 | Swept clearance (lens sphere 0.6 vs set/train, 0.5 vs actors) at 240 Hz | 0 violations |
| QA-CAM-05 | Each shot's subject inside the action-safe frame (inside the letterbox, 5 % margin) at its key moment | pass |
| QA-CAM-06 | Screen direction S05–S16: no west-side camera; the finisher's travel is left to right | pass |
| QA-CAM-07 | Roll: only S03 (inverted), S08b (4°) | pass |
| QA-CAM-08 | `CameraShake = false` → zero shake; `ReducedFlashes` → ×0.4 | pass |

### 10.4 Webs, effects, light, audio

| Id | Test | Pass |
|---|---|---|
| QA-WEB-01 | Every web leaves the correct wrist (or the declared point) | pass |
| QA-WEB-02 | Every world anchor within 0.15 studs of a real surface on a vertical face; swing/vault anchors ≥ 20 studs above the hand | pass |
| QA-WEB-03 | Hand-to-anchor line clear of geometry while held | 0 blocked samples |
| QA-WEB-04 | Web V passes ≥ 1 stud from every target part | pass |
| QA-WEB-05 | Live lines ≤ 10; eight strands alive from 23.75 to the end; nothing survives teardown | pass |
| QA-VFX-01 | No comic treatment instances (TextLabels other than subtitles, halftone/caption images) | none |
| QA-VFX-02 | Hit flash only at the declared hits; never white; ReducedFlashes → vignette | pass |
| QA-VFX-03 | Effects behave the same at 30, 60 and 144 Hz (stepped harness) | particle counts and light curves within 10 % |
| QA-VFX-04 | Particles ≤ 600, lights ≤ 3, brightness ≤ 2, bloom threshold ≥ 1.25 | pass |
| QA-AUD-01 | Every id in `Q.Spider323` exists in the Sound135 bank table or the VO attributes; no invented ids | pass |
| QA-AUD-02 | Subtitles appear only while a line plays; text equals the owner's lines | pass |
| QA-AUD-03 | Hush before 17.00 and 24.95 | beds silent in [t − 0.12, t] |

### 10.5 Visual review (human/agent eyes, not numbers)

| Id | Test | Pass |
|---|---|---|
| QA-VIS-01 | Effects-off normal-speed review of the whole cut from the shot cameras | every shot delivers its "Information" line |
| QA-VIS-02 | Stills at every contact, the swan hold, the brace, the stop and the final image beside their reference receipts | recorded in `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` |
| QA-VIS-03 | Filmstrips at 10 fps for each act | recorded |
| QA-VIS-04 (Play, lead) | The owner-facing check at 60 fps on a client | the lead's sign-off |

## 11. Rules of authority (what wins)

1. **Owner rules** (`99 Vault Administration/Rules/INDEX.md`, the dated lines in `99 Vault Administration/Rules/Owner preferences.md`) win over everything in this folder. Newer owner lines win over older ones.
2. **Live code facts** (what the place actually does) win over vault notes about it.
3. **This master brief** wins over every chapter and ledger. In particular, the **event table (8.1)**, the **holds (8.2)**, the **train profile (4.4)**, the **coordinate spaces (4.1)**, the **screen-direction law (6)**, the **spec format (9.3)** and **DamageAt = 17.00 / Duration = 28.50** cannot be changed by a chapter.
4. Between chapters:
   - **Contacts and timing:** chapter 3 (two-actor contact) wins over chapter 2 (Spider-Man's body). Chapter 2 re-poses to meet chapter 3's witnesses.
   - **Framing:** chapter 1 (camera) wins over everything about where the camera is; it cannot move an event.
   - **Data shapes and APIs:** chapter 7 (technical) wins.
   - **Acceptance:** chapter 8 (QA) thresholds win over "looks good" from any chapter; a chapter may not loosen a threshold set in section 10.
   - **Effects** (chapter 4) never cover a contact, a face at a quip or the train-stop silhouette.
   - **Audio** (chapter 5) uses only ids already in the place; it never invents an id.
   - **Movie references** (chapter 6) advise style; they cannot introduce comic overlays, copyrighted text or new assets.
5. **Ledgers** are evidence and advice. A ledger "how it applies" line is binding only when a chapter or this brief adopts it; conflicts go to the lead.
6. **Flexible events (F±x)** may move only within their window and only for a solver or clearance reason; every move is logged.
7. If two rules still conflict, choose the option that keeps the owner's explicit words, then the measured acceptance tests, then this brief's creative intent — and log the decision.

## 12. Change control and reporting

- **Build log:** `04 Characters and Pop Culture/SMASH Roster/Spider-Man Ultimate 323/build log.md` — every deviation, measured value (ROOF_H, ROOF_HW, Z0, anchor points), gate result and harness report, with dates.
- **Media:** `04 Characters and Pop Culture/SMASH Roster/Media/Spider 323/` — G1 look-dev, per-shot stills, filmstrips, reference comparisons.
- **Hero record:** a `spider-323-ult` section in `04 Characters and Pop Culture/SMASH Roster/Spider-Man.md`; a line in `99 Vault Administration/History/Timeline.md`.
- **Final report format (owner):** FIXED • IMPROVED • TESTED • FOUND • NEXT, honest about what was verified in Edit, what in Play, and what not at all. Remind the owner: **Ctrl+S, then Publish.**

## Appendix A — Owner voice lines (all already uploaded, owner's own recordings)

| Key | Text (game subtitle) | Length | Asset id | Placement |
|---|---|---|---|---|
| DLG_01 | Rooftop fight? Real original. | 2.69 s | rbxassetid://77175360359742 | 5.30 (S05) |
| DLG_02 | Little too slow! | 2.04 s | rbxassetid://133574956084492 | 9.15 (S06/S07) |
| DLG_04 | Heads up! | 0.91 s | rbxassetid://111000855586601 | 14.60 (S09) |
| DLG_03 | Got a plan. Mostly. | 1.88 s | rbxassetid://91369491316884 | 18.45 (S11b) |
| DLG_05 | That should hold. Nice view, though. | 2.35 s | rbxassetid://97881580293658 | 26.05 (S15/S16) |

## Appendix B — Glossary

- **τ (tau):** the choreography clock (real time with the hit-stop holds and their gentle catch-up).
- **Witness:** the point on a body whose world position proves a contact (palm centre, sole centre, fist end).
- **Declared slide:** a contact that is allowed to move a stated distance (a skid), visibly, with dust.
- **Spec:** the data module `SpiderData323`; **composer:** `SpiderChoreography323`.
- **G1:** the train look-dev gate.
