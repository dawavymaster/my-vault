---
title: Projectile wakes and air-pressure intervals
tags: [research, vfx, non-mesh, projectile, speed, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Projectile wakes and air-pressure intervals

## The problem is direction through time

A bright head with a long tail is not automatically a convincing projectile. The head must remain attached to the authoritative path, the wake must explain past motion, and contact must end or transform that relationship. Air-pressure accents can suggest speed around a flying character or a heavy projectile, but they must not resemble permanent hoops welded to the object. This original study suits a separately authorized Iron Man repulsor presentation, Superman rush accent or existing ranged attack. It does not change their trajectories, movement behavior, damage or approved locomotion.

Yoli's comet development thread is useful because the creator documents problems rather than only a polished result. They describe a ribbon that felt disconnected from its head, a desired twisting accent, an arrangement that appeared limited to one axis, and work still needed on projectile movement. The prototype uses a mesh head and Niagara. We borrow the diagnostic questions about unity and arbitrary directions, not its assets or a claim of Roblox compatibility. Only the creator's written posts were reviewed; embedded GIFs and videos were not inspected here. [Creator development thread](https://realtimevfx.com/t/yoli-sketch-38/14796).

## Original layer contract

| Layer and job | Carrier and space | Orientation | Phase and likely failure |
|---|---|---|---|
| Readable leading shape | A compact particle cluster or short Beam arrangement | Follows the path's intended forward direction | Launch and travel; camera-facing circular glow alone loses direction |
| Narrow motion history | Trail between two deliberate moving attachments | Separation defines ribbon width; test facing choice | Travel; teleports create false connecting sheets unless cleared |
| Detached wake fragments | Particles released behind the leading shape | Flow-relative at birth, then world-space motion | Travel and short decay; locked particles look like a rigid tail |
| Pressure collar | Several short curved Beams or authored ring particles | Plane approximately transverse to path; placement is explicit | Discrete acceleration beats; repeated identical collars resemble a tunnel |
| Ground passage cue | Local dust or air streaks near confirmed nearby surfaces | Surface-relative, not attached to projectile height | Only when spatially justified; high-altitude dust is a failure |
| Terminal event | Local impact burst and truncated remaining wake | Contact normal and incoming direction are separate inputs | Confirmed impact or chosen timeout; do not play hit art for every miss |

This prototype imports no visible custom mesh. Existing weapons, armor and bodies remain untouched. The native rendered strips and particles create an appearance around an independently controlled path. An air-pressure collar is a stylized speed cue, not a simulated shock wave or a claim about a particular real-world speed. Do not infer physics from a dramatic ring.

## Separate distance sampling from time sampling

Begin by drawing the projectile path without effects. Identify whether it is straight, curved, homing or discontinuous, and whether its published visual position is interpolated. Record where the visible nose should be relative to the actual collision representation. Do not offset the whole effect merely to make a screenshot line up while leaving it behind the hit during motion. If the path data arrives late, the renderer needs an explicit catch-up policy rather than silently stretching its leading shape across the gap.

Choose which wake accents are tied to elapsed time and which are tied to distance traveled. With time-based births, a slow segment becomes dense and a fast segment sparse. With distance-based births, spacing can remain stable but a fast frame may cross several thresholds. The original proposal is to author prominent pressure collars as a small event schedule, while fine wake fragments may use a bounded distance sampler. Cap catch-up work and record omitted decorative events; do not replay an entire missing trail in one bright burst.

Define a stable local frame along the path. A world-up cross product becomes unreliable when the tangent approaches that up vector. Claude should specify an alternate reference direction or frame-continuity method and test it, not paste a convenient look-at formula without considering vertical travel. Also handle zero displacement, abrupt direction reversals and the first sample. Otherwise the pressure ring can flip ninety degrees even though the projectile moves smoothly.

Use the same path fixture in six principal directions, two diagonals, a curved turn and a vertical arc. This catches the single-axis success documented by the reference creator without assuming their exact bug exists here. Compare the plain attachment scaffold with the textured result. A rotating texture can conceal an incorrectly rotated carrier, while a plain scaffold exposes the mistake immediately.

## Choreograph pressure instead of decorating speed

Give each prominent collar a reason to appear: departure, a deliberate acceleration, a close pass, or deceleration at contact. It should expand or fall behind in a way that explains the moving head. A stream of evenly sized rings traveling with the projectile is a useful science-fiction motif in some contexts, but does not communicate shed pressure by itself. State which visual meaning is intended before choosing the carrier behavior.

Keep the narrowest, strongest directional cue near the head. The tail can broaden and break as it ages, with less contrast than the front. If the oldest residue remains brightest, viewers may aim at where the projectile was. If the whole trail pulses to maximum brightness whenever the head impacts, the impact appears stretched backward through space. Direct contact locally, then let or force the remaining history end according to the cast's explicit lifecycle.

A fast close pass benefits from a short-lived environmental response at the nearest valid surface. It does not require changing global wind, generating debris everywhere or adding camera shake for every observer. Local dust must have a plausible source and stay subordinate to the projectile. When the path is far above the arena, omit the ground layer instead of projecting it down an arbitrary distance. This is a readability choice, not new collision logic.

## Authoring artifacts and visual acceptance

Ask AI for an editable graph containing trajectory input, frame construction, distance accumulator, collar events, tail envelope and terminal cleanup. Name every unit. A curve labeled speed must say whether it represents path speed, texture scroll, particle launch speed or a multiplier on effect time. Separate these controls in the prompt and in any generated configuration. The prior Beam and Forge notes explain why similar names are not interchangeable contracts.

The texture brief should describe a pointed leading silhouette, broken tapered wake strokes and sparse collar fragments. Request original high-contrast masks with transparent padding and stable pivots; do not request a screenshot of a finished cinematic as a usable sprite. Retain proof of origin and the upload dependencies. All texture readiness, runtime hierarchy and appearance remain untested until an actual prototype is rendered.

Review head-on, side-on and trailing camera views. In the head-on view, confirm the leading shape is still locatable without a giant opaque disc. Side-on, confirm the tail follows the real path and stops at contact. From behind, confirm the oldest residue does not hide the opponent. Include a deliberately low frame-rate playback or constrained-device test later; offline sampling alone cannot establish how the actual Trail renderer fills gaps.

## Reduced tier, failures and Claude prompt

Keep the head, one narrow history layer and a clear terminal response. Remove secondary collars, distant dust and extra wake breakup first. A budget reduction that leaves only a large glowing dot may save objects but lose travel direction. A successful lower tier should communicate the same attack state even when its ornament is less rich. Profile projected coverage and concurrent effects rather than assuming non-mesh means inexpensive.

“Inspect a relevant moving-projectile reference before building. Author one non-mesh projectile fixture with unchanged trajectory authority. Return the path-frame strategy, time-versus-distance birth policy, bounded catch-up rule, texture provenance and cast cleanup. Show vertical, diagonal, curved, stopped and teleported cases, with the plain scaffold visible in one diagnostic pass. Reject detached tails, frame flips, fake impact on timeout, surface dust without a surface and preserved Trail history across discontinuities. Preserve existing Superman, Iron Man and speedster movement. This is appearance research, not permission to add new dash rings or avatar copies.”

## Related

- [Superman](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Superman.md) — heroic air movement and current ability context.
- [Iron Man](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Iron%20Man.md) — directed mechanical energy context.
- [Blade motion recipe](../../Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md) — distinguish wake from contact.
- [Trail lifecycle](../../Engine%20and%20Lifecycle/03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md) — discontinuity and reuse.
- [Beam axes and UV](../../Engine%20and%20Lifecycle/02%20Beam%20paths%20need%20attachment%20axes%20and%20texture%20units.md) — path frames versus texture flow.
- [Visible Trail and Beam construction](../../Visual%20Studies/04%20Trail%20and%20Beam%20construction%20visible%20in%20the%20editor.md) — plain-renderer comparison.
- [Teleport handoffs](05%20Teleport%20handoffs%20and%20honest%20dissolve%20illusions.md) — discontinuity semantics.
- [Weather integration](06%20Weather%20layers%20that%20respect%20the%20arena.md) — local dust versus global environment.
