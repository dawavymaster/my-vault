---
title: Weather layers that respect the arena
tags: [research, vfx, non-mesh, weather, environment, production-recipe]
date: 2026-10-16
status: researched-production-proposal
implementation: false
evidence: primary-source-text-reviewed
---

# Weather layers that respect the arena

## Weather has several scales of responsibility

Environmental effects can establish scale, climate and movement without competing with every attack. The original proposal here is a layered rain, snow or wind study around an isolated arena fixture, with a separate local ability accent for a released hero such as Thor, Zeus or Poseidon. Storm remains useful future-character research and should not be described as part of the public sixty. No map lighting, weather system, live roster or gameplay is changed by this document.

Ben Platnick's written Team Fortress 2 effect overview describes researching winter effects, designing a magical snowstorm with large softly falling flakes, and targeting an appealing result without demanding performance. It identifies multiple color variants and a particle-system hierarchy demonstration. This is the creator's account of their design goal, not a measured Roblox budget or proof that large flakes suit combat. Only the page text was reviewed here; the linked breakdown video was not watched. [Creator winter-effects overview](https://s3pirion.artstation.com/projects/ZGzJZ8).

Roblox documents Atmosphere as a Lighting object whose density, haze, color and related controls shape environmental visibility. Workspace.GlobalWind affects terrain grass, dynamic clouds and particles; ParticleEmitter.WindAffectsDrag requires positive Drag. These are separate mechanisms, not a single rain simulation. A local attack should not casually rewrite global environmental state. [Atmosphere guide](https://create.roblox.com/docs/environment/atmosphere), [Workspace API source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Workspace.yaml), [ParticleEmitter API source](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/ParticleEmitter.yaml).

## Original three-scale layer plan

| Layer and job | Carrier and coordinate space | Orientation | Phase and failure |
|---|---|---|---|
| Distant mood | Existing environmental system, inspected before any authorized change | Overall scene context | Long-lived; no map-wide darkness to rescue weak attack art |
| Mid-distance precipitation | Bounded world-space birth regions near relevant visible space | Downward or wind-biased paths with declared parameters | Ambient sustain; abrupt region relocation can reveal a moving box |
| Near-camera detail | Very sparse particles with conservative projected size | Compare velocity and camera-relative choices | Ambient accents; large flakes must not obscure the reticle or face |
| Surface contacts | Sparse bursts at confirmed exposed supports | Surface-normal orientation and material-specific texture | Contact only; indoor splashes and roof leaks are failures |
| Local ability gust | Separate caster or target region with its own envelope | Deliberate local direction independent of global policy | Anticipation and release; must not change the whole map's wind |
| Recovery transition | Bounded fade of local event layers | Retains prior spaces until particles expire | Return to ambient baseline; do not erase unrelated weather |

The visible local prototype contains no imported custom mesh. Native particles, beams and original flat artwork provide rain streaks, sparse flakes, dust or gust accents. Transparent supports are implementation scaffolding, not visible clouds. This is not fluid simulation, precipitation collision simulation or genuinely volumetric fog. Atmosphere belongs to a separate environmental decision and is not required to prove the local non-mesh technique.

## Build exposure into the design

Before placing emitters, classify the fixture into exposed outdoor space, roofed space, transition edges and decorative distant views. Rain passing through a roof is a spatial integration defect, not something to hide with darkness. A future implementation may use verified region data, representative visibility probes or prepared exposure volumes. The specific method must fit current map architecture and be tested; this research does not prescribe thousands of per-particle collision queries.

Use a small set of known contact surfaces for the first test. Surface splashes can be sampled at those supports independently of the airborne particles. That is an appearance approximation and should be labeled as such. The splash count need not equal the visible streak count. What matters is that splash placement supports the scene and does not contradict roofs, moving platforms, stairs or dry interior floors. Do not alter collision or gameplay geometry to make the weather easier to place.

If precipitation regions follow the camera, distinguish the moving birth region from already emitted world-space particles. A region that jumps while carrying its live particles can make the whole weather field slide sideways. A region that leaves a dense trail behind the camera can reveal its history when the player turns. The proposed test moves, stops, reverses and rotates the camera while comparing camera-centered and world-anchored region strategies. Choose from observed continuity and cost, not a blanket rule that either strategy is always better.

## Coordinate wind without sharing ownership accidentally

Specify the intended ambient direction first, then define how each layer responds. Rain may have strong downward motion with a lateral component, while dust near the ground drifts more slowly and snow has broader variation. Copying one velocity vector into all three makes them behave like the same material with different textures. Make every departure from the baseline intentional and document the resulting visible shape.

A local Thor or Zeus event can briefly organize nearby motes toward its release direction without changing Workspace.GlobalWind. Author local particle acceleration or controlled carrier motion as a separate proposal, then verify the chosen native behavior. GlobalWind is appropriate only when the actual environment system owns that change. If a cinematic temporarily changes a shared property, it needs coordinated restoration that respects newer owners; a naive save-and-restore can overwrite another event. No such integration was implemented here.

Do not turn every gust into a circular shockwave. Long directional strips, staggered drifting particles and a limited surface response can communicate air movement more specifically. A complete ring may fit a major release, but repeated ambient rings compete with attack telegraphs. Match environmental shape frequency to its role: background motion should usually be less abrupt and less contrasty than the foreground action, while still remaining observable in a controlled comparison.

## AI authoring and testing artifacts

Ask AI for an exposure map, layer ownership table, material-specific motion envelopes and a camera test route. The exposure map may be a proposed diagram until current geometry is inspected. Require the author to mark unknown roof coverage rather than fill it with imaginary certainty. The ownership table should identify which system can stop births, clear live particles and restore any shared settings. A weather preset should not contain hidden calls that modify unrelated Lighting or locomotion.

Original textures should include a narrow rain streak, a few distinct snow shapes and a soft dust breakup family, each with intentional transparent padding. Review them at the displayed pixel size. A detailed snowflake can become a white disc when tiny; a thin rain texture can disappear against a pale sky. AI should produce variants and a comparison sheet, not simply enlarge the texture file until it consumes more storage. Texture authorship, reference study and production permission remain separate records.

Run a fixed camera route through exterior, roof edge, interior and open arena. Record weather-only, combat-only and combined passes. The combined pass is essential: two acceptable effects can overlap into an unreadable screen. Test the brightest attack against the most contrasty precipitation, and inspect the opponent at normal combat distance. Weather should not obscure hit confirmation, threat direction or recovery timing. Keep the approved UI and map presentation intact while evaluating the effect.

## Reduced tier and Claude prompt

Lower ambient density and omit the nearest large particles before removing useful distant movement cues. Reduce secondary surface splashes while preserving the distinction between covered and exposed space. For a local ability event, keep its source, release direction and end-state transition; the background weather can be reduced further during heavy overlap only through an explicit authorized policy. Do not claim automatic performance adaptation exists until it has been implemented and measured.

“Inspect the current arena and matching weather references before implementation. Build a separate non-mesh environmental fixture with exposure boundaries, world-space residue and a local ability gust. Return layer ownership, material-specific movement, texture provenance and camera route. Demonstrate roof transitions, reverse camera motion, interrupted local events and overlapping combat effects. Reject rain indoors, camera-dragged weather, unexplained global changes, hidden opponents and residue that survives its owner. Preserve current lighting, Theme089/Inked Steel, locomotion and G-only control denial. Report actual device evidence separately from the proposed design.”

## Related

- [Thor](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Thor.md) — released storm-energy identity.
- [Poseidon](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Poseidon.md) — released water and sky context.
- [Lightning recipe](../../Design%20Recipes/04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md) — local energy response without global weather ownership.
- [Particle carrier contract](../../Engine%20and%20Lifecycle/01%20Specify%20particle%20birth%20and%20carrier%20motion%20separately.md) — moving birth regions and detached particles.
- [Performance and quality tiers](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) — concurrent weather and combat measurements.
- [Particle-shape visual study](../../Visual%20Studies/05%20Particle%20shape%20tests%20as%20controlled%20comparisons.md) — controlled density experiments.
- [Water and frost](01%20Water%20momentum%20and%20frost%20deposition.md) — precipitation contact and deposition differences.
- [Poison and smoke grammar](04%20Poison%20acid%20and%20smoke%20with%20different%20visual%20grammar.md) — ambient haze must not impersonate active hazards.
