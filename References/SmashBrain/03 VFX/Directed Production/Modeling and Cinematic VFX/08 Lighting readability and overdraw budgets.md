---
title: "Lighting readability and overdraw budgets"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Lighting readability and overdraw budgets

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Verified performance facts

Roblox's performance guide recommends a real baseline device, notes that Studio's emulator is not a memory-accurate device test, and warns about transparency overdraw. Its example draw and triangle counts illustrate a measured budget rather than a universal limit. The particle guide separately connects screen coverage and overlapping transparent layers to GPU cost. [Design for performance](https://create.roblox.com/docs/performance-optimization/design), [particle documentation](https://create.roblox.com/docs/effects/particle-emitters).

## Treat lighting as direction

A cinematic light is useful when it clarifies the actor, supports the material and guides attention through the action. It should not make every surface equally bright. Begin with the focal relationship: face against background, fist against torso, weapon against sky or target against impact residue. Choose a value separation that survives the planned camera move. A bright rim can reveal a contour, but a rim on every character and prop can flatten the hierarchy into a collection of glowing outlines.

Separate the light that explains form from the effect that announces energy. A charge can illuminate an actor briefly, but the face and body should remain understandable before and after that accent. If the hero disappears whenever the effect turns off, the base shot lighting is incomplete. If the effect's brightest phase removes all material information, reduce its dominance or change the composition. Preserve the owner's instruction against blinding white coverage and excessive bloom.

Material review and lighting review belong together. A broad highlight on rough armor can communicate weight; the same highlight on a badly smoothed panel can expose a shading defect. Avoid changing a material every time a light reveals a problem without diagnosing the cause. Compare a neutral material view, the intended material under neutral lighting and the complete shot. That three-way comparison can distinguish model, material and lighting responsibilities.

## Budget the shot's busiest moment

Count the worst overlap, not only the average quiet frame. A forty-second sequence may contain one impact where several particle systems, transparent trails, animated props and camera-facing accents occupy most of the screen. That moment can be both the visual climax and the performance failure. Identify it in the shot plan and maintain a reduced-cost candidate early. A beautiful preview that stalls at the climax undermines the animation timing the team worked to achieve.

A useful worksheet records active emitters, approximate overlapping screen coverage, distinct large textures, visible characters, animated accessories and concurrent background effects. The worksheet does not replace profiling; it helps choose where to profile first. Two effects with the same particle count can have very different costs when one fills the view and the other occupies a small contact region. Similarly, reducing triangle count on an opaque prop may do little for a frame dominated by transparent smoke.

## Remove the least meaningful work first

Identify the visual hierarchy: essential contact, force direction, character-specific signature, environmental response and decoration. Reduce decoration first. Shorten residue that no longer contributes to the next shot. Reuse appropriate textures instead of importing a unique large sheet for every small variation. Preserve the semantic cue in the low tier. A low-quality player still needs to understand where the attack started, what it hit and when the field becomes clear.

Avoid treating transparency as the only solution to clutter. Making every layer faint can create a washed-out image while leaving many overlapping surfaces. Remove redundant layers, narrow their spread or move them away from the protected action region. Adjust timing so competing peaks do not all occur in the same instant unless the composition intentionally supports that. A designed hierarchy can improve both legibility and cost.

## Review movement and accessibility together

Camera shake, bloom, flashes and motion blur can amplify impact, but they can also conceal contact and impair comfort. First inspect a stable version of the shot. Add only the contribution that improves the intended sensation, and verify how it combines with any existing camera director. Two independently authored shake systems can create jitter that resembles an animation bug. A comfort-reduced version should retain the storytelling information without depending on violent screen movement.

Check the final aspect ratios used by the game and any trailer deliverable. A safe open area beside the face in a wide composition may vanish in a narrower crop. The answer is not automatically to scale every effect down; sometimes the camera or blocking must change. Record the crop for which a candidate was approved. A separate marketing crop is a new composition check, not proof that the gameplay view already works there.

## Evidence required later

For implementation, capture normal-speed motion on the baseline device, the busiest interval, frame-time or relevant profiler evidence, low/high graphics views and the reduced-cost version. This research pass performed no device benchmark and establishes no FPS guarantee. Use [material continuity](04%20Materials%20and%20UVs%20across%20camera%20cuts.md), [spatial composition](06%20Spatial%20non-mesh%20VFX%20as%20shot%20composition.md) and [the acceptance packet](09%20Directed%20visual%20acceptance%20and%20production%20prompts.md) to turn a vague demand for polish into specific decisions and visible proof.
