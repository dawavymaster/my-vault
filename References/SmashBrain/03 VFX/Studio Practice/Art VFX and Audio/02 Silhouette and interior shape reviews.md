---
title: "Silhouette and interior shape reviews"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, modeling]
status: research-and-original-guidance
implementation_tested: false
---

# Silhouette and interior shape reviews

## Evidence and scope

Valve's Moby Francke and Randy Lundeen present character creation as silhouette, interior shapes, model sheet, model, skin and in-game result. Their [GameFest presentation](https://steamcdn-a.akamaihd.net/apps/valve/2008/GameFest08_ArtInSource.pdf), pages 13–17, describes matching modeled silhouette to the sheet and evaluating the three-quarter design using screenshots and paintovers. I read these slide texts. The method below is original SMASH adaptation, not a reproduction of Valve assets or their complete pipeline.

## Design the hierarchy before surface detail

The primary question is which shapes make a character recognizable at actual gameplay distance. For rigid R6 characters, costume silhouettes must work around a block torso and fixed-length limbs. Use shoulder mass, head outline, hands, chest motif and equipment deliberately. A detailed texture cannot rescue a confusing head-to-shoulder relationship. A large helmet can improve a portrait while hiding the direction of a punch in gameplay.

Write a shape contract with three levels. Primary masses establish identity and stance. Secondary masses establish function: plates, belts, cuffs, boots and attachment regions. Tertiary detail establishes finish: seams, scratches and fasteners. Primary approval asks whether the character reads and can perform its intended action. Secondary approval asks whether construction and moving clearances make sense. Tertiary approval asks whether close views reward attention without breaking larger grouping.

## A usable Blender review sequence

Render the body and accessory collection from front, side, rear and three-quarter inspection cameras. Capture the gameplay camera with the character at near, typical and far distances. Use a neutral background initially and then an approved arena context. Those are different tests: clean-background success does not guarantee recognition against architecture or effects.

For silhouette review, use one solid value and remove internal lines. For interior-shape review, use three broad value groups. For material review, restore surface properties. Keep each stage. When a late texture edit degrades recognition, the three-value version identifies lost information without requiring the agent to rebuild the model.

In three-quarter views inspect overlaps, not just widths. Does the shoulder plate erase the neck? Does the weapon cross the face? Does the forearm merge with the torso? Does the cape's largest fold suggest the wrong movement direction? Negative space is an authored shape. An opening between arm and chest may matter more than dozens of costume seams.

## Worked SMASH example

Consider an Iron Man adaptation with large forearm armor and a bright chest center. The first version has many grooves, but a raised arm merges with the shoulder. Do not add line detail. Adjust the physical armor's local profile or the approved ability pose so a clear gap survives from the gameplay camera. Keep approved locomotion untouched. Check the reverse view to ensure the correction did not produce a hollow or disconnected joint.

Show the same pose with the intended non-mesh repulsor effect at reduced preview intensity. Armor must communicate wrist direction before the effect appears. If the wrist reads only because a beam is present, the model/pose relationship remains weak. Conversely, glow should not occupy the sole negative space separating hand from face. This is a joint model, animation and VFX review rather than three independent approvals.

For Hulk, the useful test may be hand-to-torso scale and planted leg separation. For Spider-Man, it may be the contrast boundary between bent torso and raised thigh. These are examples of review questions, not permission to change canonical proportions or the live roster. For each character, name the two or three identity-bearing shapes before choosing an adaptation. Preserve recognizable differences instead of forcing every hero into one muscular silhouette.

## Failures and checks

Common failures include judging only neutral standing poses, accepting a beauty render as all-angle proof, adding spikes to compensate for weak proportions, and making costume pieces collide during the actual attack. Another is treating perspective screenshots as orthographic blueprints; resolve camera fit before remodeling.

Accept the primary model only when reviewers can identify facing, action direction and equipment at target gameplay size. Accept secondary detail only when it survives key action poses without broken attachment or blocked sightlines. Accept tertiary detail only when it improves a specified close view. Record failed views as precisely as successful ones. No asset has passed these checks merely because this note exists.

## Claude prompt

“Review silhouette before materials. Provide front, side and three-quarter evidence plus the intended action pose. Identify the most damaging overlap and the smallest repair. Retain successful shapes. Defer microdetail until the revision remains readable with effects disabled and from the player's camera.”

Related: [Reference-fit cameras](01%20Reference-fit%20cameras%20before%20geometry.md), [Stylization constraints](05%20Stylization%20as%20a%20constraint%20system.md), [Shared attention](07%20Shared%20attention%20budget.md), [Index](INDEX.md).
