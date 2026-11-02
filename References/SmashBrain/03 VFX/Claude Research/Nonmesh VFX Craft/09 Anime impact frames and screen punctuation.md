---
title: Anime impact frames and screen punctuation
tags: [vfx, anime, impact-frame, camera, screen-effects]
date: 2026-10-25
---
# Anime impact frames and screen punctuation

## Purpose
Add the anime "jolt" (impact frame, invert flash, micro-pause) to heavy hits and ultimates without making M1s exhausting or breaking the non-mesh rule.

## Mechanism (own words)
Impact frames are 1-3 frames of a radically restyled image at the moment of contact: inverted or two-tone colours, black silhouettes against white, radial lines. Fans credit them to animators such as Yutaka Nakamura, and they became a meme after One Piece's 2023 episodes. Genshin's impact frames use a white or desaturated overlay, then invert the screen colours for a single frame, last only 1-2 frames, and pair with a short FOV drop and a micro-pause (Zhongli). Game Developer's combat article: freezing on the most representative pose strengthens impact, white screen flashes (Ninja Gaiden) mark special hits, and brief camera shake can rescue a flat attack.

In Roblox this is **screen punctuation**, not world VFX. It lives on the camera or on the local client's post-processing, so it never replaces the spatial world effect. It decorates the frame where the world effect peaks.

## Roblox recipe: heavy-hit punctuation (local client of attacker and victim only)
Timeline relative to contact t=0:
| t (s) | Action |
|---|---|
| 0.000 | Freeze: attacker and victim AnimationTracks `AdjustSpeed(0)`; set world particles' `TimeScale` to 0 on the hit effect only |
| 0.000 | `ColorCorrectionEffect` under `Camera`: Saturation -1, Contrast 1, Brightness 0.15 (two-tone look) |
| 0.033 | Optional single "invert" frame: TintColor near white with Contrast 1, or a full-screen frame with one radial-lines ImageLabel at 40% opacity. Test which reads better |
| 0.050 | Restore ColorCorrection (Saturation 0, Contrast 0, Brightness 0) |
| 0.050-0.10 | Hit-stop ends (heavy: 0.10 s; see [hit-stop note](14%20Hit-stop%20and%20impact%20spacing.md)); restore speeds and particle TimeScale 1 |
| 0.05-0.25 | Camera: FOV +4 punch-in eased back over 0.2 s; positional shake amplitude 0.25 studs decaying over 0.18 s |

Rules:
- T1 M1s: **no** screen effects; camera shake of 0.05 studs at most, or none.
- T2: shake plus a 1-frame contrast pop, no invert.
- T3/T4: full punctuation, at most once per 1.5 s per client.
- Accessibility: provide a settings toggle to reduce flashes; never alternate inverts more than 3 times per second.

## Failure checklist
- The flash hides that the world effect is weak (judge the world effect with punctuation off first).
- Screen effects replicated to every player in the server.
- Invert flashes stacking from many hits.
- The freeze also stops UI or audio (freeze only the involved rigs and effects).
- The ColorCorrection object left at non-default values after a cancel (always restore in a cleanup path).

## Sources
- [Genshin stylized VFX breakdown](https://www.vfxapprentice.com/blog/genshin-impact-stylized-vfx-breakdown): read; 1-2 frame impact frames, invert, FOV drop and micro-pause.
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): read; freeze on the representative pose, white flashes, camera shake.
- Know Your Meme "Impact frames" and the Yutaka Nakamura Wikipedia entry: search-result summaries only.
- Roblox post-processing guide, local import (`.../Documents/environment/post-processing-effects.md`): Camera-parented effects show only to that player; ColorCorrection properties. Online: https://create.roblox.com/docs/environment/post-processing-effects
- ParticleEmitter.TimeScale (0 freezes), local reference import.

## Evidence limits
The exact ColorCorrection values for a convincing two-tone frame haven't been tested. Whether TimeScale 0 halts a flipbook mid-frame is unverified.

## Next test
Prototype on one heavy hit in a test place. Record 60 fps at normal speed with punctuation on and off, and have a reviewer pick the one that "hits harder" without flagging eye strain.

Related: [Track index](INDEX.md) · [Lights, post-processing and camera effects](26%20Lights%20post-processing%20and%20camera%20effects.md) · [Speed lines and smears](10%20Speed%20lines%20smears%20and%20directional%20streaks.md)
