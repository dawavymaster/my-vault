---
title: "EP44 Swept contacts and the initial overlap blind spot"
date: 2026-10-25
tags: [smashbrain, engineering, performance, session006]
review_state: primary-source-synthesis-with-bounded-offline-models
---

# EP44 Swept contacts and the initial overlap blind spot

## Primary API boundary

WorldRoot.Spherecast returns a first collision along a spherical sweep. Its description explicitly excludes parts that initially intersect the shape. Direction magnitude is the travel distance, and invalid radius or direction inputs can raise errors. A missing result therefore does not mean the starting volume was empty. [Spherecast reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#Spherecast).

## Original SMASH failure case

A fast punch proxy begins near an opponent's torso. The visual arm then moves through the body between two sampled poses. Checking only the end pose can miss the contact entirely. Replacing that check with one sweep improves a particular blind spot, but it introduces a false assumption if the fist already intersects at the beginning: the sweep method's documented initial-overlap exclusion remains.

Treat start occupancy and travel contact as separate questions. At the authoritative attack phase, establish the permitted target set and determine whether the starting proxy is already overlapping an eligible target. Then evaluate travel under the chosen approximation. Merge the evidence using the ability's existing hit identity so the same target is not damaged twice merely because both queries found it. A start overlap may be legal contact, an invalid spawn configuration, or an ignored self-intersection; that decision belongs in the ability contract.

The physical R6 arm remains a rigid block. A collision proxy is an explicit gameplay approximation, not a new elbow or invisible animation correction. If the animation looks wrong, do not enlarge the proxy until the outcome happens to match. Keep the authored shoulder arc, root motion and approved timings available in the capture, and explain how the proxy follows them.

## Executed ideal-geometry witness

The new Python artifact models two spheres translating linearly during one normalized interval. It solves their relative-motion contact and separately classifies initial overlap or touch. A sphere moving from minus five to plus five past a stationary sphere has first contact at normalized time 0.4 when the combined radius is one. Both endpoint-only checks miss. When the target moves from plus five to minus five, relative motion changes first contact to 0.45. These are actual executed model results, not Roblox solver results.

Other tests cover tangent contact, a nearby miss, equal velocities with constant separation, common-coordinate translation and invalid radius input. The translation check prevents accidental dependence on the world origin. The equal-velocity case prevents a false sweep from one body's motion alone. A further test evaluates 500 fixed-seed cases against an independent closest-approach distance oracle and checks the returned surface contact. This is one test method, not 500 separately counted tests; it does not cover every numerical extreme. These are useful counterexamples because an endpoint-only or stationary-target shortcut would pass many ordinary clips while failing them.

## Where the model stops

One engine query observes a world state; this study does not claim it reconstructs every other object's movement throughout the interval. The mathematical witness knows both bodies' start and end positions. Obtaining trustworthy historical positions, deciding latency tolerance and handling discontinuous teleports are separate production problems. Never treat a client-reported endpoint as authoritative history merely because it fits the equation.

A rotating arm does not trace a straight line between all its surface points. A sphere following the hand can approximate a bounded arc, but a very large interval can cut across space the authored strike never occupied. Subdivision may improve the approximation while increasing queries. Choose an error tolerance related to proxy radius and curvature, then verify the intended contact opportunity. Do not assume a universal number of subdivisions makes every move correct.

## Optimization experiment

Capture sample interval, start overlap outcome, sweep result, candidate identity, deduplication decision and target state. Compare a baseline with a bounded adaptive subdivision policy on the same synthetic or recorded motion. Report query counts as counts, not milliseconds. Later, a Studio profiler can establish cost on the actual scene. The offline witness neither calls WorldRoot nor measures broad-phase complexity.

Acceptance requires no missed declared crossing in the fixture set, no duplicate damage, no self-hit from an omitted filter, and no hit attributed to an expired activation. Include high speed, a target crossing the path, a starting intersection, a teleport, a wall and a stationary hold. Keep the current approved hit and control rules unchanged; this is a detector investigation rather than a balance change.

## Claude task prompt

For one existing contact move, show the actual proxy, authoritative sampling interval and target history available. Separate initial occupancy from travel. Reproduce the endpoint-only miss before proposing a sweep. Bound approximation error for curved motion and list unsupported cases. Preserve the rigid R6 performance and intended hit window. Report the exact engine tests still required instead of claiming that the algebra proves production hit detection.

Related: [EP45 Spatial candidate limits without invisible missed targets](EP45%20Spatial%20candidate%20limits%20without%20invisible%20missed%20targets.md), [EP05 Directed jump arcs without global gravity changes](EP05%20Directed%20jump%20arcs%20without%20global%20gravity%20changes.md), [EP26 R6 support contact in the moving surface frame](EP26%20R6%20support%20contact%20in%20the%20moving%20surface%20frame.md), [Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md), [INDEX](INDEX.md)
