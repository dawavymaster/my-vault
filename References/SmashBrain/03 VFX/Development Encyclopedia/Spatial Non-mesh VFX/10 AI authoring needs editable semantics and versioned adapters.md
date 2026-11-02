---
title: "AI authoring needs editable semantics and versioned adapters"
date: 2026-10-17
tags: [vfx, ai-authoring, vfxforge, editable, research]
status: researched-proposal
implementation: false
---

# AI authoring needs editable semantics and versioned adapters

## Creator claims are not installed capabilities

The [VFX Forge creator topic](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553) advertises native carriers, curves, and a runtime module. In its later [serialization discussion](https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553?page=2), the creator describes a binary curve format. The [ARC creator update](https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133/8) advertises Forge conversion into editable tracks and Moon Animator synchronization. These are versioned creator claims. This research neither installed ARC nor verified conversion, synchronization, licensing, or the user's installed Forge version.

The original authoring contract below exists so Claude can produce a change that an artist can understand, revise, and reject. A giant generated script that happens to emit particles is a poor handoff if its timing, coordinate spaces, and texture assumptions are hidden. Editable data should preserve intent across authoring and runtime tools without pretending that every tool shares the same schema.

## Use a human-readable effect description

An effect record should contain its visual purpose, gameplay information it must preserve, reference receipts, semantic phases, and a list of named layers. Each layer needs a carrier, coordinate owner, orientation policy, source art reference, timing envelope, randomness policy, and cleanup responsibility. Separate application data from native property names. For example, “contact emphasis” is a semantic role; it is not a Roblox property.

Curves should expose units and domains. A width envelope over normalized attack time differs from a per-particle size sequence over individual lifetime. A texture-flow speed differs from projectile travel speed. Claude must state which domain a curve uses before translating it. Otherwise a seemingly minor retiming can change the shape or duration of residue in ways the artist did not request.

Use stable layer identifiers. Human-readable names may change, but an identifier allows a patch to target the intended layer without matching vague substrings. Keep the authored order and dependency relationships explicit. A contact burst depending on a validated hit witness is different from an independent decorative loop; the graph should not erase that distinction when exporting.

## Patch intent, then translate through an adapter

A useful AI revision asks for a bounded change: widen the contact emphasis while preserving its onset, shorten the residual haze, or move a ring's protected cavity away from the face. The assistant should produce a semantic diff describing affected layers and invariants. It should not regenerate unrelated lighting, camera behavior, or movement code merely because those systems appear in the same scene.

The adapter maps the semantic record into a verified target environment. A native Roblox adapter may create emitters, attachments, beams, trails, and sequences. A Forge adapter may require particular attributes and encoded curves. An ARC adapter would need its actual documented and observed import/export contract. If the adapter cannot express a requested feature, it must report unsupported behavior rather than silently approximate it with a different carrier.

Round-trip editing is a separate test. Export an intentionally simple witness effect, reopen it in the intended editor, change one curve, export again, and compare the semantic meaning. Check timing domain, units, coordinate owner, texture identity, and event cleanup. A successful import dialog is not evidence that all those meanings survived. Binary data should remain opaque unless a verified format and authorized conversion path exist; do not invent a decoder from a forum remark.

## AI-generated art is an input, not an approval

For a proposed atlas, specify frame count, cell layout, alpha behavior, pivot, motion direction, and expected use at gameplay scale. Require a frame-order preview and an alpha inspection before import. A generated image with beautiful internal detail can still have unstable silhouette, inconsistent pivot, or a painted background. Those defects belong in the art receipt rather than being hidden by emitter randomness.

Keep source provenance and production rights separate from visual suitability. Finding a texture in a tutorial or an example project does not establish permission to ship it. This research creates no texture-rights conclusion. An implementation should use owned or appropriately licensed source art and retain its provenance. Do not scrape a creator's preview into a production atlas while labeling it original AI work.

## Verification receipts should travel with the effect

The effect package should say which references were inspected, which native properties were validated, which authoring features were only documented, and which runtime cases were actually tested. Include failed cases. If cancellation leaves a trail behind, recording that is more useful than changing a status field to “perfect.” The package should remain editable even when a feature is unsupported, so the artist can choose a simpler representation.

An AI critic should compare the declared intent with actual captures. It should locate a defect in a specific layer and phase: the release ring hides the hand, the contact flash arrives after the target reaction, or the residual texture rotates against the intended flow. Generic requests for more polish do not give the author a repairable constraint. The critic must not infer hidden engine classes from appearance alone.

## Claude authoring and reviewer prompt

Read the relevant vault workflow, current owner preferences, and selected reference receipts first. Produce an editable semantic effect record and a bounded revision plan. Distinguish source facts, creator tool claims, adapter assumptions, and original proposals. State unsupported features. Preserve approved locomotion, Theme089/Inked Steel, the current roster, and G-only control denial. After authorized isolated implementation, compare editor preview with runtime and retain a round-trip witness. Reject a result that buries every decision in generated code, silently changes timing domains, claims a plugin conversion was tested without evidence, or substitutes a textual quality claim for inspected appearance.

## Related work

- [Late arrival reconstructs meaning before particles](05%20Late%20arrival%20reconstructs%20meaning%20before%20particles.md)
- [Curved ribbons expose sampling and twist errors](11%20Curved%20ribbons%20expose%20sampling%20and%20twist%20errors.md)
- [Prove spatial claims with adversarial review views](12%20Prove%20spatial%20claims%20with%20adversarial%20review%20views.md)
- [Forge contract foundation](../../Non-mesh%20Production/Engine%20and%20Lifecycle/07%20Verify%20Forge%20editor%20runtime%20and%20export%20as%20separate%20contracts.md)
- [Atlas integrity lab](../../Non-mesh%20Production/Expansion%2002/Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Spatial VFX section index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../02%20R6%20Animation/Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
