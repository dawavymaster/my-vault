---
title: Arena runtime budgets collision destruction and VFX readability
date: 2026-10-14
tags: [smash, research, performance, collision, streaming, vfx]
review_scope: Current Roblox documentation inspected. All budgets and test procedures are proposals requiring measurement in the actual game.
---

Related: [VFX modeling and map curriculum](VFX%20modeling%20and%20map%20curriculum%20INDEX.md)

The useful performance target is a readable, responsive arena under its expected combat load. A single hero effect in an empty scene does not represent a battleground match. Test overlapping attacks, multiple remote players, destruction, camera movement and the return from a cinematic together. The goal is to preserve the information players need while spending detail where it makes a visible difference.

For SMASH proposals and tests, only G abilities may stun or knock down. Ordinary visual flinches must remain cosmetic with defender controls intact. Existing approved knockback and slowdown remain unchanged; this performance study neither prohibits them nor expands their effects. Decorative debris and camera feedback must not introduce a new ordinary control restriction.

Roblox’s performance guidance recommends testing on a baseline device, reusing mesh and texture assets, limiting transparency overdraw and considering streaming. Its example draw-call and triangle counts are examples from a hypothetical device test, not universal SMASH budgets. Establish local limits from measurement rather than copying numbers from a tutorial. [Design for performance](https://create.roblox.com/docs/performance-optimization/design)

## Separate visual richness from collision complexity

A detailed visual mesh does not need equally detailed collision everywhere. A broad wall can use a simple boundary; a doorway needs an opening that matches what the player sees. Decorative rubble can be nonblocking when its role is purely visual. The right choice depends on interaction, not on how expensive the asset was to model.

Roblox provides collision-fidelity modes with different approximations. Its documentation notes that default decomposition can be inaccurate for openings and cavities. Inspect actual collision results instead of assuming a more expensive setting makes every asset correct. [CollisionFidelity documentation](https://create.roblox.com/docs/reference/engine/enums/CollisionFidelity)

For a future arena audit, walk and dodge along walls, cross thresholds diagonally, land near cover and rotate the camera against large props. Record the exact location of a snag. Distinguish a visible geometric obstacle from an invisible collision boundary. A smooth-looking rock that catches the character repeatedly is still a poor gameplay asset.

## Treat destruction as a state transition

Every destructible object needs an intact visual state, a gameplay collision state, a debris state and a reset policy. They may change at different times, but the differences must be intentional. A visually broken wall with intact collision misleads escape attempts. A visible wall with no collision misleads cover decisions. A reset that restores geometry around a player needs an established occupancy rule.

Cosmetic fragments should have a bounded lifetime and ownership. Repeated impacts should not accumulate invisible instances or leave permanent lights. Restoring the map should include removal of residual dust emitters and temporary props, not only replacement of the original mesh. The existing destruction implementation must be inspected before any changes; this note does not authorize replacing it with a new system.

## Reduce remote effects without hiding combat information

Separate essential cues from decorative layers. The essential set might include the attack origin, dangerous area, contact confirmation and persistent hazard boundary. Decorative layers might include distant motes, fine secondary sparks, elaborate afterimages and extra lights. A reduced-detail version should preserve the essential set even when the attacker is far from the local camera.

Do not reduce an enemy’s dangerous-area cue so aggressively that the player loses information needed to evade it. Similarly, an effect’s apparent radius should not grow when higher quality adds decoration. The same attack should communicate the same gameplay footprint across quality settings. Differences in brightness or particle richness should not imply different damage or range.

Choose distance and visibility tiers from the intended camera and playtest evidence. Avoid inventing a universal distance threshold in research notes. A large ultimate may remain relevant farther away than a small melee accent. An offscreen effect may need audio or a minimal directional cue rather than its full particle treatment. Those are product decisions to test, not automatic renderer rules.

## Plan cinematic streaming and recovery

Roblox streaming can load and unload Workspace content dynamically, and current documentation describes model-level controls and level-of-detail behavior. A cinematic camera moving away from the player therefore needs a deliberate content-availability strategy. Do not assume the camera target is loaded simply because its world position is known. [Instance streaming documentation](https://create.roblox.com/docs/workspace/streaming)

Keep the return to combat robust if a distant scenic set is unavailable. A fallback shot can use closer scenery or a simpler background without changing the authoritative combat result. Do not make the entire map persistent merely to protect one cinematic; evaluate the smallest required content group and its actual memory cost. Feature availability and current project settings must be checked at implementation time.

## Record a repeatable test matrix

Use the same short combat sequence for comparisons: movement through one route, two simultaneous attacks, a destruction event, a permitted G knockdown and a cinematic return. Capture the device, graphics setting, player count, camera location and effect variants. Record frame-time behavior and memory alongside visual observations. Average frame rate alone can hide a noticeable hitch at the exact contact beat.

Include a miss, an interrupted attack and a target that disappears. Hit markers and red reaction flashes should follow the existing confirmed-hit pathway rather than particle contact or the local camera’s impression. Temporary visual proxies should not independently award damage. The research proposes validation of these boundaries; it does not change current damage balance.

A passing result preserves readable opponents, reliable movement and correct feedback under overlap. If reducing one decorative layer removes a hitch without weakening those essentials, that is a quality improvement. If optimization makes dangerous attacks ambiguous, revise the reduced version rather than accepting the loss as unavoidable.

<!-- knowledge:concepts -->
## Knowledge connections

Focused production notes derived from this research; the evidence scope above remains unchanged.

- [Effect phases and primary shapes](../../../../14%20Studio%20Production/Knowledge/Concepts/Effect%20phases%20and%20primary%20shapes.md) — What should the player understand before during and after an effect?
- [Screen occupancy and combat readability](../../../../14%20Studio%20Production/Knowledge/Concepts/Screen%20occupancy%20and%20combat%20readability.md) — How much spectacle can fit before opponents disappear?
- [Choosing sprites beams trails or meshes](../../../../14%20Studio%20Production/Knowledge/Concepts/Choosing%20sprites%20beams%20trails%20or%20meshes.md) — Which representation fits the shape the player must perceive?
- [Beam endpoints and power paths](../../../../14%20Studio%20Production/Knowledge/Concepts/Beam%20endpoints%20and%20power%20paths.md) — Can a viewer follow the energy from its source to its destination?
- [Camera ownership and safe return](../../../../14%20Studio%20Production/Knowledge/Concepts/Camera%20ownership%20and%20safe%20return.md) — What happens if the cinematic ends in the least convenient way?
- [Startup threat and recovery as promises](../../../../14%20Studio%20Production/Knowledge/Concepts/Startup%20threat%20and%20recovery%20as%20promises.md) — What can each player do when a move succeeds or fails?
- [Confirmed outcomes and visual feedback](../../../../14%20Studio%20Production/Knowledge/Concepts/Confirmed%20outcomes%20and%20visual%20feedback.md) — Which event is allowed to say that a hit happened?
- [Silhouette detail and viewing distance](../../../../14%20Studio%20Production/Knowledge/Concepts/Silhouette%20detail%20and%20viewing%20distance.md) — Which model details survive the camera that players actually use?
- [Modular kits and playable clearances](../../../../14%20Studio%20Production/Knowledge/Concepts/Modular%20kits%20and%20playable%20clearances.md) — Can repeated parts form varied spaces without changing their rules?
- [Arena landmarks routes and visual noise](../../../../14%20Studio%20Production/Knowledge/Concepts/Arena%20landmarks%20routes%20and%20visual%20noise.md) — Can a player find the next useful position during a fight?
- [Interface state before motion polish](../../../../14%20Studio%20Production/Knowledge/Concepts/Interface%20state%20before%20motion%20polish.md) — What action or condition does this visual state actually represent?
- [Performance budgets from repeatable scenes](../../../../14%20Studio%20Production/Knowledge/Concepts/Performance%20budgets%20from%20repeatable%20scenes.md) — What does expensive mean on the device and situation that matter?
- [Temporary objects and interruption cleanup](../../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md) — Who removes each temporary thing and when?
- [Project constraints and evidence freshness](../../../../14%20Studio%20Production/Knowledge/Concepts/Project%20constraints%20and%20evidence%20freshness.md) — Which note governs the next production decision?
- [Controlled comparisons and useful conclusions](../../../../14%20Studio%20Production/Knowledge/Concepts/Controlled%20comparisons%20and%20useful%20conclusions.md) — What changed and what evidence says it helped?
<!-- /knowledge:concepts -->
