---
title: MVP cutscene
tags: [game, cutscene, vfx, non-mesh, animation]
date: 2026-10-20
status: implemented-edit-mode-verified, play-mode-untested
---

# MVP cutscene (update 314)

The end-of-round MVP cutscene plays inside the 7 s Results phase (see [Match flow](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)). The server (`ServerScriptService.MatchScore310`) sends the MVP310 payload. `StarterPlayerScripts.MatchScoreClient310` plays `ReplicatedStorage.SpiderCombat.MVPStage310` on a far stage, with the celebration clips in `MVPClips310`.

Owner request (2026-10-20): "make the MVP cutscene better, create VFX yourself and make non-mesh vfx, use eclipse, vfx forge, moon whatever you need."

**Plugins, honestly:** Eclipse Animator, VFX Forge and Moon Animator have no scripting API, and no automated route into them is verified (see [Plugin training](../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)). I did not operate them. I authored their output format directly:
- for Forge, native ParticleEmitters, Beams, Trails, Attachments and flipbook textures, following the [Forge non-mesh playbook](../../13%20Tools%20and%20Plugins/Plugin%20Training/Forge%20non-mesh%20authoring%20playbook.md);
- for Eclipse and Moon, per-joint keyframes in RosterMotion's format.

No plugin round trip happened.

## Reference receipts

All reviews were of sampled stills. There was no continuous playback and no audio review.

| Effect / beat | Reference viewed (path, time, mode) | Observed | Adapted |
|---|---|---|---|
| Drop → impact frame → hero pose → name card | Marvel Rivals "Spider-Man: Friendly Neighborhood" reveal (`04 Characters and Pop Culture/Directed Production/Character Direction/Media/sP5IMuE_wCM.mp4`, frames 4.6 / 5.0 / 5.4 / 28.5 / 34.5 / 36.5 s, extracted stills) | Grey silhouette falls in, then a 2-tone radial impact frame, then the hero pose over radial god rays in the hero's colours, then a slanted name banner | Drop + charge point; a 2-frame impact frame (desaturated world, hero-colour silhouette); a camera-facing ray burst behind the hero; the banner wipes in on the release beat |
| Ray burst and the colour-backed pose | Marvel Rivals "Wolverine" reveal (`.../wUsWBsuNITg.mp4`, 5.5 / 6.0 / 30.0 s) and announcement trailer (`.../DA4iVv4MARE.mp4`, 18 / 95.5 / 96 s: Rocket name card, Panther 2-tone frame) | Glow on the hero's identity colour; the name sits beside the pose; a short 2-tone frame | Rays in the signature colour (gold fallback) with a cyan accent; the kit banner beside the pose |
| Dark set, low-angle hero holds | Injustice 2 gameplay reveal (`.../bmStDMvtAWg.mp4`, 14-66 s every 2-6 s) | Dark sets, low-angle close-ups with a warm key and a coloured rim, a chest emblem glow | Low cameras from one side, a warm key spot, a signature-colour rim behind the hero, a chest-height release |
| Lightning strike timing | Smile_Dev VFX Pack 3 (`01 Cutscenes/References/cutscene-vfx/frames/pack3`, 4.93 / 6.08 / 6.17 / 24.33 / 24.60 s) | A dark floor ring before the hit; about 0.3 s of thin wisps; a 2-3 frame bolt; then a burst, angled beams, a ring sweep and embers over glowing cracks | Flier wisps from -0.32 s; a bolt from -0.07 to +0.12 s; a floor darkens before the hit; cracks glow, then clear |
| Ground shockwave | Plebarae Chromatic Opus (`.../frames/chromatic/chromatic-15.08s.jpg`) | A flat floor ring with smoke at its rim | Two flat rings: a fast one on the podium top, a slow one on the arena floor (they never hang over an edge), plus a radial dust front |
| Impact frame | Owner's Sukuna showcase (`.../frames/sukuna/sukuna-02.58s.jpg`), tutorial (`.../frames/tutorial/tutorial-44.25s.jpg`) | A 2-tone silhouette held for a few frames | Same idea, but hero-tinted rather than white (owner: never blinding white) |
| R6 landing and recovery | CVswhndja "Animation Practice 2" (`90 Research Archive/Campaigns/R6 Animation and Non-mesh VFX 2026-10-17/References/Frames/WR6VH4x5VTw`, 7.5 / 8.25 / 16.0-17.5 s); owner crouch standard (`91 Shared References/Reference Collections/owner-screenshots/r6-crouch-tucked-leg-20261017.png`) | A low landing with the torso pitched and the legs tucked into the torso, a flat dust ring, then a rise through a mid crouch | Deep landings with the legs pitched into the torso and no splits; feet pinned; the rise goes through a held crouch, and the Flier takes a real step |

