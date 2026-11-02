---
title: "One-shot camera versus cutting for R6 acting"
tags: [research, cutscene, camera, god-of-war, one-shot, claude-campaign, track-b]
date: 2026-10-25
---

# One-shot camera versus cutting for R6 acting

**Purpose:** decide when a SMASH cutscene, or a section of it, should be a continuous camera move (God of War style) and when it should be cut, given the acting and animation costs of each.

## Mechanism (own words)

- Santa Monica's *God of War* (2018) used a **documentary-style no-cut camera**. Erica Pinto's GDC 2019 talk describes developing it, with **live-action previs** using cardboard props, and stresses communication across disciplines. Dori Arazi's talk frames the camera as a route to deeper emotion. The game's director had previously pitched the idea elsewhere and met resistance (GameSpot).
- A continuous camera has no cuts to hide timing errors, mismatched contacts or teleports. Every frame of both performers and the camera path must be valid. It rewards **staging in depth** and choreography that moves *around* the camera.
- Cutting allows cheating (resetting positions between shots, choosing the best angle per action) but costs spatial continuity and can interrupt movement (Bordwell).

## R6 decision matrix

| Situation | Prefer | Why |
|---|---|---|
| Hero intro walk-in to pose | One-shot (orbit or push) | Builds presence; one body, few contacts |
| Flurry with many hits | Cut (or a one-shot *with* a static, wide framing) | Each hit needs its best angle; cuts hide resets |
| Emotional decision / turn | One-shot push-in | Continuity of thought; the head-leads cascade plays uninterrupted |
| Climax impact | Cut to an impact accent, then wide | Punctuation; consequence framing |
| Two-character dialogue confrontation | Sustained two-shot plus a few OTS shots | Both bodies act; axis clarity |
| Transformation / power-up | One-shot orbit 90–180° | Shows the change in 3D; good for non-mesh VFX depth |

**One-shot requirements on R6:**
1. Root and HRP world paths must be continuous. No teleports between beats.
2. The camera path must be authored as a smooth curve with eased velocity, avoiding Linear camera keys that produce corners.
3. Bodies must stay in frame. Plan the camera path on the top-down floor plan (see [two-character staging](30%20Staging%20two%20characters%20axis%20distance%20and%20status.md)).
4. Hidden-intersection cheats (LEGO style) need a single angle, so in a moving one-shot they may become visible. Re-check every frame.
5. The vault bridge experiments found camera-parent drift and exact-FOV boundary failures. Verify camera export in the destination before committing to a long one-shot.

**Hybrid (most SMASH cutscenes):** use one-shots for the intro, the turn and the button, and cut for the escalation and climax. That spends the continuity cost where it pays off emotionally.

## Failure checklist

- [ ] The choice of one-shot vs cut is justified per section.
- [ ] Any one-shot has continuous root paths and a smooth camera curve.
- [ ] Bodies stay in frame at all times during a one-shot.
- [ ] No intersection becomes visible during camera motion.
- [ ] The exported camera matches the authored one (FOV, parent drift checked).

## Sources and what was read

- GDC Vault, Pinto talk description: https://gdcvault.com/play/1026390/Keyframes-and-Cardboard-Props-The. Search summary. The video is gated.
- Game Anim, Arazi talk summary page: https://www.gameanim.com/2021/08/17/creating-a-deeper-emotional-connection-the-cinematography-of-god-of-war/. Fetched (promotional summary only).
- GameRevolution, God of War cinematography beyond the no-cut camera: https://www.gamerevolution.com/features/525735-god-of-war-cinematography-explained. Search result only.
- GameSpot, the one-shot idea rejected for the Tomb Raider reboot: https://www.gamespot.com/articles/a-really-cool-god-of-war-ps4-feature-was-rejected-/1100-6457602. Search result only.
- Bordwell, intensified continuity: https://davidbordwell.net/blog/2007/05/27/intensified-continuity-revisited/. Fetched.
- Vault: [Measured Blender bridge checks](../../Directed%20Production/Eclipse%20and%20Animation/03%20Measured%20Blender%20bridge%20checks%20and%20limits.md).

## Evidence limits

No God of War footage or talk video was watched. The decision matrix is an original proposal.

## Next exercise

Author the intro of one cutscene both ways, as a 4-second one-shot orbit and as a 3-shot cut version. Export both and compare readability and the time each took to fix errors.

Related: [Track B index](INDEX.md) · [Shot pacing](29%20Shot%20pacing%20and%20length%20for%20faceless%20performers.md) · [Camera calibration and shot-to-shot continuity](../../Directed%20Production/Eclipse%20and%20Animation/08%20Camera%20calibration%20and%20shot-to-shot%20continuity.md) · [A surrounding camera move must establish threat](../../../01%20Cutscenes/Studio%20Mastery/Cinematics%20and%20R6%20Combat/61%20A%20surrounding%20camera%20move%20must%20establish%20threat%20and%20preserve%20orientation.md)
