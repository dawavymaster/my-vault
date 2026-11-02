---
title: "Curved ribbons expose sampling and twist errors"
date: 2026-10-17
tags: [vfx, non-mesh, trails, sampling, research]
status: researched-proposal
implementation: false
---

# Curved ribbons expose sampling and twist errors

## Native behavior and proposal boundary

The official [Trail API](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Trail.yaml) says MinLength controls when attachment movement creates a new segment; below that distance, current endpoints move instead. FaceCamera affects existing and future segments, and existing segments can remain after emission stops. These documented behaviors do not provide a public arbitrary historical-segment insertion interface. The diagnostic methods below therefore distinguish native Trail tests from an explicitly custom beam-chain alternative.

This note is original proposed guidance, not a tested trail system. Its focus is the shape of a curved ribbon under limited sampling and changing orientation. The earlier lifecycle note already covers stopping and clearing history; here the question is why a sword sweep or speed ribbon can look faceted, twisted, or detached even when its cleanup works correctly.

## Two moving endpoints define a changing strip

Think of the attachment pair as the two edges of a small cross-section. Moving that cross-section through space leaves a strip. Translating it smoothly does not guarantee that the strip remains untwisted: the pair can rotate, swap apparent sides, or pass through each other. A diagnostic texture with a bright leading edge and darker trailing edge makes that behavior visible. A uniformly glowing ribbon may hide it until a camera angle suddenly reveals a fold.

For a rigid R6 limb, place the intended attachment pair in a clear local frame and document which edge corresponds to which side of the swing. Do not invent elbows or wrists to repair the effect. If the existing animation changes the limb's orientation abruptly, the VFX author should report that interaction and propose an isolated attachment adjustment or animation review without replacing approved locomotion.

The width of the strip has meaning. A wide ribbon can make a punch look like a blade, while a thin accent can support direction without implying extra reach. The visual should not extend the perceived damaging region beyond the approved move. Use the contact moment and target silhouette as witnesses, not only the attacker's attractive pose.

## Sampling error follows curvature as well as speed

A long straight movement can tolerate relatively sparse path samples without changing its shape much. A tight curve needs more directional information. This geometric observation does not imply that the author can force the native Trail to sample at arbitrary subframe positions. First test the native behavior with actual animation and update cadence. If it fails the required silhouette, choose an explicitly authored alternative rather than fictional control over internal sampling.

For a custom beam-chain alternative, define a maximum segment length and a maximum change in direction between adjacent samples, with a bounded work budget. Those are proposed criteria, not universal thresholds. Sample a known path consistently and avoid creating unlimited subdivisions during a sudden lag spike. A budget overflow should select a deliberate simplification, such as shorter residue or fewer decorative layers, rather than freezing the entire scene.

Do not “fix” a sharp corner by automatically smoothing every path. The corner may represent an intentional anime action accent. Decide whether the reference calls for a continuous arc, a snapped direction change, or two separate strokes. A physically smooth curve can weaken a deliberately sharp pose transition. The effect should reinforce the animation's chosen rhythm rather than impose an unrelated smoothing filter.

## Twist control and discontinuities

Review the cross-section orientation separately from the path center. A strip can have a smooth centerline but still flip because the edge frame changes discontinuously. Use the stable-frame principles from curved projectile work when authoring a custom path, while keeping the ribbon's intended relation to the weapon or limb. If the strip should show the plane of a blade, blindly facing it to the camera may erase that meaning.

At a teleport, respawn, or pooled reuse, break history before repositioning. At a deliberate return stroke, decide whether the old strip should remain, fade, or be replaced by a new accent. If both strokes overlap, inspect their combined opacity and apparent reach. Reusing the same carrier without a phase boundary can create a diagonal connection that was never part of the attack.

Color and width animation should be reviewed across old segments as well as new ones. A change intended for the next stroke can unexpectedly restyle retained history, depending on the carrier's semantics. Keep separate instances when independent stroke identity is important. This is an authoring choice to validate, not an instruction to multiply instances without a budget.

## Diagnostic fixture

Prepare a broad arc, a tight arc, a figure-eight, a sharp two-stroke cut, a pause, and a discontinuous relocation. Show the cross-section edges, center path, and contact witness in separate diagnostic colors. Review from front and side because a strip that looks continuous from one view may be folded from another. Use the same source animation when comparing native Trail and custom beam-chain candidates.

Capture ordinary playback and slowed review. Slowed playback reveals individual defects, while ordinary speed determines whether the effect communicates the intended action. Neither view replaces the other. Count any missing or misleading contact cues separately from small aesthetic imperfections. Do not claim a low-frame-rate editor preview is equivalent to a measured device test.

## Claude prompt

Propose a non-mesh ribbon for a rigid R6 attack without altering approved locomotion. Specify attachment edge meaning, intended stroke plane, width purpose, native Trail limitations, and a separately labeled custom alternative if necessary. Provide curvature and twist tests, a history-break policy, and a reduced version preserving contact timing. Reject invented subframe Trail APIs, uncontrolled subdivision, camera-facing repairs that erase blade direction, and any cosmetic change that implies added stun, knockdown, or control denial outside the G-only design.

## Related work

- [Camera orbit exposes billboard assumptions](01%20Camera%20orbit%20exposes%20billboard%20assumptions.md)
- [Rotating supports require release-frame decisions](04%20Rotating%20supports%20require%20release-frame%20decisions.md)
- [Curved projectiles need a stable visual frame](08%20Curved%20projectiles%20need%20a%20stable%20visual%20frame.md)
- [Trail lifecycle foundation](../../Non-mesh%20Production/Engine%20and%20Lifecycle/03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md)
- [Blade speed recipe](../../Non-mesh%20Production/Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
