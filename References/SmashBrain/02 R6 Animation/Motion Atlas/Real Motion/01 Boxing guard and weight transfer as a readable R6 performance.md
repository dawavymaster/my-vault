---
title: "Boxing guard and weight transfer as a readable R6 performance"
date: 2026-10-17
tags: [animation, r6, real-motion, sampled-reference, production]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Boxing guard and weight transfer as a readable R6 performance

## Evidence and question

How can a guard look alive without becoming a twitch loop? The first reference is [Dave Boxing Coach's home-course preview](https://www.youtube.com/watch?v=7CH782gvC_g), published 2020-05-31. England Boxing links this exact video under Wimborne ABC in its [Stay Active resource directory](https://www.englandboxing.org/members/stay-active/). That establishes a federation-linked coaching source, not a claim that the clip is a complete boxing curriculum.

Observed stills: at 39.800–39.867 seconds both hands are near the face. Across 39.900–40.033 one arm extends while the other stays close. By 40.167 the extended arm has returned; by 40.267–40.433 the body presents a narrower side-facing shape and a heel is lifted. The 38–42-second sheet provides surrounding poses. These are sampled image observations, not force measurements or confirmation of exact foot pressure.

A second [stance-switch video](https://www.youtube.com/watch?v=Z8SpUUu-C88), published 2020-04-23 by the same creator, is also linked by England Boxing. Its inspected 310–316-second samples show a prolonged wide, extended-arm demonstration pose. They do not establish a complete stance switch. Use that material for silhouette comparison; the first clip is the principal action study. No audio or continuous playback was reviewed.

Evidence sheets: [Punch detail](Media/7CH782gvC_g/Frames/punch-detail-39-40.jpg) · [Surrounding action](Media/7CH782gvC_g/Frames/guard-punch-38-42.jpg) · [Held demonstration pose](Media/Z8SpUUu-C88/Frames/switch-310-316.jpg).

## Original production guidance: preserve jobs, not human joint counts

Start with a description of what each visible body mass is doing. One hand presents the attack, the other remains visually associated with defense, the head has a direction of attention, the trunk establishes facing, and the feet define the available base. Those are animation jobs. A human elbow angle is only one means of performing a job. Classic R6 has one rigid block per arm and leg; it cannot reproduce the reference's articulated elbow and wrist shapes literally. Choose a convincing block silhouette for each job before planning intermediate keys.

For a proposed ordinary punch, make five thumbnail poses: guard, commitment, extension, recoil, and recovered guard. Draw the hand silhouette and torso direction in all five. Then hide the striking arm and inspect the rest of the sequence. If the body becomes a static mannequin, the punch is under-authored. If every remaining part swings as far as the striking arm, the performance has lost hierarchy. The support structure should change enough to explain the action while leaving one clear leading event.

A guard is a relationship, not a fixed world-space pose. When the torso turns, a hand near the cheek can move in world space while remaining stable relative to the head. Conversely, an arm keyed with constant local rotation can travel across the face when its parent rotates. Ask Claude to report both spaces when a guard looks noisy. Inspect a head-relative hand-end witness and the rendered silhouette. Do not assume the witness must be motionless: controlled guard adjustments may be intentional, but each should have a reason.

Do not distribute low-amplitude oscillation equally across all joints to simulate life. Propose one slow breathing influence, one deliberate attention change, and event-related adjustments only where needed. Use an intentionally quiet version as the comparison. If the quiet guard reads more confident, remove motion instead of smoothing every noisy channel. The target is legible intent, not continuous activity. Idle motion from this study is a design exercise and does not authorize replacing approved locomotion.

## Footwork planning without pretending to measure pressure

Make a floor plan next to the pose thumbnails. Name the support witness during commitment and identify which foot is free to move. A heel lift, apparent pivot, or changing silhouette suggests a contact question; it does not reveal the ground reaction force. Record the proposed contact mode explicitly: stable witness, pivot around witness, intentional release, or replacement. The animation reviewer should be able to distinguish an intentional step from accidental skating without guessing what the animator meant.

A useful first experiment keeps travel modest. Author the trunk turn and striking-arm path over a planned base, then add the recovery step only if the next attack needs a different base. Avoid building a large root lunge first and asking the legs to conceal the displacement afterward. That often produces the complaint that feet move without weight. Instead, decide where the next support must exist and let the root path connect those planned supports.

For a moving arena surface, evaluate contact in the support's local frame. A planted foot can move in world space because the platform moves. For a static floor, the same world movement may be a slide. This is why a screenshot or raw root-distance curve cannot certify contact quality. Use a declared support transform, a source-time ledger, and the same sample cadence for comparisons. Numerical drift is a diagnostic; it does not grade stance appeal.

When a character lowers before the punch, use the linked owner crouch standard. Intentional upper-leg overlap with the torso is an approved R6 way to suggest bent knees. Do not solve a low stance by spreading the legs sideways into a split. Keep feet under the intended base, plan forward/back leg pitch, and evaluate the overlap from the gameplay camera and front/side views. The owner standard is a project requirement, not a sports biomechanics threshold.

## Timing and recovery experiment

Build two variants from the same five poses. In the first, use clear movement into extension and a controlled recovery. In the second, shorten the visible preparation while preserving the same recovered guard. Compare whether the second reads decisive or merely abrupt. Record the authoring frame rate and durations in seconds so a three-frame hold cannot silently change meaning when the timeline rate changes. These are proposed variants, not timing extracted from this footage.

Do not add a body shake at every punch peak by default. The reference is useful because arm and torso relationships can be studied without an effect obscuring them. For SMASH Universe, establish the pose first, then add permitted non-mesh accents if the move brief needs them. An impact streak can reinforce direction but cannot repair an arm that changes sides unexpectedly. Green Lantern constructs and physical props retain their separately documented exceptions.

Recovery deserves an authored destination. Return the striking hand through a readable route while the body finishes settling over its planned support. A direct blend into idle may be technically smooth yet erase the sense of commitment. Compare the silhouette immediately before the transition with the first locomotion pose. If the feet are incompatible, adjust the recovery destination rather than secretly changing the approved locomotion clip.

## Claude production brief and acceptance

Ask Claude: “Use the linked boxing samples to identify the striking-hand job, free-hand guard job, trunk-facing change, and visible contact questions. Make a five-pose rigid-R6 plan, declare support modes, and explain every deviation from the human reference. Do not invent elbows or infer pressure measurements. Preserve the owner crouch standard and current movement authority. Present a no-VFX version before adding effects.”

Reject a submission if the non-striking arm has unexplained reversals, both feet slide during a claimed plant, the head snaps because two systems write it, or the body resets before the arm finishes its job. Request the smallest diagnostic capture that distinguishes the cause: isolated authored animation, runtime animation with competing writers isolated in an authorized test environment, and the final integrated result. This note performed no such runtime test.

A passing review needs actual playback at gameplay distance, a contact witness plot with declared cadence, and a transition into the existing controller. The downloaded reference and inspected frames are inputs to that review, not proof that Claude has produced a good punch. Ordinary punches must not gain stun, anchoring, drag, or input denial from this research; those behaviors remain restricted to G.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Kicking support rotation and recovery without imaginary knees](02%20Kicking%20support%20rotation%20and%20recovery%20without%20imaginary%20knees.md)
- [Judo balance and redirection as a two-body animation problem](03%20Judo%20balance%20and%20redirection%20as%20a%20two-body%20animation%20problem.md)
- [Translate human and mocap reference into deliberate R6 staging](06%20Translate%20human%20and%20mocap%20reference%20into%20deliberate%20R6%20staging.md)
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Blend windows that preserve contact poses](../../Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md)
- [Separating body motion from travel distance](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
