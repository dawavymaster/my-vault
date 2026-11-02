---
title: "MVP 330 stage reference receipt"
tags: [mvp, cutscene, vfx, references, receipt]
date: 2026-10-25
status: sampled-stills-reviewed
---

# MVP 330 stage reference receipt

Related: [Stage README](README.md) · [MVP cutscene](../../../../../01%20Cutscenes/SMASH%20Production/MVP%20cutscene.md) · [Reference-first workflow](../../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

**Review mode for every row:** sampled stills only. I extracted labelled frames from the local MP4s with PyAV into contact sheets, or opened the vault's existing JPG frames. There was no continuous playback and no audio. The contact sheets are working files in the session scratchpad and were not kept.

## Victory, reveal and backdrop references

All videos are in `04 Characters and Pop Culture/Directed Production/Character Direction/Media/`.

| Source (path, times) | Observed | Adapted in 330 |
|---|---|---|
| Marvel Rivals announcement trailer, `DA4iVv4MARE.mp4`, 78 / 82 / 86 / 90 / 94 / 98 s | 82 s: a hero framed by a concentric hexagonal tunnel in the hero's colour. 94 s: a swirling crescent energy shell that wraps the hero. 98 s: radial burst rays behind a leaping hero. | The holographic emblem and its rotating ring frame the pose in the hero colour. The V4 charge vortex uses crescent swirl rings that orbit the body. The existing god rays are kept. |
| Marvel Rivals "Spider-Man" reveal, `sP5IMuE_wCM.mp4`, 33 / 34.5 / 35.5 / 36.5 / 38 / 40 s | 38 s: a large, faint emblem shape sits behind the final pose. 36.5 s: a full white frame. | The emblem sits behind the hero on the camera axis at about 55% opacity, so it frames the hero without competing. The white frame is rejected (owner: never blinding white). The tint flashes are hero colour and last 2 frames. |
| Marvel Rivals "Wolverine" reveal, `wUsWBsuNITg.mp4`, 27 / 29 / 30 / 31 / 33 / 35 s | 30 s: a dark red field. The hero is rim-lit hard in the signature colour, with claw-coloured streaks. | Two signature-colour rim SpotLights behind the hero switch on with the reveal and pop on the release. The key light stays warm. |
| Injustice 2 gameplay reveal, `bmStDMvtAWg.mp4`, 6 / 14 / 22 / 30 / 46 / 62 s | 22 s: a dark, reflective, engraved circular floor with a teal rim and a warm pool. 30 s: a low close-up with a hot rim. The sets are dark with practical lights. | A floor gloss card with engraved concentric rings and radial seams. A wet reflection strip under the hero. A dark arena where light comes from practical rigs. |
| Injustice 2 "Introducing The Flash", `XUjNuGvtyz8.mp4`, 50 / 53 / 56 / 59 / 62 / 65 s | 56 and 59 s: a tunnel of radial speed streaks during the super. 62 s: a dust ring spreading over a circular inlaid arena floor. | V1's impact-frame speed-line card. V2's floor dust front and the floor's inlaid rings. |
| Injustice 2 Superman trailer, `8uMh88xLKqA.mp4`, 70 / 78 / 86 / 92 / 96 / 100 s | 86 and 92 s: near-black frames with drifting warm bokeh and a dim rim-lit figure. 96 s: a white flash. | The deep-background bokeh particles and the haze cards. The white flash is rejected again. |

## Non-mesh VFX technique frames

All frames are in `01 Cutscenes/References/cutscene-vfx/frames/`.

| Source (path) | Observed | Adapted in 330 |
|---|---|---|
| Smile_Dev pack 3, `pack3/pack3-12.32s.jpg` | A flat violet swirl that sweeps around a body at ground level, with dust. | V3's spin-streak crescents along the flip, and V4's flat swirl rings. |
| `pack3/pack3-22.15s.jpg` | Concentric wind rings around the body, with a vertical streak. | V4's charge stage: swirl rings at several heights, and a column core. |
| `pack3/pack3-30.75s.jpg` | A wide molten crater with glowing chunks and haze. | V2's crater card: glowing radial fractures that cool from the hot tint to the hero colour and clear by about 1.4 s. |
| `pack3/pack3-35.67s.jpg` | Curved blades rising, ember sparks, and a scorched ring on the ground. | V4's release: radial sparks, floor rings and the column burst. |
| Chromatic Opus, `chromatic/chromatic-12.27s.jpg` | A halo ring above the body, a ground ring and a dust swirl. | V4's sphere shock ring at chest height, plus the floor ring pair. |
| `chromatic/chromatic-02.37s.jpg` | A white bloom that covers the screen. | Rejected. Bloom stays at 0.32, with short pulses of 0.5 at most. |
| JJS, `jjs/jjs-12.38s.jpg` and `jjs/jjs-19.60s.jpg` | Cold aura particles that hug the R6 body and hands. | The torso-following aura box, which builds through V4's charge. |
| Sukuna showcase, `sukuna/sukuna-05.43s.jpg` | A red radial speed-line frame around the character. | V1's impact frame: a grey world, a hero-tint silhouette and radial speed lines. |
| Asta, `asta/asta-11.03s.jpg` | A full white frame. | Rejected. |

## Vault text read (no imagery)

- `01 Cutscenes/SMASH Production/MVP cutscene.md` (the 314 receipts and engine findings);
- `01 Cutscenes/Claude Research/Cinematography Trailers/18 Stage dim and abstract space during supers.md` (the stage dim as a time-out signal; rim-light the hero);
- `.../G Battlegrounds Genre/45 Finishers and kill moments.md`;
- the director prompt, notes 06 and 08 of the Directed Production Modeling and Cinematic VFX track, and the Forge non-mesh playbook.

## Limits

- Sampled stills cannot establish motion timing. The beat durations still come from the 314 measurements and the animation specialist's Meta.
- No reference shows a Roblox MVP or victory screen. Overwatch and Marvel Rivals MVP behaviour is known from web text only (see the 314 receipt).
