---
title: "Heroes Battlegrounds kick and effect decay"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Heroes Battlegrounds kick and effect decay

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Source and review

[BG Master — Green Hero Character Showcase](https://www.youtube.com/watch?v=WeCt7cRRQLY), uploaded 2025-10-19, metadata duration 229 seconds. Twelve overview frames and 18 closer samples at 0.35-second spacing between 37.0 and 42.95 seconds were inspected. This historical community footage is a visual reference, not evidence of current gameplay values or the game's plugin pipeline.

![Overview](Media/heroes-green-sheet.jpg)
![Detailed interval](Media/heroes-kick-sheet.jpg)

## What the samples show

The closer strip contains multiple demonstrations. The first is the tail of an aerial variant: a low circular green accent, dust and broken ground surround the characters. The Overkick section begins at roughly 39.1 seconds with distance between the character and target. At 39.45 a bright green-white mass and directional accents grow around the attacker. The 39.8 sample is almost consumed by the white-green peak; the character's detailed pose is not readable there. At 40.15 a broad curved accent and smoke still occupy the attack area. At 40.5 the density has fallen substantially. At 40.85–41.9 the scene is comparatively clear and spacing is readable. A Focus Shot demonstration starts at 42.25, so its green silhouette and star-like impact must not be counted as Overkick's recovery.

The overview distinguishes compact base actions from much larger ultimate framing. At 140 seconds the image has a strong cyan treatment that hides much fine scene detail. At 215 seconds a tall warm light column and bright cross-shaped base dominate the darkened composition. These are different visual solutions, not a requirement to maximize brightness on every ability.

## Original production interpretation

The useful pattern is a short, dominant peak followed by substantial visual clearing. The actual contact instant and exact flash duration cannot be measured from 0.35-second samples. A future animation task must review the continuous interval and individual frames around contact before assigning frame counts. Do not certify smooth footwork from this sheet; the most energetic frames obscure the limbs.

For a SMASH kick, block the support transfer and the whole-body rotation with effects disabled. The rigid R6 leg cannot acquire a realistic knee simply because a reference human or anime character has one. Use root placement, torso angle, hip rotation and silhouette deliberately within the owner's crouch/kick standard. Maintain the support foot's intended contact through the load and pivot, then give the recovery a designed landing or return to guard. If the pose reads only when the camera shakes, the pose is not ready.

In Forge, create a low-cost contact core, a directional curved accent and a separately timed residue layer. The core should disappear before the residue finishes, so the aftereffect can convey motion without hiding the actors. Prototype the directional accent using approved Beam/Trail components; do not assume the source uses them. Test an oblique camera so the curve does not collapse into an unintelligible line. Turn bloom off temporarily to judge whether the texture and silhouette carry the effect.

Use two comparison captures: all layers, then secondary layers muted. If muting the secondary layers improves the perceived strength of contact, the hierarchy needs revision. A high-energy effect should still leave the player able to identify the target and the next useful action. Treat the sampled whiteout as a design tradeoff to evaluate, not automatic evidence of superior quality.
