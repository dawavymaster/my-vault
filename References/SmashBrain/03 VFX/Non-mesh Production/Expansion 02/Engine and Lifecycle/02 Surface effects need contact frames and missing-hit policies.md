---
title: "Surface effects need contact frames and missing-hit policies"
date: 2026-10-16
tags: [vfx, non-mesh, raycasting, contact, moving-platforms, claude-guidance]
status: researched-production-guidance
implementation: false
---

# Surface effects need contact frames and missing-hit policies

## Evidence and scope

A dust kick, sliding spark, or wall impact needs an answer to three different questions: where did the contact happen, which way should the shape face, and what should it follow afterward? These questions remain necessary when the visible effect uses particles, beams, or flat textures. This is a proposed implementation contract informed by primary documentation. No collision query, moving-platform test, or effect placement was executed in Studio for this note.

Roblox raycasting takes an origin and a direction whose magnitude establishes the cast distance. A hit can identify a BasePart or Terrain, and provides contact information. Client raycasts can miss distant objects that have not streamed in; visual streaming imposters are not a substitute for queryable geometry. These are documented constraints in [Roblox raycasting](https://create.roblox.com/docs/workspace/raycasting). The [RaycastResult reference](https://create.roblox.com/docs/reference/engine/datatypes/RaycastResult) identifies Position, Normal, Material, and Instance. None of these results alone establishes that an attack is authorized to damage someone.

## Choose the witness from the action

Use an action-specific witness rather than casting downward from the character's root for every effect. Foot dust needs a witness near the part of the rigid R6 leg intended to touch the floor. A sword scrape needs a witness near the blade's approved contact region. A projectile impact needs the gameplay-approved impact position or a clearly cosmetic query consistent with it. A root-centered cast can find a floor while the foot is visibly hanging over a ledge, creating dust with no visible cause.

Define the cast envelope in the move specification. It should accommodate the authored witness path and expected contact tolerance without reaching through unrelated floors. The tolerance is a prototype parameter to establish through tests, not a universal number in studs. Filter the actor and owned cosmetic carriers where appropriate. Record whether water, decorative surfaces, and non-queryable geometry should be ignored. If the exact filter policy is unknown, mark it as an integration question rather than quietly selecting every object in Workspace.

The witness should be checked against motion intent. A landing puff requires an actual landing phase; proximity alone should not generate repeated puffs while standing. A sliding spark requires a supported scrape, not just any material under a hovering blade. A callback arriving after the move was canceled must not perform a fresh query and create a new contact effect. Resolve eligibility before querying, then verify ownership again before committing the result if the workflow yields between those steps.

## Build a stable local contact frame

The surface normal supplies only one axis. Choose a tangent that communicates the action, such as the movement direction projected onto the contact plane. When that projected vector is nearly zero, select a stable fallback derived from the previous valid tangent or a deliberately chosen reference axis. Detect degeneracy before normalization. Otherwise a vertical strike onto a flat floor can produce an arbitrary ninety-degree turn, or invalid numeric values, despite a perfectly valid hit.

Separate orientation stability from surface truth. Smoothing a normal across a sharp stair edge may rotate a mark away from both actual surfaces. For a short impact, committing to the first valid frame can be better than continuously recasting and wobbling between triangles. For a continuous scrape, update along the contact path with an explicitly chosen transition policy. Different visual layers may use different behavior: a surface streak follows contact, airborne dust detaches, and a brief spark burst inherits the chosen birth frame.

An untested mathematical sketch for a moving rigid BasePart is: capture a world contact frame, convert it through the support's inverse transform, then reconstruct it from the support's current transform while the mark remains attached. Preserve the local orientation as well as the local position. This is a design sketch, not ready Luau or a solution for deforming surfaces. Terrain contact can be treated as world-fixed under the relevant map assumptions; a moving model requires a specifically identified support part or anchor, not an arbitrary model center.

## Define what survives support loss

Support-relative effects require a policy for destruction, streaming loss, teleportation, and replacement. A ring attached to a platform should not silently jump to a new object with the same name. A pooled object from an old platform must not keep using that platform's callback. Retain identity and effect ownership, and decide whether support loss freezes the last harmless residual, fades it, or removes it immediately. There is no universally correct choice: a persistent warning marker needs stricter semantics than a dying dust puff.

Do not let visual attachment modify the support's physics. A cosmetic frame can track a platform without welding the player to it, anchoring the character, applying force, or taking over input. These would cross into gameplay, and the SMASH rule reserves stun, knockdown, and other control denial for the G ability. Even for G, the existing gameplay implementation is authoritative; this research does not authorize a new constraint or locomotion system.

When no valid hit exists, use a named fallback. Ground dust may be omitted. A projectile can keep a flight accent without inventing a wall contact. An authoritative hit event can retain its approved world position while a local-only surface-detail layer is suppressed. Avoid snapping to world zero, stretching a beam to an unrelated floor, or waiting indefinitely for geometry. A missing cosmetic query is an expected condition to handle, not permission to create an arbitrary impact.

## Material response and visual depth

Material classification should select a restrained response family rather than prescribe a physically exact simulation. A metallic scrape might emphasize short directional sparks; soft ground might emphasize detached low dust; a polished surface might favor a light contact accent. Validate the classification against the game's art direction and custom materials. An enum cannot reveal every visual property of the authored surface. Keep unknown material behavior deliberately neutral instead of creating a noisy catch-all explosion.

Avoid placing a flat surface effect exactly coplanar without testing depth behavior. A tiny separation may help one viewing angle and float conspicuously at another. Establish any offset using close, grazing, and elevated cameras, and measure it relative to the actual effect scale. For particles near walls, orbit the camera and inspect intersections; a billboard can cut through the wall despite an accurate center position. The answer may be shorter lifetime or a different layer arrangement rather than more surface queries.

## Claude acceptance packet

Require Claude to specify witness location, eligibility phase, query filter, maximum reach rationale, normal/tangent construction, follow mode, missing-hit outcome, and support-loss outcome. Ask for static floor, slope, ledge, moving platform, destroyed support, and streamed-out target cases. Each case should identify what is expected before execution; observed results belong in a separate column. Do not accept “raycast tested” without the scene, camera, event timing, and evidence.

The strongest review compares the actor and effect together. A mathematically fixed surface mark still fails if the R6 foot slides away from it while supposedly planted. A believable planted foot still fails if dust appears before the support transfer. Trace those failures back to the contact ledger and animation phase rather than adding more particles. The effect should reveal the action's contact logic, not conceal contradictions in it.

## Related

- [Contact planning for R6](../../../../02%20R6%20Animation/R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md) defines support intent before effects.
- [Blade contact and ground dust](../../Design%20Recipes/06%20Blade%20speed%20contact%20sparks%20and%20ground%20dust.md) supplies a concrete application.
- [Particle carrier contract](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) distinguishes attached marks from detached dust.
- [Streamed target readiness](04%20Prepare%20assets%20and%20streamed%20targets%20before%20the%20effect%20deadline.md) handles missing local geometry.
- [Approved effect intent](05%20Replicate%20approved%20effect%20intent%20without%20trusting%20cosmetic%20claims.md) separates cosmetic queries from hit authority.
- [Animation and attachment clocks](06%20Synchronize%20R6%20attachment%20effects%20across%20animation%20and%20preview%20clocks.md) aligns the witness with the move.
- [Texture alpha contract](01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) prevents correct contact from becoming an opaque sticker.
