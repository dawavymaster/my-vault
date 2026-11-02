---
title: "Dempsey Roll: raw motion before spectacle"
tags: [cutscenes, r6, reconstruction, study]
date: 2026-10-26
status: sampled-study-and-original-production-guidance
implementation_tested: false
---

# Dempsey Roll: raw motion before spectacle

## A useful paired reference

[Ultik, Dempsey Roll](https://www.youtube.com/watch?v=0BKQ4MPwG5Q) contains a finished ability demonstration and a later block-rig presentation. The description credits Ultik's animation, Snaliel's effects, Benere and Speciro's models, and Ihop/pinedev's sound. These are creator-supplied credits. Historical access/pricing statements in the description are not current game facts. [Overview](../Study%20Frames/Session015/0BKQ4MPwG5Q-overview.jpg), [raw-motion samples](../Study%20Frames/Session015/0BKQ4MPwG5Q-detail.jpg), [video](../Media/Creator%20Showcases%202026-10-26/0BKQ4MPwG5Q.mp4).

The finished samples show close fists, a green aura and a displaced receiver. The later 24–28 second samples expose colored block faces: a large fist crosses the image at 24.267, the face is close at 24.533–24.8, then an extended arm and shoulder line dominate around 25.333–26.4. A more open frontal pose appears by 26.667–27.2, followed by the other body's head in the foreground. This is evidence of a useful raw/finished comparison, not proof that the two segments have identical timing or camera settings. Review used still samples, with no audio or full playback.

## Reconstruct what the body contributes

Start by identifying three things the effect-free version must explain: the strike direction, the body that supplies the force, and the body that receives it. Make a torso center path that shifts through the exchange rather than staying frozen while the shoulders flap. R6 has fewer articulation points than a human boxer, so use the root/torso relationship and the placement of the head to make the compression and unwind apparent. The fist's arc should belong to that whole-body turn. A shoulder-only rotation with identical left and right timing tends to look like a toy mechanism.

Build an asymmetric pattern. One side establishes the incoming threat, the opposite side prepares during that commitment, and the torso changes orientation as the second side becomes active. The receiver needs a reason to remain within range: a cinematic paired interaction can author that relation explicitly. A playable ability needs the currently approved combat contract and server validation. This note does not authorize a prolonged stun, anchoring, input lock or new combo rule merely because the reference shows a dramatic sequence.

Use two temporary cameras. The first is a neutral three-quarter view that shows the bodies and floor. The second approximates the close reference composition. If the neutral view reveals a large separation between fist and target, fix the spatial relationship. The close camera may exaggerate the fist through perspective, but it should not be the only thing connecting the actors. A near-camera hand can occupy most of the image with relatively little world travel, which makes screenshots poor evidence of exact arm speed.

## Make a phase correspondence table

Do not align the raw and finished excerpts by their first visible frames and assume the rest matches. Name semantic anchors such as guard closed, torso passing center, near fist dominant, receiver head displaced, opposite shoulder prepared and recovery open. Find each anchor in both excerpts, then record a correspondence only when visible. Mark missing anchors as missing. This allows a meaningful comparison even if the editor shortened a pause or changed a camera.

The table should contain source ID, decoded timestamp, actor, action phase, screen position, occlusion and confidence. Source timestamps refer to the delivered video. They are not animation key numbers. A decoder can preserve a 60 fps presentation stream even when the underlying pose is held or the original animation was exported at a different cadence. Recovering a sequence of pictures is useful; claiming to have recovered the creator's curve handles is not justified.

## Add effects in a dependency order

First approve the body-only performance. Then add one primary streak that describes the attack direction. Add a brief contact cue only when the body event occurs. Add a separate residual layer for the displaced air or aura. The primary streak, contact burst and aura should not all have the same start, peak and lifetime. If every layer appears at full brightness immediately, the viewer loses the buildup and cannot tell which punch matters.

For SMASH, a proposed nonmesh version can use attachments, Trails, Beams and particles, with an explicit local-space versus world-space choice. That is a production proposal, not a claim about the reference's original construction. Test the streak with the camera on the opposite side: a flat shape that only works from the authoring view may fail when the player camera changes. Preserve the receiving character's face and major torso silhouette through the most informative frames. A large glow is useful only if it reinforces the motion.

## Review and prompt

Ask Claude for three outputs from the same saved animation: body-only, body plus primary effect, and complete presentation. Keep the time origin and action markers identical. Require a short comparison explaining what each added layer communicates. Reject changes that make the body-only version worse while making the final version brighter. Reject repeated invisible punches whose only evidence is a hit counter. Accept the pass only after the neutral view, the close view and the transition back to control all explain the same action.

This exercise improves production discipline through inspectable deliverables. It does not establish that Claude has mastered boxing, that this note contains a complete source reconstruction, or that a live ability has been tested. Related: [evidence-based reconstruction](01%20Evidence-based%20scene%20reconstruction.md), [R6 contact exchange](08%20Punches%20versus%20kicks%20-%20preserve%20the%20exchange.md), [VFX phase study](03%20Frigid%20Rush%20-%20contact%20and%20effect%20phases.md).
