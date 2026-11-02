---
title: Modifier order as an evidence experiment
date: 2026-10-24
tags: [smash, blender, modifiers, technical-art]
type: production-study
related: [INDEX.md]
implementation_tested: false
---

# Modifier order as an evidence experiment

## Evidence boundary

The local [Blender 4.4.3 RNA inspection](Sources/Blender_443_RNA_inspection.json) confirms distinct bevel, weighted-normal, triangulation and decimation controls. Triangulation metadata itself warns that preserving custom normals is not guaranteed for every method. This is read-only capability evidence. The experiment below is original proposed work; no modifier was applied and no shading result was tested in this research pass.

## Avoid a universal stack recipe

A modifier stack is a sequence of transformations, and later steps consume earlier results. Its correct order depends on the intended operation. A bevel on the original outline differs from a bevel on geometry already altered by a boolean or subdivision. The useful question is not “Which stack is professional?” but “Which stage creates the geometry and normals that the next stage needs?”

Write a short purpose beside every modifier. A mirror supplies symmetry. A bevel creates a physical edge transition. A normal adjustment changes shading interpretation. A triangulation step establishes a final face split. A reduction step removes geometry. If two steps claim to repair the same defect, test whether one is masking the other. Keep nondestructive source work separate from a frozen export candidate.

## A controlled stack comparison

Choose one representative asset with a broad plane, curved boundary and recessed detail. Save its source version and use fixed cameras and lights. Record the current stack and the exact property values relevant to the test. Duplicate only within an isolated laboratory file when implementation is authorized; do not experiment destructively on an approved shared asset.

Create a small number of hypotheses. For example, a wavy broad face may arise from geometry, normals or an unintended bevel interaction. Compare a version with the normal adjustment disabled, a version with the relevant bevel simplified, and a version with the base surface corrected. Inspect the same grazing-light view. The test should distinguish causes rather than produce three unrelated beauty renders.

When a stack order is changed, compare topology, silhouette and shading separately. A smoother highlight may conceal a shrunken opening. A cleaner wireframe may create a worse outline. If the object is used in contact, retain the contact test as a non-negotiable condition. Normal tricks must not conceal incorrect physical form.

## Worked SMASH exercise

Consider a Metropolis doorway with crisp architectural planes and softly beveled edges. The initial export shows dark wedges around the upper corners. An agent might add subdivision globally, producing a rounded doorway and changing its clearance. Instead, inspect the corner geometry, face split and normals. Determine whether the wedge is a real geometric depression or a shading artifact.

A useful comparison includes unlit silhouette, neutral clay with a broad light, a wire overlay, and the exported object. If the source looks correct but the export fails, investigate the conversion stage. If both fail in the same way, repair the source. Do not keep stacking corrective modifiers indefinitely until a single camera hides the defect.

Once the intended order is established, document why. A later collaborator needs to know that a step preserves a broad panel or freezes an export split, not just that “this order worked.” Make a regression view for the doorway's corner and opening. When dimensions change, rerun that small check before rebuilding the entire environment kit.

## Failure modes

Watch for applying scale or transforms at an unexamined point, relying on viewport-only settings, leaving render and viewport subdivision levels inconsistent with the delivered evidence, and comparing different object versions accidentally. Also watch for destructive application that removes the ability to revise dimensions without rebuilding details.

Another failure is assuming an RNA property means a feature was actually used successfully. Availability is only the first check. The current installed Blender was inspected read-only here; the authored result, export and runtime must still be evaluated for the particular asset.

## Acceptance and direction

Accept a stack when its purpose is documented, its output preserves required dimensions and contacts, and its exported candidate survives the relevant views. Store the source version, stack record and evidence beside the delivery. This provides a repair path when the next revision breaks a previously good result.

“Treat modifier order as a hypothesis. State the defect, preserve the source, compare a small set of controlled variants, and inspect geometry and shading independently. Freeze the accepted export candidate only after the required contact and dimension checks pass.”

Related: [Contact topology](01%20Topology%20for%20contact%20and%20moving%20clearances.md), [Bake triage](03%20Bake%20cages%20and%20skew%20triage.md), [Reusable panel interfaces](11%20Reusable%20panels%20and%20trim%20interfaces.md), [Index](INDEX.md).
