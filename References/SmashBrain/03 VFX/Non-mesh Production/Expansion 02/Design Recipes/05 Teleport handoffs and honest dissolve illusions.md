---
title: Teleport handoffs and honest dissolve illusions
tags: [research, vfx, non-mesh, teleport, dissolve, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Teleport handoffs and honest dissolve illusions

## Two places, one understandable action

A teleport effect must explain departure, absence and arrival without inventing a visible flight path. A dissolve effect must explain how a visible object becomes absent, while an afterimage indicates a previous pose. These can coexist, but they are not synonyms. This original recipe uses Doctor Strange's portal identity and an isolated test rig as contexts. It does not add teleportation to any hero, change the approved Q behavior, or replace the specific existing Flash, Reverse-Flash and A-Train afterimage treatments.

Martin Blasina's Niagara Flash breakdown describes separate body-following electrical emission, particles left behind, and start/end effects. The creator also describes packing three graphic functions into different texture channels and animating a character-material parameter. These are Unreal-specific authoring mechanisms. The useful distinction is between attached, residual and endpoint roles; it does not prove that Roblox natively selects those RGB channels in the same way or supports the same material animation. Only the written breakdown was reviewed here, with no viewing of its videos or screenshots. [Creator Flash breakdown](https://blasart.artstation.com/projects/3q2V1o).

## Capability boundary before the effect brief

Particles can leave a body-shaped neighborhood, and the original body can become less visible, but that does not automatically create a continuous per-pixel dissolve across its surfaces. This prototype will use an honest visibility handoff with a moving decorative edge. If the body fades as whole parts, describe it that way. If the edge cannot conform to every accessory, keep the limitation visible in the review instead of calling it a perfect dissolve. Do not promise a custom noise cutoff shader or mesh-surface particle sampling without verified engine support and implementation evidence.

No new visible custom mesh is imported. Native particles, beam arcs and original textures provide the effect. The approved test avatar or existing prop remains an existing asset. Full-body clone afterimages are not a default part of this recipe. A pre-rendered silhouette graphic would be view-dependent and must be labeled as such; it is not a freely rotating duplicate of the real character. For a later authorized speedster task, retrieve the specific owner-approved real-model treatment rather than substituting this generic fixture.

| Layer and job | Carrier and space | Orientation | Phase and failure |
|---|---|---|---|
| Departure focus | Compact particle or beam accents around a stable source pose | Follows the selected body or hand frame until handoff | Anticipation; jittering roots destroy the setup |
| Decorative disappearance edge | Ordered accents progressing across named body regions | Authored local frames; no claim of true surface clipping | Departure; edge and body visibility must not contradict each other |
| Released residue | World-space particles born near the departure pose | Detaches after the event | Absence; must not move with the arrived character |
| Destination marker | Small world-space endpoint cue | Ground or portal orientation supplied explicitly | Before or at arrival as allowed by the design; wrong location is misleading |
| Arrival focus | A separately owned endpoint burst | Aligns with arrival pose and local surface | Arrival; should not reuse a stale departure transform |
| Settling accent | Brief directional streak or fading symbol | Anchored to the completed endpoint | Recovery; must finish without holding the body invisible |

## The handoff contract

Define a departure pose, destination pose, accepted relocation event and presentation timeline. Gameplay relocation remains owned by the existing authoritative system. The visual script may prepare an endpoint cue and respond to the accepted event, but must not decide that teleportation happened because a particle marker fired. If the relocation is denied or cancelled, the appearance must recover at the valid location. A delayed event should not leave the player permanently absent while the effect waits for an expected frame.

Treat departure and arrival as different effect instances sharing a cast identity. The source-bound preparation follows its source only until the specified release event. Departure residue then stays at the departure location, even if the original carrier instantly moves. Arrival uses its own established transform. Reusing one attachment hierarchy by moving it between endpoints is tempting, but can drag active particles, draw a giant Trail bridge or trigger callbacks at the wrong location. The prior lifecycle notes provide the disable, clear and rebind principles; inspect their actual runtime consequences later.

Write restoration ownership explicitly. If a fixture temporarily changes body visibility, it must save the prior values and restore only changes it owns. Cleanup cannot simply set every descendant visible; some accessories or game systems may intentionally hide parts. Likewise, an old cast must not restore a new cast's visibility state. These are proposed architecture requirements, not a tested solution in the current live character controller.

For rigid R6, stage one readable preparation pose and one readable arrival pose. Avoid showing the same stance instantaneously at a new location while a decorative smear suggests that the body bent through nonexistent joints. A slight whole-body reorientation can establish arrival direction, but the planted foot and root must agree. Do not add a full turning animation merely to hide a coordinate error. Review the action with all particles disabled before deciding the effect needs more energy.

## Author an illusion that survives the camera

An ordered disappearance edge can move from feet to shoulders through a small set of body-local emitters. The original proposal is to coordinate those accents with a broad visibility transition, not to promise surface-accurate erosion. Avoid attaching so many bright accents that the entire body becomes a flashing silhouette. The head and hands should remain recognizable long enough to establish intent before the handoff.

AI may draft a graph with departure, accepted relocation, arrival and restoration states, plus an envelope for each visible layer. Require an explicit failure branch for cancellation and missing destination data. Offline validation can catch a branch that never restores visibility, but cannot prove that the disappearance looks coherent. The implementation review must show uninterrupted normal-speed playback including the last recovery frames, because the most serious defect may occur after the attractive burst has ended.

Textures should form a small original family: directional breakup, endpoint flare and optional symbol fragment. Give each a stable origin and a transparent end state. If a generated atlas changes its central object from frame to frame, the sequence will pop even when alpha fades smoothly. Request consistent silhouette evolution, then inspect the actual cells. Record provenance and upload status; discovering a beautiful source texture does not establish permission to reuse it.

## Failure matrix and lower tier

Test a short relocation, long relocation, elevated arrival, wall-adjacent arrival, interrupted preparation, missing destination and rapid repeated casts. Rotate the camera during the absence interval. Check that no flat card suddenly reveals a side edge, no residue follows the wrong endpoint and no old cleanup callback reveals a character during a newer effect. Verify spectator and opponent presentation separately if they use different visibility paths.

The reduced tier should keep departure and arrival identity, the authoritative timing and a reliable end state. Remove decorative breakup, secondary symbol fragments and extra afterimage-like accents first. A low tier that makes the body vanish with no arrival cue may be unfair even if it performs well. A high tier that obscures the destination longer than the actual action is equally problematic. The artistic sequence must respect the actual combat window.

## Claude construction and rejection prompt

“Read the current hero and owner-specific movement notes, inspect actual teleport or portal footage, and then build a separate non-mesh visibility-handoff fixture. Return both endpoint transforms, relocation authority, source-follow cutoff, residue ownership and visibility-restoration strategy. Label whole-part fading, planar silhouettes and decorative erosion honestly. Demonstrate cancellation, repeated casts, an invalid destination and full recovery in normal-speed footage. Reject Trail bridges, dragged residue, camera-facing fake clones, hidden final bodies and callback races. Do not modify approved speedster afterimages, Q controls, locomotion or gameplay.”

## Related

- [Doctor Strange](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Doctor%20Strange.md) — portal and gesture identity.
- [The Flash](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/The%20Flash.md) — preserve existing special afterimage preferences.
- [Spatial magic recipe](../../Design%20Recipes/05%20Spatial%20magic%20with%20an%20open%20center.md) — endpoint framing and open centers.
- [Effect cancellation and replay](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) — shared cast identity and cleanup ownership.
- [Trail history](../../Engine%20and%20Lifecycle/03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md) — prevent false teleport bridges.
- [Trail and Beam visual study](../../Visual%20Studies/04%20Trail%20and%20Beam%20construction%20visible%20in%20the%20editor.md) — inspect actual carrier construction.
- [Projectile wake intervals](03%20Projectile%20wakes%20and%20air-pressure%20intervals.md) — continuous path versus discontinuity.
- [Shield boundary cues](02%20Shield%20contact%20and%20refraction-like%20cues.md) — distinguish visual illusion from renderer capability.
