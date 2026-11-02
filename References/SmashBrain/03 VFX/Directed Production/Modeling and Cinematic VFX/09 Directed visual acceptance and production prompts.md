---
title: "Directed visual acceptance and production prompts"
tags: [research, directed-production, modeling, cinematic-vfx]
date: 2026-10-19
status: researched-guidance
implementation: false
---

# Directed visual acceptance and production prompts

Related: [Modeling and Cinematic VFX](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## This is an authored production system

The following procedure is original guidance for SMASH. It synthesizes the modeling, material, prop and effect studies in this collection into a review method. It is not a certificate of expertise and does not claim that a model has been trained by these files. The practical value is that the next production session can retrieve a small relevant packet, make explicit decisions and evaluate the result against evidence. Reading more notes is useful only when it changes those decisions and the finished output.

## Define the shot before evaluating detail

For every shot, write its purpose, focal subject, action, emotional turn, camera motivation and required end state. Add the visible secondary obligations: a hand settles on a grip, a cape clears the face, dust belongs to the impact site, a light reveals a form, or the next shot inherits a consistent prop position. These details are part of direction. They should not be discovered only after rendering a long sequence. A shot can be elaborate and still fail because the audience cannot tell what changed.

Do not equate attention with constant activity. A held pose can contain purposeful eye line, body weight and secondary settling. A quiet interval can prepare a major action. Conversely, idle noise on every joint, material and emitter can look nervous rather than alive. Ask what each movement communicates. If it has no purpose, compare the shot without it. The owner asks for acute detail and careful direction; that means deliberate choices at every level, including the choice to keep something still.

## Use staged acceptance

The first review evaluates staging and silhouette with simple materials and effects off. The second checks animation, support, contact and prop ownership. The third evaluates materials and lighting under the actual camera. The fourth introduces the essential VFX layers. The fifth checks the complete cut and transitions. Runtime lifecycle, multiplayer behavior and device cost require their own evidence when implementation is in scope. This ordering prevents a late flash or camera whip from being used as proof that a weak action has been fixed.

At each review, keep a concise defect ledger: exact interval, visible symptom, likely cause, responsible layer, intended repair and the evidence required to close it. Write “right hand separates from the grip during the release at this interval,” not “animation needs polish.” Write “smoke hides the target before the reaction is readable,” not “VFX too much.” Specific defects can be repaired and checked; vague criticism tends to produce arbitrary extra detail.

## Production prompt for a modeled cinematic asset

Use this prompt with the actual asset and shot names filled in:

> Read the current SMASH rules and the relevant character references, then retrieve the shot-first modeling, rigid-R6 fitting, shading and material-continuity notes. Inspect the actual reference images or footage and record what you viewed. State the asset's dramatic function, closest camera view, true dimensions, pivot and transform owner. Block the primary silhouette in Blender before tertiary detail. Check the critical views and the relevant R6 pose envelope. Separate geometry, normals, maps and lighting when diagnosing defects. Deliver source/export paths, inspected views, the remaining defect list and the exact unperformed checks. Do not claim a successful import or runtime test unless it occurred.

This prompt is a work order. It should be shortened to the relevant notes for a small task rather than attaching the entire vault. The acceptance evidence remains required even when the context packet is small.

## Production prompt for cinematic non-mesh VFX

> Read the current non-mesh rule, Forge runtime evidence and the specific shot brief. Inspect matching visual references. Define cause, origin, direction, protected focal regions, peak and residue before choosing carriers. Author the effect in Forge using allowed spatial particles, beams, trails or flipbooks; only approved Green Lantern constructs use mesh VFX. Bind cues to the actual Eclipse performance through a verified export/adapter contract. Do not assume Clear, Pause, Resume or direct Eclipse-to-Forge integration. Compare the effect-off action, standalone effect and integrated normal-speed shot. Check interruption, replay, residual work and the busiest visual overlap when implementation is authorized. Report evidence and remaining limitations.

## Reviewer questions

Can a new viewer identify the action without an explanation? Does the focal silhouette survive the effect peak? Is the model's detail appropriate for the actual view? Do materials remain coherent across cuts? Does every prop have a clear owner before and after release? Does the effect inherit the correct coordinate space? Is the quiet moment intentional or merely unfinished? Is the rapid moment decisive or unreadable? Does the next shot begin from a believable state? Which claims are based on stills, motion, source reading or tests?

No self-awarded numerical score substitutes for those answers. A reviewer can use a score to prioritize issues, but should attach the actual visual evidence and concrete defects. The final handoff states what changed, why, what was inspected and which checks remain. Preserve Loco190, Theme089/Inked Steel, the current G-only control-denial rule and The Flash's no-see-through-afterimage direction. No live implementation, roster change or publication was performed by this research collection.

Related production dependencies: [prop ownership](05%20Animated%20props%20and%20transform%20ownership.md), [Forge lifecycle](07%20Forge%20cue%20lifecycles%20and%20retiming%20boundaries.md), [lighting and cost](08%20Lighting%20readability%20and%20overdraw%20budgets.md), [inspected diagrams and drills](10%20Inspected%20visual%20references%20and%20study%20drills.md).
