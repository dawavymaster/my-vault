---
title: "Jujutsu Shenanigans punch and camera study"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# Jujutsu Shenanigans punch and camera study

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Source and sample boundary

[MGaming17 — Jujutsu Shenanigans Full Showcase](https://www.youtube.com/watch?v=FzWr0lAesXc), uploaded 2026-05-08, metadata duration 2,819 seconds. This is a community capture of the game, not a developer explanation. Twelve overview samples cover the first ten minutes, and 18 closer samples cover 54.0–60.8 seconds. The remaining majority of the downloaded video was not reviewed. No claim is made about current balance, popularity ranking or which authoring plugins the game used.

![Overview](Media/jjs-showcase-sheet.jpg)
![Punch sequence samples](Media/jjs-punch-sheet.jpg)

## Visible action structure

The closer sequence begins with two characters aligned on a dark road whose white edges give strong perspective cues. Across 54.0–55.6 seconds the attacker and defender are compact in frame; small limb changes and close positioning dominate rather than a giant persistent effect. At 56.0 seconds a large environment/debris interruption occupies much of the image. By 56.4–56.8 seconds the actors are legible again beside a crosswalk. At 57.2 seconds the defender is elevated inside pale curved accents; at 58.0–59.2 the characters are separated, with the attacker in the foreground and the defender farther down the road. A new labelled finisher demonstration begins around 59.6, so do not treat the whole sampled strip as one uninterrupted attack.

The overview also shows restrained close-range effects beside much larger awakening/cinematic treatments: the dark red scene and bright vertical accents at 360 seconds create a very different visual mode from the ordinary street encounters. The video labels provide move context, but samples do not reveal server hit windows or exact animation frame counts.

## Original SMASH adaptation

Use the road-edge lesson as a staging principle: the viewer needs a stable reference to see travel, spacing and recovery. In a new cinematic prototype, place simple floor guides and keep one readable camera axis while blocking the attack. Only remove the guides after contact and travel are understandable. If the environment is changing during the impact, restore a stable spatial reference quickly.

Build a contact ledger before animating a punch string. For each strike identify support foot, torso facing, striking limb, target point and planned recovery. Establish one decisive body action per beat rather than vibrating both arms while the root remains inert. The sampled capture is not detailed enough to prescribe its exact poses; derive and test an original rigid-R6 solution.

A finisher should differ by composition and consequence, not simply by hiding the same weak body mechanics under more brightness. First inspect the body-only version, then the body plus impact core, then all secondary layers. If the core cannot be located at the actual contact point, fix the anchor before adding streaks. Preserve SMASH's approved gameplay/control rules; visible launch, knockdown and environment destruction in the reference are not permission to add them to ordinary SMASH attacks.

For camera acceptance, record actor and opponent views in the authorized prototype. A camera that makes the attacker exciting may make the defender unable to judge spacing. The proposed standard is a readable direction before contact, a short emphasis at the peak and a useful return to spatial context. Exact timings must come from the current move brief and actual playback, not from these coarse samples.

Related: [Heroes kick comparison](Heroes%20Battlegrounds%20kick%20and%20effect%20decay.md) · [Cross-game transfer matrix](Cross-game%20animation%20and%20VFX%20transfer.md).
