---
title: Claude non-mesh failure-driven authoring protocol
tags: [prompt, claude, vfx, non-mesh, acceptance]
date: 2026-10-16
---

# Claude non-mesh failure-driven authoring protocol

Use this protocol after the [first production brief](../../Prompts/Claude%20non-mesh%20VFX%20production%20brief.md). It adds a failure-driven iteration method rather than repeating the initial layer-planning instructions. It is a retrieval and work contract, not model-weight training, an installation request or permission to modify the live game.

## Begin with a falsifiable visual question

Replace requests such as make it more professional with a concrete question. Examples: does the shield reveal the contact direction; does the projectile wake remain behind the projectile; does the water splash appear attached to the support; does the teleport close without leaving a second arrival flash; does the ice gathering remain readable from the opponent's normal camera? The question should have a visible failure state and a specific comparison that could expose it.

Read the relevant recipe and engine contract, then inspect the actual selected reference excerpt. Write one observed decision, one uncertainty and one adaptation. If you know only the final appearance, leave the source renderer unknown. If a tutorial exposes an object type, name the frame and limit the claim to that moment. A source list is not a reference receipt, and a downloaded file is not evidence that its motion was reviewed.

## Construct a hypothesis ledger

For each suspected defect, record symptom, possible cause, discriminating test and expected correction. A flat-looking effect might come from coplanar layers, camera-facing choices, missing depth offsets, poor timing or a single oversized sprite. Do not choose the first explanation simply because it is easy to change. The [camera/background study](../../Visual%20Studies/02%20Abyss%20Blitz%20and%20the%20camera-background%20test.md) provides an existing comparison pattern.

A wrong-looking texture edge may come from source RGB, alpha export, cell gutters, filtering, blend behavior or an unintended background baked into the image. The [texture contract](../Engine%20and%20Lifecycle/01%20Texture%20alpha%20is%20a%20production%20contract%20not%20a%20glow%20fix.md) and [offline atlas controls](../Lab/Atlas%20integrity%20and%20temporal%20sampling%20counterexamples.md) help separate these causes. Do not use brighter glow as a universal repair because it can conceal the symptom while increasing interference.

## Request editable AI outputs

Ask for a parameterized path, layer specification, frame sequence plan, texture-generation recipe or small implementation patch within the authorized scope. Require meaningful controls: silhouette width, negative-space area, birth distribution, source orientation, peak duration, residue lifetime and quality-tier reductions. Avoid opaque generated outputs that cannot be revised after a failed camera test.

For generated textures, define the intended visual job and alpha contract before generation. Keep registration and framing consistent across cells. Specify whether the sequence loops, dissipates or contains a held state. Inspect the decoded atlas and separate cell strip. Reject unexpected duplicated frames, changing canvas centers and essential peaks that disappear at the tested timing. Do not force additional resolution or file size merely to make the vault larger.

For generated code, require ownership and cleanup to be understandable. Identify what may call the effect, which inputs are authoritative, which values are cosmetic, and which object owns cancellation. A helper's use of a server event or a familiar plugin function does not prove correctness. The [original lifecycle contract](../../Engine%20and%20Lifecycle/05%20Separate%20effect%20birth%20cancellation%20and%20replay%20authority.md) remains mandatory.

## Run controlled visual comparisons

Create a plain version that proves spatial placement, an essential-layer version that proves meaning and a complete version that adds identity. Keep camera, lighting, playback speed and action timing matched across the comparison. If all of them change at once, explain why the evidence still isolates the suspected defect; otherwise redo the comparison.

Use at least the viewpoints required by the task, including the target's view when gameplay readability matters. Inspect near, ordinary and distant presentation where relevant. A cinematic close-up and an ordinary arena camera are different acceptance contexts. For moving effects, review normal-speed playback and targeted failure intervals. Still sheets help diagnose shape and phase but cannot prove fluidity or absence of flicker.

Record the worst frame as well as the best frame. For a shield, the worst frame may be the moment it obscures the defender. For a water effect, it may be the slope where the footprint floats. For a projectile, it may be the first frame after a correction or teleport. For a portal, it may be a side view exposing an unsupported interior plane. The [new recipe index](../Design%20Recipes/INDEX.md) supplies distinct material and interaction cases for these tests.

## Preserve meaning while reducing cost

State which layer communicates range, phase, ownership or contact before selecting a reduced tier. Remove redundant accents before removing essential information. If reducing density creates visible beads or gaps, consider changing the representation instead of accepting a degraded version of the same setup. The [quality-tier study](../../Engine%20and%20Lifecycle/06%20Measure%20non-mesh%20cost%20without%20erasing%20the%20attack.md) is a starting contract, not a measured budget for every device.

Record actual profiler evidence only when the relevant environment was tested. Object count, PNG bytes, raw decoded image bytes and GPU cost are different measures. Report the device, scene, concurrent effects and comparison conditions. A lightweight isolated effect can become expensive when several players overlap it near the camera. Do not claim optimization from a smaller script or a lower emitter count alone.

## Review interruption and handoff separately from appearance

Test cancellation before release, immediately after release and during residue. Test owner removal, missing contact data and rapid reuse. A shield or portal may have several layers whose cleanup order affects the visual sentence. A successful normal ending does not prove a successful interrupted ending. The [portal study](../Visual%20Studies/05%20Portal%20opening%20and%20collapse%20use%20different%20visual%20sentences.md) provides a concrete opening/closure distinction.

If a future implementation involves streamed objects, delayed assets or multiplayer events, use the new engine studies to specify fallback behavior before adding polish. Never let a cosmetic fallback invent damage, a target position or a control-denial state. Preserve approved locomotion and Theme089/Inked Steel. Only G may introduce the protected stun/knockdown/control-denial behavior; decorative force imagery is not authority to move another player.

## Acceptance packet and stop condition

Return a concise question-to-evidence table: the question, reference excerpt, changed artifact, comparison result and unresolved limitation. Link the editable source and the actual captures. Record which claims came from official documentation, which came from observed footage, which are original proposals and which were tested. If an environment is unavailable, finish the reviewable offline work and label the dependent checks honestly.

Do not continue adding layers after the defined problem is solved merely to inflate complexity. Conversely, do not stop at a successful code run when the visual question remains unanswered. A candidate is ready for the next stage when its required reads survive the relevant comparisons, its known lifecycle failures are handled and the evidence matches the claimed scope. This is the practical meaning of a high quality bar; it is not a promise of perfection.

Related: [Expansion index](../INDEX.md) · [Prompt index](INDEX.md) · [Engine index](../Engine%20and%20Lifecycle/INDEX.md) · [Reference-first acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
