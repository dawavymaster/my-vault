---
title: "R6 animation improvement through a short transfer witness"
tags: [tool-research, production-workflow, proposed-experiment]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# R6 animation improvement through a short transfer witness

Related: [Art animation and media index](INDEX.md) · [Action baking as a constrained animation handoff](04%20Action%20baking%20as%20a%20constrained%20animation%20handoff.md) · [Rigify only where a control rig earns its complexity](08%20Rigify%20only%20where%20a%20control%20rig%20earns%20its%20complexity.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [Eclipse Blender bridge with explicit direction and outputs](14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) · [OBS native WebSocket for repeatable capture](20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md) · [VFX Forge existing plugin and runtime export contract](23%20VFX%20Forge%20existing%20plugin%20and%20runtime%20export%20contract.md)

## Direction before tools

The user identified twitchy R6 motion and strange footwork as recurring defects. Installing another rigging tool does not resolve those defects by itself. This original workflow makes pose intent, contact and transfer fidelity explicit. Eclipse remains the primary animation environment. Blender is an optional authoring or analysis companion, and the output still respects rigid R6 segments.

Choose one short action that exposes the current weakness: a planted punch, a pivoting kick or a character landing and recovering. Write its dramatic intention in one sentence. Then identify a handful of decisive poses and the time spent moving between them. A pose list should include the root, torso, head, shoulders, hips and support foot relationship; it must not rely on an invented elbow or knee to make the image work.

## Reference observation contract

Use a short existing rights-cleared reference in Eclipse Video if the companion passes its own synchronization test. Watch the full action at normal speed first. Record what was actually observed: continuous visual viewing, sampled frames and audio review are separate fields. Mark uncertainty when motion blur, camera movement or a cut hides the contact.

Translate the action's purpose rather than mechanically copying every limb angle. A realistic rotating forearm may need an R6 shoulder and torso adjustment. A grounded step needs a readable weight transfer before the support changes. Keep a simple floor marker and stable diagnostic camera so camera shake cannot disguise sliding. Deliberate anime holds are acceptable when they read as design, but a one-frame reversal caused by conflicting curves is a defect.

## Separate animation from transfer

First prove the action works in its authoring application. Review silhouette, contact and normal-speed rhythm without effects. If it is poor there, do not diagnose the export. If it is good there but poor after transfer, compare the exchange instead of rewriting the acting.

The transfer witness should contain one root translation, one torso turn, a held foot contact, one attached physical prop and a camera-FOV change. Document source and destination frame rates, object mapping, rest pose and direction. Use the existing Eclipse bridge before considering a replacement. Its experimental camera behavior deserves a separate check. Source metadata declaring Blender 4.2+ is not an end-to-end test on the user's4.4.3 setup.

## Evaluation and correction

Compare source and destination at the same timestamps, including intermediate samples around the contact. Measure foot displacement relative to the floor marker, root path and prop attachment offset. Watch at normal speed after the numeric comparison. A small numeric discrepancy may be visually harmless, while a brief sign flip can be devastating. Set tolerances before judging the result and explain them in relation to character size and shot framing.

When a mismatch appears, identify the first stage where it exists: source pose, constraint evaluation, baked output, bridge mapping, camera conversion or game playback. Correct that stage alone, then repeat the same witness. Avoid changing interpolation, scale and mapping simultaneously because the next result will not explain which change helped.

## Expand only after the witness passes

Apply the accepted method to a longer shot in segments. Each segment should retain contact markers and a clear motion phrase. Keep effects and sound disabled for the first animation review, then restore them and confirm that the body motion remains readable. Preserve approved ordinary locomotion and fliers; this research does not replace them.

Claude's completion report must include the source clip or scene revision, the witness results, the known exceptions and the exact evidence actually inspected. A successful bridge transfer does not prove excellent acting, and excellent acting in a preview does not prove runtime playback. This distinction saves usage because the next iteration targets a concrete defect rather than regenerating the entire cutscene.
