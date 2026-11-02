---
title: Blade speed contact sparks and ground dust
date: 2026-10-16
tags: [vfx, non-mesh, trails, impact, dust, deathstroke, production-recipe]
status: original-prototype-specification
implementation: false
---

# Blade speed contact sparks and ground dust

## Source boundary and intended result

Atif's own explosion breakdown separates shockwave, smoke, flash, core, ring and sparks, emphasizing their relative timing. It also states that one ring used a shader rather than a flipbook. That is evidence for separating visual responsibilities, not permission to assume the same custom shader exists in Roblox. No embedded animation was viewed in this subtask. [Creator's breakdown](https://realtimevfx.com/t/stylized-frag-launcher-explosion-overwatch-inspiration-breakdown-posted/1894?page=2).

This original recipe is a compact Deathstroke sword sweep followed by either a contact accent or a clean miss, with a separate dust response when the choreography actually contacts the ground. It adds no visible imported effect mesh. The existing weapon remains a prop; trails, beams and particles supply the additional visual treatment. It does not change hit detection, damage, targeting, locomotion or the G-only control-denial rule.

## Layer plan

| Layer and job | Carrier and space | Orientation and phase |
| --- | --- | --- |
| Blade trace: explain the weapon path | Two attachments on the actual blade region | Trail follows the sweep only during the chosen active visual interval. |
| Leading glint: separate the front edge | Small attachment near the moving blade tip | Short directional particle or glow, subordinate to the weapon silhouette. |
| Contact spark fan: identify a real intersection | Contact carrier supplied by the approved presentation event | Directional burst away from the contact surface; absent on a miss. |
| Impact flash: mark the strongest beat | Compact contact-local emitter | Brief coherent shape; clears before the recovery needs to read. |
| Ground dust: show a step, skid or landing | Carrier at the declared ground contact | Low world-space puffs, directed by the actual travel or impact. |
| Residue: bridge impact to recovery | Sparse sparks/dust after birth | Decays independently; never an always-on aura around the blade. |

## Shape the sweep from the weapon motion

Place the trail attachments so their spacing describes the visible blade region, then inspect the resulting ribbon during the actual rigid-R6 arm motion. Roblox trails are generated between and behind a moving attachment pair. A trail reveals that movement; it cannot repair a bad arm path. [Roblox trails](https://create.roblox.com/docs/effects/trails). If the ribbon folds through the body or crosses itself, inspect the source animation and attachment placement before adding opacity.

Use a texture with a deliberate leading region and a softer trailing breakup. Avoid making the entire ribbon equally bright and opaque, which can turn a quick sword action into a wide solid curtain. Compare a narrow trace, a wider trace and no trace at normal speed. The strongest option should make the weapon direction easier to understand without hiding the target or the fighter's stance.

Begin the trace close to the meaningful sweep, not during the whole windup. Stop creating new trace before a large recovery reorientation if that movement should not read as another attack. Preserve a short amount of already formed history only as long as it supports the read. A miss should retain the sweep but omit the contact flash and surface sparks. This difference is part of visual honesty, even in a cinematic prototype.

## Give impact and dust different jobs

The spark fan should originate at the actual contact location and spread in a direction consistent with the visible collision. A radial burst from the character root often makes a hit seem disconnected from the blade. Keep the flash compact enough that the contact pose remains interpretable in adjacent frames. This recipe does not prescribe an all-screen white flash or a live-player freeze to sell force.

Dust must answer a ground event. A planted pivot can release a small scuff; a skid can leave a brief low wake; a landing can push puffs outward from the contact. Do not emit the same large dust cloud on every sword hit. If the floor material or contact normal is unknown, use a clearly labeled neutral test surface rather than inventing a specific environmental response. Keep dust world-relative so it remains at the ground while the actor leaves.

## AI authoring and matched review

Ask the AI for an editable phase sheet with trace start, contact accent, trace end and residue end. Generate original texture variants whose alpha and shape are inspected before assembly. Record a no-hit and hit version with the same swing, then a grounded and airborne version. The expected difference is visual consequence; the body animation and approved gameplay contract remain controlled variables.

Review the saved result with effects disabled first, then add the trace, then the contact group, then dust. This isolates whether a layer improves the read or conceals a defect. Inspect a repeated action and a discontinuous reposition for unwanted long ribbons. Numerical cleanup or atlas checks do not prove that the sword feels decisive.

## Failures, reduced tier and prompt

Reject a trace surviving through idle, a contact flash on a miss, sparks born at the wrong limb, dust following the actor after emission, or a recovery mistaken for another hit. In the reduced tier, keep a short readable blade trace and the primary contact accent; reduce minor sparks and dust coverage. Do not remove the hit/miss distinction.

Claude prompt: “Author this non-mesh sword treatment around the actual blade path. Supply hit/miss and ground/air comparisons, editable envelopes and original texture provenance. Keep the stance visible, make contact local and preserve a clean recovery. Show repeated-use cleanup and report unresolved camera or runtime failures instead of increasing brightness to hide them.”

Related: [Recipe index](INDEX.md), [Hellfire and smoke](01%20Hellfire%20tongues%20and%20detached%20smoke.md), [Lightning](04%20Lightning%20with%20stable%20connections%20and%20brief%20branches.md), [Deathstroke](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Deathstroke.md).
