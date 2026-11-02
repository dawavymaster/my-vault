---
title: "Separate authored gaze from audience attention"
tags: [research, cinematography, animation, ai, production]
date: 2026-10-16
evidence: original-experiment-and-production-guidance
implementation_tested: offline-only
---

# Separate authored gaze from audience attention

A head aimed toward a target and a viewer looking at that target are different outcomes. This lab gives the head a visible nose and two simple eye markers, so orientation can be inspected. Those markers move rigidly with the head. They do not rotate independently, converge on a near object, blink, deform the eyelids or express an internal thought. Any note describing this as a complete gaze or facial performance would therefore be inaccurate.

In the aborted version, the head turns toward the camera side while the reaching hand remains extended for part of the transition. The selected frame 36 already shows a different face orientation; frame 46 shows the backward torso shift and withdrawn hand. The separation of these changes is an authored lead-and-follow relationship. It suggests a direction for further acting work, but the scene contains no visible external stimulus that explains what the character has noticed. That missing cause limits the story that can be inferred.

Dana Boadway-Masson's facial-animation article advises checking apparent eye focus through the shot camera and treating facial-to-body sequencing as a useful starting point rather than a universal law. Its discussion supports inspecting the rendered result instead of trusting a target object's coordinates. This experiment only applies the broader attention-order question to a crude head marker. It does not implement the article's facial rig techniques or establish a biological rule about reaction timing.

Shawn Kelly's separate acting article argues for motivated blink placement rather than a fixed recurring blink schedule. No blink was authored here. A future facial pass should first identify the decision or attention change that a blink would serve. Adding automatic blinks to the proxy would increase motion without answering whether the scene communicates uncertainty, recognition or withdrawal. The choice to omit an unmotivated feature is a production decision, not proof that the existing performance is sufficient.

The camera also determines which secondary cues survive. The far arm in the current three-quarter view is largely hidden by the torso. The authoring file contains a raised off-hand response for the aborted version, but that stored animation contributes little to the inspected silhouette. This is an important distinction for AI review: an implemented curve is not automatically a visible performance improvement. Review what appears in the delivery frame, then decide whether to restage the limb or simplify it.

A useful future comparison would preserve the body timing while altering only the attention presentation. One version could show a small visible stimulus near the prop; another could reserve a brief insert for it. A third could keep the wide camera and exaggerate the head's readable angle. Each version should retain the same physical cause, and the reviewer should identify where the audience is expected to look before the reach changes. These are proposed comparisons, not executed variants.

For character cutscenes, avoid relying on eyes that occupy only a few pixels behind a mask, hair or emissive aura. A torso angle, pause in the weapon path or change in target-facing silhouette may communicate the decision more reliably at that scale. Close-ups can then enrich a decision that already has a physical basis. Camera choice, body motion and facial detail should share the same purpose rather than compete to explain three different events.

## Evidence

[Original experiment](Artifacts/experiment.json) · [Controlled hesitation revision](Artifacts/revision.json) · [Reproduction files](Artifacts/README.md)

## Sources

- [Dana Boadway-Masson - Facial Animation101](https://www.animationmentor.com/blog/facial-animation-101/)
- [Shawn Kelly - Blink for a Reason](https://www.animationmentor.com/blog/blink-for-a-reason-acting-advice-from-ilm-lead-animator-shawn-kelly/)

## Related production notes

[A hesitation needs a visible change in commitment](A%20hesitation%20needs%20a%20visible%20change%20in%20commitment.md) · [Preserve the body after a cinematic decision](Preserve%20the%20body%20after%20a%20cinematic%20decision.md) · [Lab index](INDEX.md)
