---
title: "Prove spatial claims with adversarial review views"
date: 2026-10-17
tags: [vfx, non-mesh, quality, evidence, research]
status: researched-proposal
implementation: false
---

# Prove spatial claims with adversarial review views

## The capability claim should be smaller than the evidence

The official [Beam API](https://raw.githubusercontent.com/Roblox/creator-docs/main/content/en-us/reference/engine/classes/Beam.yaml) calls a beam a two-dimensional projection in three-dimensional space and describes FaceCamera. That provides a useful vocabulary: a world-space effect can still use flat rendered carriers. The [sun-shaft creator breakdown](https://devforum.roblox.com/t/open-source-persistent-3d-sun-shafts-volumetric-light-system/4906553) likewise distinguishes its mesh approximation from physically correct participating media. Appearance, carrier construction, and physical simulation are separate claims.

This final note proposes an adversarial visual acceptance procedure for Claude. It does not report a completed prototype, native performance test, or full video review. The goal is to make the assistant seek the view most likely to disprove its own claim before declaring the effect ready. A polished hero frame should be part of the evidence, but it should not be the only evidence.

## Write a claim ledger before reviewing

For each important sentence in the effect brief, write the evidence needed to support it. “The aura reads as surrounding the fighter” requires more than a front image; it needs side and rear relationships. “The shield has refraction” requires actual background displacement through a supported implementation, not merely a wavy texture. “The dust follows the floor” needs a sloped and stepped surface test. “The beam is optimized” needs a defined workload and measurements.

Use narrower language when evidence is narrower. A design may create a refraction-like shimmer, imply a spherical field, or approximate a thick cloud. Those can be successful artistic results. They become misleading only when the assistant turns the illusion into an unsupported engine claim. The owner asked for strong non-mesh work, not for an inaccurate vocabulary that makes future implementation harder.

Keep source inspection claims in the same ledger. A downloaded video is not watched evidence. A sampled frame supports the shapes visible at that time. An editor screenshot showing a Beam can establish that one selected carrier, but not certify that every visible component is non-mesh. A creator's breakdown supplies implementation testimony within its stated scope; it does not prove the local reproduction matches.

## Choose views that expose the representation

For a broad sprite, review edge angles and a close pass. For a beam, review end-on and crossing angles. For a trail, review a tight turn and a discontinuity. For layered fog, move into the interior. For surface accents, use steps, edges, and moving supports. These views should be selected because of the carrier's likely weaknesses, not because they are cinematic.

Change the background deliberately. A white wall can expose weak additive contrast. A dark wall can expose an overly opaque smoke edge. A striped wall can reveal whether a claimed distortion actually changes the background or only overlays it. A moving opponent can reveal whether visual density obscures the animation's support and contact. The test should preserve current gameplay camera behavior in its ordinary-view portion.

Separate artistic exaggeration from factual error. A brief oversized impact star may be an intentional punctuation device. A persistent ring that implies a larger damaging region is a gameplay readability issue. The reviewer should state which category applies and why. Do not reject every stylized shape for lacking physical realism; SMASH Universe needs readable stylization, not a simulation certificate.

## Compare removal tests before adding detail

Hide one layer at a time and ask what information disappears. If removing the largest glow improves direction and contact, it may be overdominant. If removing a small source marker makes the whole effect ambiguous, that marker deserves protection in reduced tiers. If two layers communicate the same thing at the same moment, one may be redundant unless their combined shape has a deliberate purpose.

Next compare timing changes without altering art. Shift a contact accent within the isolated test to discover how sensitive the perceived hit is to its onset. This is a diagnostic exercise, not permission to change the approved gameplay window. The final effect must align with the actual authoritative event and approved animation. A beautiful flash arriving after the reaction can make the move feel disconnected even if every individual asset is excellent.

Only after those tests should Claude add microdetail. Extra sparks, wisps, and texture noise can improve richness when the structure already works. They cannot substitute for a clear center of action, stable spatial meaning, or correct phase. Record the reason for each added layer so later optimization can remove the least important contribution intelligently.

## Grade with evidence categories

Use separate grades for spatial readability, temporal coordination, background robustness, opponent visibility, lifecycle behavior, and measured cost. Do not average a severe contact failure away with a high texture-quality score. Mark a category untested when evidence is absent. A score should reference the exact capture or event log that supports it and list the repair needed for a failure.

An independent critique prompt can ask for the strongest counterexample to the author's conclusion. The critic should identify one concrete view, one phase, and one layer most likely to fail. The author then reproduces that case in the isolated fixture. This process is more useful than asking an agent to praise the effect's AAA quality or to guarantee perfection. The review must retain uncertainty until the missing test is performed.

## Claude acceptance prompt

Read the relevant vault notes and inspect the selected source material before constructing the effect. Create a claim ledger separating documented capability, creator testimony, direct visual observation, and proposed design. Produce adversarial views matched to the chosen carriers, removal comparisons, and lifecycle tests. Preserve approved locomotion, Theme089/Inked Steel, and the G-only stun/knockdown/control-denial constraint. Do not modify the live game during research. Reject unsupported refraction, volumetric, deterministic, or performance claims. Report the strongest remaining defect and the exact evidence needed to resolve it. “Ready” is permitted only for the tested scope, never as a substitute for the missing evidence.

## Related work

- [Camera orbit exposes billboard assumptions](01%20Camera%20orbit%20exposes%20billboard%20assumptions.md)
- [Transparency stacks need background and overlap trials](06%20Transparency%20stacks%20need%20background%20and%20overlap%20trials.md)
- [AI authoring needs editable semantics and versioned adapters](10%20AI%20authoring%20needs%20editable%20semantics%20and%20versioned%20adapters.md)
- [Failure-driven authoring protocol](../../Non-mesh%20Production/Expansion%2002/Prompts/Claude%20non-mesh%20failure-driven%20authoring%20protocol.md)
- [Accessible impact evidence](../../Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/07%20Design%20accessible%20impact%20and%20record%20quality%20evidence.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
