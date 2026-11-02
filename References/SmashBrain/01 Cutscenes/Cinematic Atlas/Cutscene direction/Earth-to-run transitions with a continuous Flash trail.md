---
title: "Earth-to-run transitions with a continuous Flash trail"
tags: [research, cutscenes, cinematic-direction]
date: 2026-10-16
status: researched-design-proposal
implementation: false
---

# Earth-to-run transitions with a continuous Flash trail

Related: [Cutscene direction index](INDEX.md)

## Original SMASH production proposal

The latest Flash direction requires the Earth view of the trail to transition convincingly into the existing in-game sprint through continents. Preserve that running technique as the endpoint. The design problem is connecting two representations of scale while keeping the viewer's attention on one continuing movement. A bright flash between unrelated shots may hide the cut, but it does not establish that the global route and local runner belong to the same action.

Select a recognizable segment of the planetary trail and define the local tangent, curvature and travel direction at the transition. In the closer view, the runner should continue along a compatible screen direction and apparent path. Keep a stable focal point as the camera approaches. The world can change representation, but the hero's motion should not suddenly reverse, pause or restart in a different pose merely because the scene switches assets.

Separate the visual bridge from runtime relocation. A globe-scale graphic and a continent-running stage may have different coordinate systems. Record the mapping between their selected transition points, including orientation and the current gait phase. This is an export and integration contract to inspect later, not permission to replace the approved sprint with a new generic speed animation. Trail history also needs an intentional reset or continuation policy at any actual discontinuity.

A failure appears as an Earth zoom that lands on a stationary hero who then begins running. Another appears when the trail points left while the incoming runner travels right. Test the boundary using a loop of the final global frames and first local frames, then review it inside the whole sequence. Track the focal point and direction without bloom so mismatches remain visible. Deliver the two scale-space diagrams, chosen transition interval and a clear fallback cut if assets are not ready. Do not call it perfect or seamless from matching stills; normal-speed playback and viewport checks must establish that result.

## Production evidence and limits

Imageworks describes coordinating stepped poses, stylized movement marks and camera work for clear graphic action. [Spider-Man Into the Spider-Verse — Sony Pictures Imageworks](https://dev.imageworks.com/our-craft/feature-animation/movies/spider-man-spider-verse)

Retrieval scope: Primary production article text read through animation, rendering and FX sections. Trailers and breakdowns not played; gallery not visually inspected. The SMASH procedure above is original design synthesis and an unexecuted experiment, not a claim that the source implements or endorses it.

## Connected production decisions

- [Match cuts that preserve motion instead of only shape](Match%20cuts%20that%20preserve%20motion%20instead%20of%20only%20shape.md) — provides the motion-match criteria.
- [A fast final punch that still reads as the culmination](A%20fast%20final%20punch%20that%20still%20reads%20as%20the%20culmination.md) — carries that speed into the final barrage and hit.
- [Sampling camera motion from time instead of frame count](../../Development%20Studies/Cinematography/Sampling%20camera%20motion%20from%20time%20instead%20of%20frame%20count.md) — keeps trail progress and zoom progression tied to elapsed scene time.
