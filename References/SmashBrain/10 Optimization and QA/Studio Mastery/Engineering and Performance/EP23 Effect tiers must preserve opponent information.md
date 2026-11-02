---
title: "Effect tiers must preserve opponent information"
date: 2026-10-25
tags: [smashbrain, engineering, vfx-lod, telegraphs, multiplayer]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Effect tiers must preserve opponent information

## Evidence and distinct decision

Roblox's optimization guidance supports reducing rendering work while preserving aesthetic goals and gameplay requirements. It specifically treats transparent overlap as view dependent. Source: [Optimize your game](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/optimize-your-experience), relevant body sections read 2026-10-25. This study turns that broad constraint into an original multiplayer effect-tier contract. It does not claim that Roblox supplies an automatic telegraph-preserving VFX LOD system.

## Original information contract

An effect tier should preserve what an opponent needs to perceive: attack direction, dangerous region, arrival timing and the distinction between anticipation, active contact and aftermath. Richness can vary while those meanings remain stable. A low tier that removes the warning but retains the impact gives the player less actionable information; matching damage rules alone does not make the presentation equivalent.

List invariant cues separately from optional layers. For a directional blast, the invariant could include a compact charging origin, a readable travel axis and a clear contact event. Extra sparks, broad atmospheric glow and a long decorative tail might be adjustable. These examples are authoring decisions to review, not universal classifications. An apparently decorative silhouette can carry character identity or distinguish two dangerous moves.

Do not select quality from distance alone. A near effect behind the camera, a large distant effect filling the image and an effect whose warning is partly occluded have different presentation needs. Distance can be one input, but the tier design needs camera relevance, projected coverage, concurrent effects and gameplay significance. Neither an on-screen point nor a distance threshold proves occlusion; retain the distinction documented in EP15.

## Transitions and consistency

Changing tiers during an activation can cause a visible pop or a misleading second anticipation. Define which decisions are latched at activation and which may change continuously. A short impact may use one chosen representation throughout its lifetime. A long ambient effect may permit gradual changes. A gameplay-critical moving cue needs continuity of direction and phase even when its decorative layers change.

Add hysteresis or another deliberate transition policy when a fluctuating condition would otherwise switch tiers repeatedly. Choose thresholds from observed behavior and the actual artistic envelope; do not copy arbitrary distances from an unrelated game. Record the previous tier and reason for change in a bounded diagnostic trace so flicker can be connected to decisions rather than blamed on the animation clip.

## Concrete multiplayer fixture

Use a future isolated encounter with an attacker, target and bystander. Give the target a reduced presentation tier and the attacker a richer tier. Trigger the same declared action schedule. Compare when each participant can identify the dangerous direction and phase, while keeping server rules identical. Include two overlapping attacks whose color or silhouette differences matter.

Now cross a proposed tier boundary during anticipation and during the tail. Confirm that the target does not lose the sole warning cue, see a restarted charge, or confuse the aftermath for a new active region. Compare a busy scene where optional layers are reduced with a quiet scene where full richness remains. These are proposed runtime cases; no multiplayer fixture was executed here.

## Acceptance and limits

The optimization succeeds only if the identified rendering cost improves and the information contract remains readable in continuous motion. Preserve timing, silhouette, spatial direction and move differentiation. A lower particle count is an implementation detail. It is not evidence that players can still make the intended decision.

For SMASH, maintain nonmesh spatial construction and the Green Lantern exception. Preserve current R6 locomotion, approved control windows and Theme089/Inked Steel. A quality setting must not secretly alter hitboxes, recovery or knockdown policy. Keep cosmetic degradation separate from authoritative gameplay changes, and make unknown visual parity explicit until viewed from the relevant participants.

## Claude task prompt

“Define the information every participant must retain before creating a cheaper effect tier. Preserve direction, danger region, anticipation and contact timing. Test tier transitions and overlapping moves from attacker, opponent and bystander views. Reduce optional richness only after proving that the remaining cues are readable and the measured cost improves.”

Related: [Depth versus occlusion](EP15%20Depth%20cues%20without%20false%20occlusion%20claims.md), [Render attribution](EP22%20Separate%20particle%20updates%20from%20transparent%20rendering.md), [Pool saturation](EP25%20Pool%20caps%20and%20memory%20evidence%20without%20false%20leaks.md), [Index](INDEX.md)
