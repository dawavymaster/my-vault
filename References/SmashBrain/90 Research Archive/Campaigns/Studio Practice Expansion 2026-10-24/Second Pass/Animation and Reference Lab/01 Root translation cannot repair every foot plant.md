---
title: "01 Root translation cannot repair every foot plant"
tags: [smash-universe, research, animation, studio-practice, second-pass]
date: 2026-10-24
---

# 01 Root translation cannot repair every foot plant

Related: [Lab index](INDEX.md) | [02 Rigid six-part export and reimport evidence](02%20Rigid%20six-part%20export%20and%20reimport%20evidence.md) | [03 Bone axes are part of the reference contract](03%20Bone%20axes%20are%20part%20of%20the%20reference%20contract.md) | [05 A contact point is not a complete foot plant](05%20A%20contact%20point%20is%20not%20a%20complete%20foot%20plant.md)

## Tested question

Can one root translation repair two sliding feet without changing the pose? The new diagnostic answers the narrow mathematical question, then checks one viable result in evaluated Blender geometry. It does not infer when a foot ought to be planted. Those intervals and targets belong to the author.

For each contact, subtract its current world position from its declared target. The equal-weight mean of those displacement vectors minimizes the summed squared error for a common translation. Apply that proposed displacement to every witness analytically and report the residual for each contact. If the residual exceeds its declared tolerance, no common translation meets that tolerance for this equal-weight proposal. The report rejects the result instead of silently choosing one foot. Also reject a displacement that exceeds the allowed departure from the authored root path.

The synthetic test has six rigid weighted mesh parts and seven bones including a root. Intermediate poses deliberately give the feet different motions. The diagnostic rejects those incompatible plants. At the final pose, both feet have the same unwanted displacement, and a translation proposal exists. Applying that displacement to the armature object in the temporary scene brings both evaluated witnesses back to their anchors. This is actual Blender evaluation, not merely checking the same arithmetic twice. Source files and captured fixture versions remain separate from production.

## Use in an R6 repair

First identify whether the move genuinely requires one-foot support, two-foot support, a deliberate skid, or a flight interval. A kick generally should not force its airborne striking foot to remain at a ground anchor. A two-foot hold should not quietly become a one-foot hold because the solver found it easier. Label the intended support state before gathering coordinates.

Second declare the coordinate frame and movement owner. This helper accepts world-space targets. A moving platform requires targets reconstructed from the platform's current rigid transform; a saved world point will incorrectly resist the platform. A controller-driven root, parent constraint, or blended action can also invalidate the assumption that translating one object moves every witness equally. In those cases inspect the evaluated result and stop automatic correction.

Third choose the repair class. A common offset suggests a root-path defect. Diverging feet suggest hip placement, leg rotation, contact timing, scale, or the wrong anchor. An excessive correction suggests the authored path and the desired contact are incompatible. These are different bugs and should produce different revision requests.

## Claude task contract

Report current and target points, proposed world displacement, per-contact residual, maximum root budget, and the exact frame. Explain why the contact interval is valid. Produce a candidate in a new review file only after the movement owner is known. Preserve the original attack reach and recovery timing. Do not describe a rejected result as nearly fixed. The shipped helper produces proposals only and never writes an animation.

Evidence: `contact_translation.py`, the rigid-six v2 `contacts.json`, and `results.json` in the linked toolkit. Thresholds are fixture-specific numerical tolerances, not universal artistic standards.
