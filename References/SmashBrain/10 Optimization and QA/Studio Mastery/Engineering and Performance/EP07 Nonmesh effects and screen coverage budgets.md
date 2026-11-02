---
title: "Nonmesh effects and screen coverage budgets"
date: 2026-10-25
tags: [smashbrain, research, engineering, vfx, nonmesh, rendering]
review_state: original-synthesis-primary-docs
runtime_tested: false
---

# Nonmesh effects and screen coverage budgets

## Production question and evidence

Two effects use the same number of particles, but one causes a much larger frame-time spike. Roblox's particle guidance identifies particle pixel size and overlapping transparent layers as relevant rendering costs; effects also vary with graphics quality. ParticleEmitter attachments provide a spatial origin, while the effect's appearance still depends on its texture and orientation. Source: [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters), Roblox Creator Hub, accessed 2026-10-25. The proposed budget method below is original production guidance, not a measured engine cost formula.

## Original SMASH adaptation

The owner's nonmesh preference is about the construction and spatial quality of effects, not permission to make every move a flat full-screen flash. A layered effect can use particles, beams, trails, lights and attachments with intentional depth, direction and timing. Green Lantern constructs retain their approved mesh exception; physical props remain a separate category. Keep those artistic constraints while measuring the real rendering problem.

Build an effect-role sheet before reducing density. Name the anticipation cue, contact accent, directional travel cue, material response and aftermath. Identify which layer communicates gameplay and which adds richness. If all layers are removed uniformly at low quality, the move may become unreadable. Preserve the core event and silhouette first; reduce redundant overlap, duration or off-axis embellishment according to the role sheet.

Screen coverage matters because the same world-space burst can occupy a small corner in a bystander view and nearly the whole display in the attacker's close camera. A budget should therefore include camera distance, simultaneous effect count, duration and overlap, not only emitter count. A thin streak crossing the subject may be cheaper and clearer than several large translucent clouds, but that remains a hypothesis until captured on the target device.

## Concrete profiling experiment

Choose one authored impact and freeze its intended timing. Define three camera views: the directed attack view, a close spectator view and an ordinary gameplay distance. Use a controlled number of simultaneous copies representing a plausible combat peak. Record frame-time behavior with the complete effect, then disable one layer at a time in an isolated test copy. Compare the visual consequence as carefully as the timing difference.

If removing a broad glow improves the expensive frame while removing tiny sparks barely changes it, investigate glow coverage and overlap. Do not conclude that sparks are universally cheap or glows universally forbidden. The same layer can have different costs at another distance or quality setting. Repeat only the comparisons needed to resolve that uncertainty, and keep the original capture as the baseline.

Use a quality-preserving candidate: tighter texture alpha bounds, shorter redundant tails, fewer simultaneous broad layers, or a role-specific distant variant. Ensure the attack's spatial direction remains legible. A lower-resolution texture is not automatically a solution to overdraw, and replacing particles with mesh sheets would violate the intended construction constraint unless separately approved.

## Failure signatures and acceptance

Watch for the worst hitch when the camera enters the effect, low-quality settings removing the only warning cue, target silhouettes disappearing behind additive layers, and an aftermath that accumulates during repeated attacks. Also inspect the transition out of the effect; a hard pop may indicate pooled state or cleanup timing rather than the visual design itself.

Acceptance combines a measured reduction in the identified frame-time spike with preserved anticipation, contact readability, spatial depth and character identity. Record exactly which device and graphics level were tested. There is no universal emitter limit in this study, and no claim that the current live effects exceed a budget. Any numeric budget must be established from a real target-device baseline and the game's concurrent action design.

The authoring handoff should retain editable VFX Forge intent where available, plus a clear runtime lifetime contract. Tool fluency does not replace visual review: the effect must be inspected in motion and from relevant viewpoints. This batch reads documentation and designs experiments; it does not report new footage or a runtime performance result.

## Claude task prompt

“Map this nonmesh effect into functional layers and identify the gameplay-critical cue. Profile its worst screen coverage at three relevant viewpoints. Change one expensive layer at a time, preserve depth and directed timing, and compare the result visually. Do not substitute mesh sheets, erase warning cues, or claim a universal particle budget.”

Related: [EP06 Frame pacing across hitstop and effects](EP06%20Frame%20pacing%20across%20hitstop%20and%20effects.md), [EP08 Pooled effects and delayed expiry races](EP08%20Pooled%20effects%20and%20delayed%20expiry%20races.md), [EP10 First playable readiness beyond preload completion](EP10%20First%20playable%20readiness%20beyond%20preload%20completion.md), [Batch index](INDEX.md)