Web text only, no imagery viewed: the [Overwatch Play of the Game wiki](https://overwatch.fandom.com/wiki/Play_of_the_Game) (the intro is 5 s and is a hero-specific flourish) and [Marvel Rivals MVP](https://marvelrivals.fandom.com/wiki/MVP) (per-hero MVP animations). These informed the length and the per-archetype flavour only.

## Beats and effects (all non-mesh)

Times are scene times, with the landing at 0.55 s. A hit-stop of 0.08 s (Agile), 0.10 s (Flier) or 0.12 s (Heavy) holds the pose; the camera and VFX keep running. There is no slow motion. The cutscene ends at 5.6 s.

| Beat | What | Built from | Textures |
|---|---|---|---|
| Anticipation 0-0.55 | Darkness lifts; a charging point flickers and grows on the podium; streaks converge; the floor darkens where the hero will land; Flier: thin lightning wisps; a fall streak trails the hero | A camera-facing Beam "card" on 2 Attachments; a Sphere-shell ParticleEmitter (Inward, VelocityParallel); a PointLight; a scorch Decal; a Trail across the shoulders | flare, spark, scorch, column |
| Arrival 0.55 | Contact flare; a 2-frame hero-tint flash, then a 2-frame impact frame (grey world, hero-colour silhouette); energy column; podium ring, then floor ring (Heavy gets a third); radial dust (podium puffs + floor front); spark arcs; glowing cracks (gone by about +1.5 s); 1 light flash; 1 camera impulse; bloom pulse (<= 0.9) | ParticleEmitter flare; screen tint Frame; ColorCorrection + Highlight (fill); 2 Beams (Wrap scroll + glow); flat VelocityPerpendicular ring emitters; a flipbook dust emitter turned between Emit calls; sparks with gravity; SurfaceGui (LightInfluence 0) cracks; PointLight | flare, column, ray, ring, dust (4x4), spark, crack |
| Flavour | Flier: a 4-beam lightning trunk with 2 branches, re-seeded every 0.05 s. Heavy: meteor fall streak, rock debris, extra floor ring, bigger shake. Agile: hand and foot trails through the flip, lighter column. | Beams (Wrap, seeded mid attachments), particle debris, Trails | bolt x3, existing `rocks` |
| Look / rise | The head lifts to the lens; embers; god rays wake behind the hero; the Flier's stepping foot plants | 8-12 textured camera-facing Beams on a hub kept behind the hero from the live camera (the rim light rides on it); embers | ray, existing `embers` |
| Coil | Streaks converge on the chest, rays dim (the quiet before the release), the rim builds | The same gather emitter, moved to the torso | spark |
| Release (victory) | Rim pop; chest flare; radial sparks + stars; chest-height halo ring; aura wisps start; hand trails on the swing; the banner wipes in at +0.05 s | Highlight (outline fade); Sphere-outward emitters; flat ring; box-volume aura emitter that follows the torso; Trails | flare, spark, star, ring, wisp, column |
| Hold → end | Confetti (2-4 colour emitters, tumbling flipbook); aura and embers; slow camera arc; settle | ParticleEmitters, Grid4x4 Loop with random start | confetti (4x4) |

Asset ids:

| Texture | Asset id |
|---|---|
| flare | 117221685019574 |
| ring | 131222259915764 |
| dust (4x4) | 103919104529587 |
| bolt (3 strips) | 77390845059176, 133485022090695, 72994356817321 |
| spark | 133699921462467 |
| ray | 132122818275071 |
| column | 88559692893785 |
| crack | 74179689631467 |
| scorch | 90895289126074 |
| confetti (4x4) | 124425854039711 |
| star | 110639079941767 |
| wisp | 80543413871208 |

Earlier upload rounds were superseded and are no longer referenced:
- 88757749463917, 128385054514719, 92024171487855 (bolt);
- 123111197030565 (ray), 106729367285086 (column);
- 118865415573501, 78640398643098, 140314883355568, 122248014414384, 128584990229257 (unmasked or horizontal strips);
- 130883225871491 (round-head spark).

All textures were made in Python/PIL (`Media/MVP 314/source/make_textures.py`, plus a transpose step for the beam strips). They are white on transparent and tinted in the engine. Each was checked on black, grey and blue backgrounds (`source/texture alpha check.png`) and contains no text, URLs or handles.

**Engine finding (measured in Studio):** Beam and Trail textures run down the image's vertical axis, with the top of the image at Attachment0. Strips must be authored tall, not wide. Also, a Beam with Brightness 0 still draws, so switch it off with `Enabled` or `Transparency`.

## Set dressing

The podium and arena stay geometry, as allowed. The 310 version had these mesh/part effects:
- a lightning bolt made of 20 Neon parts;
- a Neon cylinder pillar and core;
- 3 shockwave rings made of resized Decal parts;
- 60 confetti Parts;
- untextured flat ray Beams;
- Neon floor ring discs.

314 replaces every one of them with the non-mesh pieces above. The thin Neon podium trims and wall strips remain as physical light strips. The floor rings are now a quiet SurfaceGui graphic. The floor and podium reflectance was removed because it reflected the skybox inside the closed room.

## Animation (MVPClips310)

The 310 clips sank the lead leg 0.6-1.3 studs into the podium on every landing, and the feet slid up to 0.8 studs while "planted". The old Heavy capture shows this ([before](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/OLD%20310%20v2%20Heavy%200.75s%20%28before%29.jpg)).

In 314, the clips are re-authored as key poses in a Python R6 solver (`source/specs.py`, `source/mvp314_anim.py`). After the landing:
- the soles are pinned;
- a two-leg IK runs when both feet are down;
- the kneeling leg and any planted fist are solved onto the floor;
- the head and arms trail the root by 1-2 frames.

The result is baked at 30 fps into the same keyframe format.

| Archetype | Celebration |
|---|---|
| Flier | Three-point landing → head lifts to the lens → push-off with a real step → coil → fist to the sky (overshoot, settle) → fists on hips |
| Heavy | Hammer fall → two-fist smash in a deep wide crouch (no splits) → hunched rise → arms gather → roar with the arms flung wide → arms crossed |
| Agile | Front flip → low perch with the hand planted → rise → point at the lens with the fist chambered → fist up |

Checks at 30 fps (`source/checks.json`, re-checked on the baked keys with the independent sampler `fk.py`):
- at most 30.1° of joint change per frame (only the Flier's fist-to-sky whip is at the limit; the Agile flip spin is excluded);
- no limb more than 0.05 studs below the floor;
- planted soles drift at most 0.042 studs per frame and at most 0.059 studs in total.

## Camera

There are three shots, all from the hero's front-left, so the camera never crosses the axis:
1. A low wide shot over the charge, the drop and the landing. It settles on the podium before contact.
2. A medium shot on the look, the push-off and the coil. It tracks the torso, never the head.
3. A low 3/4 hero shot. The release lands 0.25 s after the cut, then one continuous arc runs toward the front for the hold.

There is one decaying camera impulse on the landing. The letterbox and the kit banner (Arcade310) are kept, with the banner wipe moved onto the release beat.

## Safety

These are unchanged in MatchScoreClient310:
- skip after 1.5 s;
- camera, HUD and mouse restored on every path;
- a watchdog at REAL_END + 3 s;
- `Cinematic101Active` set;
- ReducedFlashes and Low effects respected.

In the stage:
- **ReducedFlashes:** no tint flash, no impact frame, steady lightning, lower lights and bloom.
- **Low:** no dust, debris, aura, haze or stars, and fewer particles.

The stage owns its Bloom and ColorCorrection and destroys them on every exit; the place's own effects are untouched. SunRays is not used because the sun is occluded inside the closed room; the rays are Beams instead. The client now preloads the textures. The cutscene ends at 5.6 s, inside the 7 s Results phase.

## Files and backups

- `ReplicatedStorage.SpiderCombat.MVPStage310` (rewritten, tagged 314)
- `ReplicatedStorage.SpiderCombat.MVPClips310` (re-authored)
- `StarterPlayer.StarterPlayerScripts.MatchScoreClient310` (texture preload and comments)
- Backups: `ServerStorage.UltimateBackups.{MVPStage310,MVPClips310,MatchScoreClient310}_pre314`
- Source and tools: [Media/MVP 314/source](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/source)

## Evidence

The Edit-mode stills come from a real-time stepped harness that freezes particle simulation at the capture time. They are sampled stills, not normal-speed playback.

| | Flier (Thor colour) | Heavy (Hulk colour) |
|---|---|---|
| 1 | [anticipation](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%201%20anticipation%200.42s.jpg) | [fall and charge](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%201%20fall%20and%20charge%200.45s.jpg) |
| 2 | [impact frame](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%202%20impact%20frame%200.60s.jpg) | [impact frame](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%202%20impact%20frame%200.62s.jpg) |
| 3 | [arrival stack](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%203%20arrival%20stack%200.80s.jpg) | [arrival stack](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%203%20arrival%20stack%200.86s.jpg) |
| 4 | [the look](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%204%20the%20look%201.30s.jpg) | [rise](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%204%20rise%201.55s.jpg) |
| 5 | [release](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%205%20release%202.18s.jpg) | [release](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%205%20release%202.24s.jpg) |
| 6 | [hold and banner](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Flier%206%20hold%20and%20banner%204.70s.jpg) | [hold and banner](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Heavy%206%20hold%20and%20banner%204.80s.jpg) |

Also captured:
- [an Agile landing](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Agile%20landing%200.90s.jpg);
- [a diagnostic top view](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20314/Diagnostic%20top%20view%200.72s.jpg).

The preview actor is the plain StarterCharacter, so costumes and faces were not reviewed.

## Checks run and not run

**Run:**
- loadstring syntax checks on all three scripts;
- a full-timeline Update for all 3 archetypes x 4 settings (normal, ReducedFlashes, Low, both with shake off), plus the skip path;
- a cleanup check: no stray folder or Lighting effect afterwards;
- Update cost of about 0.05 ms per frame (Edit mode, CPU only, not profiled on devices).

**Not run:**
- Play mode;
- a real client;
- network timing within Results;
- trails in motion (Trails do not render in the Edit harness);
- sound;
- mobile aspect ratios;
- a real hero costume.

These are pending in [Open issues](../../99%20Vault%20Administration/History/Open%20issues.md).

## Update 330 (2026-10-25): 5 variations, new arena

The owner asked for 5 animation variations plus better VFX, background and quality.

**Clips:** `ReplicatedStorage.SpiderCombat.MVPClips330` (new module). Flier, Heavy and Agile still map to V1–V3.
- V1: superhero landing
- V2: ground-pound roar
- V3: acrobat
- V4: power-up
- V5: swagger walk-in

Each clip is 4.6 s and baked at 30 fps with the extended 314 solver. Checks are in `Media/MVP 330/anim/checks_330.json`; references are in `anim/RECEIPT.md`.

**Stage:** `MVPStage310` is replaced by the 330 stage (backup `UltimateBackups.MVPStage310_pre330`).
- **Arena:** layered and deep (crowd tiers with flashes, truss light rigs, light shafts, a hero-colour emblem, haze, a gloss floor, a wet reflection).
- **Per variant:** each variation has its own VFX and 2–3 axis-safe shots.
- **Textures:** 13 new, with ids in its TEX table. Files are in `Media/MVP 330/stage/`.

**Play-tested in Studio:**
- All 5 variations, triggered with a real MVP310 payload: no MVP310 errors.
- V1 and V4 (power-up gold burst and rays) were checked in captures.
- V5 (walk-in, purple) was checked; it opens on a close crouch shot.
- The cutscene ends and fades to black at about 4.6 s, then the lobby returns.

**Not verified:**
- normal-speed review of every shot;
- mobile aspect;
- low-end performance;
- costumed heroes other than the default Spider-Man look.

Related: [Media/MVP 330/anim/README.md](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20330/anim/README.md) · [Media/MVP 330/stage/README.md](../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Media/MVP%20330/stage/README.md)
