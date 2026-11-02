---
title: "Camera orbit exposes billboard assumptions"
date: 2026-10-17
tags: [vfx, non-mesh, camera, spatial-design, research]
status: researched-proposal
implementation: false
---

# Camera orbit exposes billboard assumptions

## Evidence boundary

The official [ParticleOrientation enumeration](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/enums/ParticleOrientation.yaml) distinguishes camera-facing, world-upright camera-facing, velocity-parallel, and velocity-perpendicular modes. Those names describe orientation rules, not solid geometry. In a [creator's custom-particle question](https://devforum.roblox.com/t/how-particles-follow-the-camera/1329696), River showed cards aimed individually at the camera position; replies distinguished that from a common camera direction. That is a useful reported construction problem, not proof of Roblox's internal billboard algorithm.

Everything below is an original design and verification proposal. No native scene was created. The problem is especially relevant to Green Lantern rings, Doctor Strange seals, and Cyclops beam accents: an image can have a persuasive front silhouette while providing misleading depth when the spectator moves. A texture that depicts a shaded sphere may remain round from every view, but its painted highlight does not establish a physically coherent surface. Design the effect around what the representation can communicate reliably.

## Define the camera domain before choosing the carrier

List the views in which the effect must work. A combat aura needs the owner's ordinary camera, an opponent's view, a nearby bystander's side view, and the view from above a ledge. A tightly staged cinematic insert may have a narrower domain, but that does not automatically excuse the transition back into combat. Mark the first frame at which normal camera freedom returns. Any surviving particles must remain acceptable after that frame.

Distinguish direction cues from decoration. A painted starburst may face the viewer because its purpose is to announce a contact instant. A long projectile body has a stronger directional obligation. If its silhouette changes from a spear to a disk when the camera circles, the representation is changing the perceived attack. A decorative halo can tolerate that ambiguity more readily than a reach boundary. The test therefore asks whether the camera change alters gameplay interpretation, not merely whether a card becomes visible.

Use a temporary coordinate fixture: an origin marker, an intended forward arrow, three fixed witness posts, and a target silhouette. These are diagnostic objects, removed from any production export. Freeze the proposed emitter's parent transform while moving only the review camera. If the apparent forward direction follows the camera rather than the arrow, identify the responsible layer. Do not rotate the whole attack toward the viewer as a blanket repair; that would move spatial meaning with the spectator.

## Compare three constructions with one art source

Prepare a single neutral texture and three candidate arrangements: one broad card; several smaller world-distributed sprites; and a central path with sparse side accents. Keep the overall effect bounds and event duration comparable. This comparison is intended to isolate representation, so do not give the favored arrangement a brighter texture or more polished timing. Render each candidate at the same sequence of views when implementation is authorized.

At the front, note readable contour, directional center, and the space left around the fighter. At quarter view, note whether accents continue to imply the same axis. At side view, examine whether depth collapses or an unrelated plane becomes dominant. From behind, inspect whether the attack accidentally implies reversed travel. At close range, look for individual card edges, overlarge texture detail, and sudden disappearance near the camera. These are separate failures; averaging them into one beauty score conceals the necessary fix.

For a ring, decide whether it represents a flat portal opening, a spherical field's equator, or a moving shock front. The first may legitimately have a thin side profile. The second requires other depth cues if the player must perceive a surrounding field. The third needs displacement or timing that establishes propagation. Calling all three a “3D ring” loses the distinction that should drive construction.

## Avoid camera compensation that becomes a new artifact

View-dependent opacity is a candidate artistic technique, not a universal solution. If a broad accent becomes too dense end-on, reducing its contribution near that view may help. However, calculate whether the adjustment removes the only attack cue for the threatened opponent. Keep a stable source or contact cue that does not vanish with the correction. Any threshold should blend over an interval rather than flip at one dot-product value.

Do not use the camera's instantaneous rotation to inject random particle motion. That creates screen-relative swimming when the player pans. Separate the world transform of the effect from presentation parameters such as optional opacity compensation. Record which parameters depend on the camera so a future assistant can audit them. A camera-dependent shader illusion and a world-dependent path should not share an unexplained transform owner.

Low-quality variants should preserve the axis and the contact instant first. Removing decorative side sprites may be preferable to reducing every layer until the whole effect becomes uncertain. A static screenshot cannot establish whether that simplification behaves well during an orbit; retain the orbit comparison as a required review artifact.

## Claude construction and rejection prompt

Author a non-mesh prototype specification for a Green Lantern charge ring with a deliberately open center. State the intended spatial object, the allowed camera domain, and each layer's carrier and orientation rule. Provide three representation candidates using the same art budget. Do not claim volumetric scattering or geometry from a circular silhouette. Produce a review plan with front, quarter, side, rear, overhead, and close views. For every view, predict one likely failure and name the parameter or representation change that would address it. Preserve the current gameplay camera, approved locomotion, and G-only control-denial rule. The first implementation belongs in an isolated test scene, not the live game.

Reject a result if its aim direction moves with the spectator, its only threat cue disappears end-on, or the artist compensates for a flat carrier by adding uncontrolled brightness. Accept only after the intended spatial meaning survives the required views. At this research stage, those are acceptance conditions still awaiting native evidence.

## Related work

- [Build volume cues without claiming volume rendering](02%20Build%20volume%20cues%20without%20claiming%20volume%20rendering.md)
- [Transparency stacks need background and overlap trials](06%20Transparency%20stacks%20need%20background%20and%20overlap%20trials.md)
- [Prove spatial claims with adversarial review views](12%20Prove%20spatial%20claims%20with%20adversarial%20review%20views.md)
- [Existing camera tests](../../R6%20Production/Direction%20and%20VFX/Camera%20tests%20for%20beams%20particles%20and%20trails.md)
- [Shield illusion boundaries](../../Non-mesh%20Production/Expansion%2002/Design%20Recipes/02%20Shield%20contact%20and%20refraction-like%20cues.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
