---
title: VFX formation as directed energy transport
date: 2026-10-24
tags: [smash, non-mesh-vfx, motion, formation]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# VFX formation as directed energy transport

## Primary instruction source

[VFX Apprentice's design discussion](https://www.vfxapprentice.com/blog/10-league-of-legends-vfx-design-tips), from the training organization founded by former Riot artist Jason Keyser, emphasizes directional shapes, meaningful timing and restrained layering. I read the article body; embedded videos were not watched. Its stronger prescriptive statements are not universal physics laws. The energy-transport exercise below is an original SMASH authoring proposal.

## Give formation a visible cause

An effect should not merely appear at full size and remain bright. The viewer should understand where it begins, how it gathers or spreads, what changes at release and where its residue goes. This is especially important for non-mesh effects because spatial structure must come from coherent origins and motion rather than a solid shell.

Write a formation sentence before authoring: “Small elements converge on the palm, compress briefly, then release along the aim direction.” That sentence defines a causal sequence. It does not prescribe a specific particle count or forbid stylization. It gives the artist a basis for rejecting motion that contradicts the effect's intended behavior.

## Spatial and temporal plan

Define source regions, transport paths, focal region, release direction and disappearance rule. Separate motion of the emitter from motion of emitted elements. A moving wrist can carry the source while previously released particles remain in world space. If everything follows the wrist rigidly, the effect may look attached rather than emitted. Choose deliberately for the character fantasy.

Build formation in readable phases. Early motion establishes direction. Mid-phase motion clarifies concentration or expansion. Release changes the system's behavior. Dissipation reduces structure and returns visibility. Avoid giving every layer the same start, speed and lifetime; identical timing often makes a complex effect feel like one flat animated stamp.

Use variation within a common flow. Randomness should add texture around the dominant motion, not erase it. For a gathering effect, a minority of errant sparks can add energy while most elements reinforce convergence. For an outward shock, early travel should explain the origin. A uniformly random sphere has no clear directional statement.

## Worked SMASH example

A hypothetical Thor charge gathers short lightning branches toward the physical hammer. The main branches establish the hammer as the cause. Smaller particles can follow different local paths but should support the same overall gathering action. At release, the dominant path turns toward the target, while residual branches decay near the source. The effect remains non-mesh; the hammer remains a physical prop.

Review the formation with the character silhouette visible. If the source disappears inside a bright ball, the causal story is lost. Reduce overlapping layers or separate their timing before adding brightness. Review the defender view too: convergence that is clear from behind the attacker may appear as unrelated flashes from the target side.

For a Spider-Man web cue, the formation may be intentionally brief. The outlet, extension and contact still need a coherent relationship. A long magical gathering phase would contradict the mechanical character of the action unless the specific move calls for it. The same process produces different timing because character identity and gameplay meaning differ.

## Failure modes and acceptance

Reject full-size effects that appear without preparation when preparation is required to read the action. Reject arbitrary orbiting layers, contradictory inward/outward motion and residue that continues the wrong phase after release. Do not use a mesh sphere as a shortcut around the non-mesh rule; Green Lantern constructs are the explicit exception.

Acceptance requires the viewer to identify origin, phase change and direction at normal playback. A contact sheet can diagnose shapes but cannot prove coherent flow. When implemented, inspect the actual Forge-authored/exported candidate and its lifecycle, including interruption and repeated activation. This study provides direction only and changes no ability timing or current combat rule.

## Claude direction

“Describe the effect's causal motion in one sentence. Author source, transport, focal region, release and dissipation as distinct phases. Keep randomness subordinate to the flow. Review the actual motion from attacker and defender views, and repair contradictions before adding more layers.”

Related: [Flipbook keys](13%20Flipbook%20keys%20erosion%20and%20loops.md), [Perspective dialects](14%20Perspective-specific%20VFX%20dialects.md), [Surface grounding](16%20Surface-aware%20effect%20contact%20and%20grounding.md), [Index](INDEX.md).
