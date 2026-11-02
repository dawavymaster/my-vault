---
title: "VFX degradation that preserves meaning"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, vfx, performance]
status: research-and-original-guidance
implementation_tested: false
---

# VFX degradation that preserves meaning

## Evidence and scope

The official [Roblox particle guide](https://create.roblox.com/docs/effects/particle-emitters) discusses screen coverage, overlapping transparency, device differences and flipbook behavior under memory pressure. I read the body sections covering these constraints. Riot's [clarity article](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) provides the related principle that presentation should reflect gameplay importance. The tier design below is an original SMASH proposal; no device benchmark or effect export was performed.

## Quality tiers are authored variants

A reduced-quality effect should communicate the same event with fewer decorative layers. Blindly lowering every count can remove a warning while leaving expensive atmosphere. Begin with the semantic minimum: what must the player know, and which visible or audible element carries it? Then decide which layers can simplify independently.

Separate anticipation, travel, contact and aftermath. For each phase record its essential cue, identity cue and optional richness. A directional anticipation mark may be essential; small orbiting sparks may be optional. The final impact may retain a compact readable shape while reducing secondary wisps. A lingering cloud may shorten without changing the point where damage occurred. Gameplay state must not be inferred from optional visual particles.

## Create an explicit degradation ladder

Use a small number of named variants with stable intent. The highest variant adds richness after the action already reads. The middle variant preserves identity and spatial relationships with restrained layering. The lowest variant preserves direction, timing and contact with the simplest supported representation. These are design labels, not claims about a platform's built-in quality settings.

For every omitted layer, write why its absence is safe. If the explanation is “the player probably will not notice,” inspect again. If removing a ring changes perceived danger area, the ring is carrying essential information and needs a replacement or a different simplification. If reducing particles changes the apparent duration of the move, distinguish visual fade from the actual gameplay lifecycle.

Render the tiers side by side using the same action, camera and background. Then compare normal playback. A lower tier can appear clear in a still while losing the travel direction between frames. Evaluate with multiple concurrent abilities and near-camera effects. Record actual measurements only after real tests; neither particle count nor file size alone proves performance.

## Worked SMASH example

A Spider-Man web impact has a traveling strand, a contact burst and secondary web wisps. The essential information is the line connecting source and contact, followed by the result at the target. The high tier may add small strands and a richer burst. The low tier should keep the main connection and readable contact while dropping decorative filaments. It should not become a generic white explosion that loses character identity.

For a Hulk ground impact, reducing airborne debris and dust can improve visibility. But if the only readable contact is hidden inside a removed particle layer, the low version will feel disconnected from the animation. Move that contact information into a compact persistent core cue before reducing surrounding richness. The camera should not need extra shake to conceal the missing event.

For a long cinematic, budget by simultaneous occupancy rather than the total number of cues authored. An intense one-second moment and a persistent forty-second fog field have different costs and storytelling roles. Establish what remains active after each cut and after cancellation. This is a review procedure, not an invitation to change approved ability timing.

## Failure modes and acceptance

Reject tiers that alter apparent attack reach, hide essential warnings, or change target identification. Reject uniform count reductions without reviewing outcomes. Watch for giant transparent quads whose low particle count disguises high screen coverage. Watch for overdraw at close range, overlapping aftermath from repeated moves, and cold-load behavior that was never tested.

Acceptance requires preserved semantic cues, stable character identity and measured performance on agreed test conditions. Save before/after capture, device/context information, concurrency and actual observations. Do not claim “optimized” from inspection alone. Where tools cannot measure performance, write the remaining test and avoid invented frame-time numbers.

## Claude prompt

“Design high, medium and low effect variants around the same gameplay meaning. List essential cues before decorative layers. Show all variants under identical cameras and concurrent effects. Report measured costs only when tested, and prove that simplification preserves direction, contact and recovery.”

Related: [Attention budget](07%20Shared%20attention%20budget.md), [Non-mesh depth](08%20Non-mesh%20depth%20under%20camera%20motion.md), [Trail language](10%20Trail%20language%20and%20temporal%20shape.md), [Index](INDEX.md).
