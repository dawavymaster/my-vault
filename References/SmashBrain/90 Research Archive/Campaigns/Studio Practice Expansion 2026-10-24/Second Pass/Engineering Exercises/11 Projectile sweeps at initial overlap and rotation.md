---
title: "Projectile sweeps at initial overlap and rotation"
date: 2026-10-24
tags: ["smash", "engineering", "applied-study", "studio-practice", "projectiles"]
status: research-study
implementation_tested: false
---

# Projectile sweeps at initial overlap and rotation

## Production failure

A fast projectile sweeps from its previous position to its next position and usually collides correctly. When spawned partly inside a wall, it escapes through the wall. A spinning wide blade misses a target swept by its edge because the code tests only center translation with one fixed orientation. Both bugs can survive an ordinary straight-line test.

This exercise concerns the geometric assumptions behind a sweep. The objective is to define what volume the mechanic occupies over a step, how initial overlap is treated, and which approximation error is acceptable. It does not authorize adding new destructive abilities or changing the game's control rules.

## Source evidence

The [WorldRoot Blockcast documentation](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) states that the cast does not detect parts initially intersecting its shape. Its inputs describe a starting orientation and a direction, not a full changing-orientation path. The need for a separate rotation-aware coverage policy below is an engineering inference from that interface, not a claim that the engine implements it automatically.

## Original SMASH adaptation

Specify an initial-overlap policy before choosing code. A projectile may reject an invalid spawn, resolve immediately against an eligible overlapping blocker, or move to an explicitly validated muzzle position. It should not accidentally inherit a behavior from whichever query happens to return nothing. Exclude the owner's permitted geometry deliberately, with a bounded rule; excluding every character forever is not a collision fix.

For translation, sweep the accepted gameplay shape through the actual displacement. Keep displacement and velocity distinct: a velocity in studs per second is not the direction argument until multiplied by the appropriate elapsed step. Use the current engine method contract, including its invalid-input behavior, and reject non-finite or nonsensical dimensions before querying.

For significant rotation, choose an approximation with an explicit coverage bound. Options include multiple orientation samples, a conservative enclosing volume followed by a narrower test, or a simpler gameplay capsule whose silhouette is designed to fit the visual attack. A large cosmetic blade does not require its every triangle to be authoritative, but the visual and mechanical stories must remain intelligible.

## Concrete exercise

Prepare five isolated trajectories: a normal straight shot, a shot beginning inside a blocker, a near-tangent pass, a zero-displacement step, and a blade rotating ninety degrees while its center barely moves. Record the expected eligible targets for each using independently drawn geometry or an analytically simple fixture.

Test the initial-overlap query before the translation sweep and apply the declared policy. Then verify that a valid clear spawn still launches. A common overcorrection rejects every projectile near its owner because the overlap filter was not aligned with the action's rules. Include a narrow doorway where the intended shape fits, so a massively inflated conservative volume cannot pass every safety check by refusing all shots.

For the rotating blade, subdivide based on motion error rather than a fixed claim that two samples are always enough. A point at radius r moves farther under the same angular change than a point near the center. Establish a maximum permitted uncovered distance relative to the smallest relevant target or obstacle, then choose and measure the approximation. Document where the chosen representation intentionally differs from art.

## Multiple contacts and ordering

Define what happens when a sweep crosses two eligible targets and a wall in the same step. Order results by the mechanic's contact policy, not dictionary iteration. For a piercing attack, each target may require a per-action hit record and a remaining penetration budget. For a single-hit projectile, stop at the accepted earliest blocker and terminate once.

Do not let a duplicated query callback generate two rewards or effects. Pair the geometric result with the action's admitted lifetime and terminal state. Geometry discovers candidates; ability policy decides which consequences are allowed. Keep this distinction visible in test names so a collision pass does not pretend to verify resource or damage correctness.

## Acceptance and Claude task prompt

A pass includes correct initial-overlap behavior, a documented rotation approximation, stable contact ordering, and preserved valid near-miss and doorway cases. Report the tested speed, angular change, geometry sizes, and step range. No finite fixture set proves arbitrary speeds or all possible meshes are safe.

“Inspect the actual projectile volume and motion integration. Demonstrate initial overlap, tangent contact, zero motion, large angular motion, and two targets before a wall. State the coverage error of your sweep approximation and keep damage authority separate from candidate discovery. Use a small isolated fixture and label all untested engine behavior.”

Related: [Spatial receipts](10%20Server%20and%20client%20spatial%20query%20disagreement.md) · [Support release](12%20Release%20from%20rotating%20supports%20and%20gravity.md) · [Index](INDEX.md).
