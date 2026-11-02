---
title: "Evaluate arena routes as opportunities with costs"
date: 2026-10-25
tags: [studio-mastery, player-experience, production-study]
evidence: primary-text-and-one-diagram-study-and-original-proposed-experiment
implementation_tested: false
---
# Evaluate arena routes as opportunities with costs

## Evidence boundary

Bungie's May 2024 map introduction explains its arenas through spawn positions, contested resources, longer and shorter sightlines, elevation and exposed approaches. That is a useful primary example of discussing a map through playable relationships. The map-pack section was read and one Eventide Labs callout diagram was viewed. The linked walkthrough was not watched and the arenas were not played. [Primary map introduction](https://www.bungie.net/7/en/News/article/twid-05-02-2024).

## One diagram actually inspected

The [official callout diagram](Records/References/Bungie-Eventide-Labs-callout-map.jpg) places Warehouse and A at the lower left, Ice Caves and C on the right, and Servitor and B toward the upper left. Dark obstacles break up a pale floor shape; the orange circular Generator is a conspicuous upper-right landmark. Pink initial-spawn symbols distinguish the Warehouse and Ice Caves sides, while purple and green diamonds distinguish ammo categories. These are observations of one resized still, not measured traversal or sightline results. The diagram alone cannot establish player-eye visibility or camera clearance.

## Original arena experiment

A map is not fair merely because both sides have the same number of doors. A route offers an opportunity and imposes costs: travel time, visibility, commitment, exposure, uncertainty or loss of another position. Before adding visual detail, describe those relationships for a hypothetical three-route arena. The purpose of this exercise is to test a design, not to prescribe three lanes for every genre.

Give the center route a direct approach, one side route a protected but longer approach, and the other a raised position with a constrained exit. These are proposed test fixtures, not changes to an existing map. Write down what makes each route worth choosing and what prevents it from dominating. If the elevated route is safer, faster, better for every character and easy to leave, its tradeoff exists only in the designer's description.

Evaluate the routes using several movement and attack profiles. A ground-based close-range fighter, a ranged character and an approved flying character can experience the same geometry differently. Preserve BZ1 locomotion and the existing flying exception during any eventual tests; changing movement to rescue a map would confound the comparison. Record which profile was used rather than averaging all traversal into one number.

## Controlled route review

First walk the route without combat and note what can be seen before committing. Identify the first decision point and the last safe opportunity to change direction. Then repeat with an opponent occupying each important position. The relevant question is not simply whether the route reaches the objective, but whether the player has a perceivable option when the route is contested.

Use a small scenario matrix: fresh spawn, returning after defeat, approaching while already under pressure, leaving after a successful exchange, and moving with a teammate. These scenarios reveal different problems. A route that works for an undisturbed approach can become a trap when returning players repeatedly enter an established opponent's sightline. A generous escape path can also become a risk-free harassment loop. Neither behavior is automatically wrong; it must match the intended match experience.

Inspect camera clearance and effect visibility along the same route. A third-person fighter needs enough visibility to read body poses and incoming actions. Decorative objects can obscure contact or hide the beginning of a jump. Conversely, stripping all structure can remove useful occlusion and spatial identity. Log the specific obstruction, view and action rather than making a global demand for either more detail or less detail.

For an FPS adaptation, record how long the player is exposed before reaching cover and what information is available before peeking. For a horror adaptation, separate a deliberately uncertain destination from an accidentally unreadable exit. For a social trend game, test whether new arrivals can find the active gathering point without following a veteran. These are distinct questions, not one universal map-quality score.

## Failure signatures and acceptance

- **Paper symmetry:** the plan looks balanced but one side sees an approach earlier. Compare actual player viewpoints.
- **Dominant route:** one path wins on every relevant cost. Identify the missing tradeoff before adding more paths.
- **Return trap:** defeated players repeatedly re-enter danger without useful information or alternatives. Inspect spawn-to-choice flow.
- **Camera tax:** a route's difficulty comes from clipping or occlusion rather than the intended tactical risk. Separate camera defects from deliberate cover.
- **Art camouflage:** attractive landmarks conceal missing route purpose. Require a one-sentence gameplay reason for each major space.

Pass an initial layout review when route choices have explainable costs, multiple supported profiles retain meaningful decisions, and bad states are recorded for subsequent playtests. Do not declare a map balanced from traversal alone. Match outcomes, repeated encounters and player interpretation remain untested. A professional report retains those gaps rather than treating an elegant plan as shipped evidence.

## Compact Claude review prompt

“Inspect this arena using current movement rules. For each route, identify opportunity, exposure, commitment and exit cost. Review spawn, return, pressure and retreat scenarios for ground, ranged and supported flying profiles. Capture actual viewpoints before claiming sightline or camera results. Propose the smallest geometry change that addresses one observed failure and preserves accepted landmarks.”

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Separate a correct hit from an understandable hit](01%20Separate%20a%20correct%20hit%20from%20an%20understandable%20hit.md), [Make counterplay visible at the moment it matters](02%20Make%20counterplay%20visible%20at%20the%20moment%20it%20matters.md), [Protect character identity with a small set of playable promises](03%20Protect%20character%20identity%20with%20a%20small%20set%20of%20playable%20promises.md), [Realism as a consistent promise rather than a texture count](05%20Realism%20as%20a%20consistent%20promise%20rather%20than%20a%20texture%20count.md), [Test onboarding through unassisted transfer](07%20Test%20onboarding%20through%20unassisted%20transfer.md), [Test replay variation without confusing it with fairness or fun](14%20Test%20replay%20variation%20without%20confusing%20it%20with%20fairness%20or%20fun.md)
