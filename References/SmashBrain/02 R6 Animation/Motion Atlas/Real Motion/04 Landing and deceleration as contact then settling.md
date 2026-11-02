---
title: "Landing and deceleration as contact then settling"
date: 2026-10-17
tags: [animation, r6, real-motion, landing, sampled-reference]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Landing and deceleration as contact then settling

## Evidence and question

How can a landing feel heavy without a large sideways leg spread or repeated shaking? The primary reference is [Nile Wilson's landing demonstration](https://www.youtube.com/watch?v=lUNB-CH2gOQ), published 2015-08-01. The creator's [gymnastics organization identifies him as its founder and describes his Olympic experience](https://nilewilsongymnastics.com/meet-the-team/). This is an athlete-authored demonstration, not a medical prescription or a universal landing standard.

Observed samples: 71.204 seconds shows an inverted airborne body, 71.405 a rotating body approaching upright, and 71.605 a lowered posture near the floor. Across 71.805–72.606 the arms extend outward and the body remains lowered. The low, wide-angle camera and motion blur prevent exact sole-contact measurement. A dissolve around 69.5–70.0 means that interval must not be treated as one continuous physical movement.

Evidence sheets: [Surrounding sequence](Media/lUNB-CH2gOQ/Frames/landing-68-72.jpg) · [Landing detail](Media/lUNB-CH2gOQ/Frames/landing-detail-71-73.jpg). These are sampled frames, not continuous playback or an audio review. No physical force, acceleration, or injury-risk conclusion was measured.

## Original production guidance: separate arrival from completion

In an authored landing, the moment the character reaches the ground is not necessarily the moment the performance ends. Define three events: arrival at the intended surface, visual absorption or settling, and readiness for the next action. If all three share one keyframe, the avatar can look as though it hit an invisible switch and immediately became idle. If settling repeats for too long, the body can feel rubbery or indecisive. Those are staging problems that should be solved before adding dust.

Begin with an airborne silhouette and a final stable silhouette. Draw the intended travel path between them, then locate the first support event. This separates where the body is going from how it changes shape. For R6, the reduced silhouette can suggest compression through root/torso lowering, leg pitch, and approved upper-leg overlap. It cannot reproduce human knee and ankle flexion. The owner crouch standard explicitly allows the overlap and prohibits solving the height reduction with sideways splits.

A landing should have a reason for its direction. A character descending vertically, arriving with forward travel, or completing a turn needs a different recovery destination. Do not use one generic crouch on every arrival. State whether the action intends to stop, continue, or redirect. For a stop, the final root path should stop at a usable support arrangement. For a continuation, the landing should prepare the next step. For a redirection, the facing and contact schedule must explain the change.

## A practical authoring experiment

Create a small offline blockout with a visible floor and no effects. Use the same arrival path for three proposed variants. Variant A settles immediately into a quiet pose. Variant B adds a short controlled follow-through of torso and arms. Variant C adds a second rebound. Compare the versions at normal gameplay distance. The experiment is meant to discover whether extra motion improves the action; it is not a recommendation that every landing should contain a second rebound.

Keep the primary floor witness visible in the diagnostic view. After the declared contact, inspect whether the body continues moving relative to that witness. Some remaining root movement may be necessary for the settling pose, but the solver must preserve the intended contact rather than dragging the foot to compensate. If both rigid feet are required to remain fully flat while the torso drops deeply, test feasibility in the actual rig. Change the pose demand when the constraints conflict; do not add imaginary ankle articulation.

Use the owner standard's distinction between intended upper-leg overlap and unwanted intersections. The top of a leg disappearing into the torso can be an approved illusion. A sole passing below the ground is a different issue. So is a foot sliding away from the body while the animation claims a plant. Check those independently. A silhouette-only reviewer may miss floor penetration; a contact-only reviewer may approve an unattractive split pose. Both views are necessary.

## Deceleration is more than a root curve

For a running stop, do not copy a vertical landing pose and simply translate it along the floor. First decide the final footprint and facing, then design the preceding step or steps that make the destination understandable. This is an original production method, not a measured prescription from the gymnastics clip. The reference supplies an example of arrival followed by settling; a horizontal stopping action needs its own suitable reference before close imitation is claimed.

Inspect the relationship between root speed and body shape. A body that is already in its final settled shape while the root still travels quickly may read as sliding. A root that stops while the arms and torso continue can communicate follow-through, but excessive continuation may look disconnected. Plot these channels separately and compare the rendering. Do not demand that every channel share the same ease curve. Coordinated timing often needs different peaks and settling deadlines.

Avoid a universal physical acceleration number. The game scale, character proportions, camera, move fantasy, and current movement controller all affect the authored result. Record chosen distances, durations, and the reasoning for them. If an animator samples world-space witness traces, preserve exact timestamps and the supporting surface transform. A discontinuity or missing sample should make a metric inconclusive, not silently count as a perfect stop.

## Camera and effects should explain the event

The source's low camera is useful for silhouette but distorts depth and obscures exact contact. Do not measure world distance by treating its pixel coordinates as an orthographic view. For the game study, keep a fixed diagnostic camera and a separate intended gameplay camera. If the apparent weight exists only because of a large camera jolt, improve the body animation first. The camera can accent arrival, but it should not make a broken support pose impossible to inspect.

The owner's non-mesh VFX preference applies to landing accents. A proposed dust puff, small particle burst, or texture-based impact element should originate from a justified support location and have a clear end. It must not obscure the entire recovery interval. Effects should also respect visibility and performance tiers, but this note proposes no universal particle budget and performs no renderer test. A saved reference video is not proof that an effect is optimized.

## Claude prompt and acceptance

Ask Claude: “Study the linked landing samples and distinguish airborne approach, uncertain first contact, lowered settling, and recovered readiness. Build a rigid-R6 pose plan using the owner's forward/back leg pitch and torso-overlap standard. Declare whether the character stops, continues, or redirects. Present the floor witnesses, root path, and settling deadline before VFX. Do not infer exact impact force or diagnose real athletic technique.”

Reject a result if the landing snaps to idle, repeats an unexplained body tremor, spreads the legs sideways to obtain depth, hides missing contact under dust, or changes the approved movement system to make the visual pass. For an ordinary move, landing presentation must not become opponent stun, knockdown, or control denial. Those remain G-only mechanics.

Acceptance requires actual rendered playback through arrival, settling, and the next action, with a second view that exposes feet and floor. Include a comparison against the fixed-camera blockout and explain any remaining intentional stylization. This note contains no created animation, Studio test, or continuous source viewing; its proposed experiments remain untested.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Parkour trajectories and changing support for rigid avatars](05%20Parkour%20trajectories%20and%20changing%20support%20for%20rigid%20avatars.md)
- [Translate human and mocap reference into deliberate R6 staging](06%20Translate%20human%20and%20mocap%20reference%20into%20deliberate%20R6%20staging.md)
- [Judo balance and redirection as a two-body animation problem](03%20Judo%20balance%20and%20redirection%20as%20a%20two-body%20animation%20problem.md)
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Secondary motion with an explicit settling deadline](../../Development%20Studies/Animation%20and%20rigging/Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)
- [Separating body motion from travel distance](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
