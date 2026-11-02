---
title: Maul performance and weapon contact
tags: [research, animation, character, maul, blender]
date: 2026-10-15
---

# Maul performance and weapon contact

Related: [Research index](../INDEX.md) · [Darth Maul](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Darth%20Maul.md) · [Contact polish prompt](../Prompts/Animation%20diagnosis%20and%20contact%20polish.md)

## Reference and evidence

[Inside the Final Duel: Maul vs. Ahsoka](https://www.starwars.com/video/inside-the-final-duel-maul-vs-ahsoka-star-wars-the-clone-wars) is an official production feature. [Video source](https://www.youtube.com/watch?v=-k5lHp6g77s) · [Local video](../Media/Tutorials/-k5lHp6g77s.mp4). Forty-eight extracted stills were inspected: sixteen overview images, sixteen from 134–174 seconds, and sixteen from 212–224 seconds. No continuous playback or dialogue transcription was performed.

Observed: the feature intercuts finished imagery, rough animation, performance-stage footage and interviews. At 144.667 seconds an on-screen credit identifies Lauren Mary Kim as a stunt performer. Stage samples contain wide stances, supported weapon positions, large directional changes and physical prop weapons. At 213.6–216 seconds a comparison reveals a rough environment and its lit counterpart. The 216.8–220 second images show Maul presenting a double-ended red weapon across changing body orientations. At 220.8–223.2 seconds, divided images compare physical performance with animated combat. A 224-second monitor frame shows rough digital fighters. These observations demonstrate the coexistence of several production stages; they do not establish the exact transfer algorithm, amount of cleanup, joint settings or a one-to-one correspondence between every sampled pose.

[Performance samples](../Evidence/-k5lHp6g77s-s4-stage-sheet.jpg) · [Animation comparison samples](../Evidence/-k5lHp6g77s-s4-final-sheet.jpg) · [Evidence ledger](../Records/session4_samples.json)

## Original production interpretation for SMASH Universe

The most useful question for Maul is whether the body and both weapon ends describe the same action. A convincing right-hand strike can still look broken when the far blade sweeps through the ribs, reverses its momentum without a grip change, or disappears behind an elbow. A two-ended weapon multiplies contact obligations. Treat the hilt, near tip, far tip, left palm, right palm, pelvis and feet as a connected system during blocking. This is a proposed diagnostic approach, not a claim about how the Star Wars team implemented its rig.

Begin with the project’s existing Maul assets. His notes describe spinning attacks, a returning saber, a finisher and an acrobatic dodge. Those notes are historical evidence rather than a license to replace working animations. Select one troublesome transition only after comparing the actual rig and current playback. If the main defect is a bad attachment offset, adjust that relationship in an isolated test. Reanimating the entire body would hide the root cause and make every future weapon pose expensive to maintain.

For a spin, plot both tips in the same coordinate space. Their paths should remain compatible with one rigid hilt. If one tip accelerates dramatically while the other stalls, decide whether the hilt is translating, rotating, or changing its pivot around a hand. Label that pivot explicitly. A decorative trail cannot explain impossible geometry. Disable trails during the first contact review, keep a plain line marking the weapon axis, and use two differently colored tip markers. These temporary helpers are for review, not the final game.

A spin needs an entry and an exit. The entry shifts the body out of the blade’s intended plane and arranges a useful grip; the exit brings the weapon back into a controllable guard. Avoid a pose where the arms reach their extension limit while the torso still rotates away. In a simplified character, compensate with shoulder and torso direction before introducing exaggerated wrist rotation. The visual objective is readable control over the weapon. Extreme joint range is not a substitute for planning the path.

Contact should transfer direction through the body. For a proposed parry, choose the contact location along the weapon, the incoming direction, and the direction of the deflection. Keep the hands close enough to control the leverage. A small turn of the torso can support a large apparent change at the blade tip. If the defender’s body reacts before the weapons approach, viewers see anticipation of the edit instead of a physical exchange. If it reacts long after separation, the contact feels disconnected. Evaluate this in real-time playback before polishing a single still.

The reference is useful precisely because physical performance and animation can be studied separately. A future animator could record safe, slow rehearsal with a lightweight prop, then use it to understand spacing and grips. The goal would be to preserve useful mechanics while designing a stronger screen pose for the game’s proportions. Do not attempt dangerous acrobatics for reference. Existing authorized footage and simple tabletop blocking are sufficient to answer most grip and path questions.

## Contact states and root motion

Give each hand an explicit state: gripping the hilt, sliding along it, releasing, reaching, or free. A grip is not merely a hand passing through the correct place for one frame. It has an interval during which position and orientation must remain coherent. During a slide, show a reason and a destination. During a release, let the opening hand and departing hilt separate visibly. For a catch, make the incoming weapon direction compatible with the palm and settle the wrist into the resulting load. Do not switch attachment ownership halfway through an unclear silhouette.

For the returning saber, separate the airborne path from the hand’s reach. The weapon can follow its authored arc while the body anticipates the catch. At the handoff, compare the evaluated world pose immediately before and after changing the attachment relationship. A discrepancy here often appears as a teleport even when the keys on the hand are smooth. Work on a duplicate action so the export can be compared with the source. The review should include the very first and last frames, where export ranges often expose a missing settling pose.

Root motion deserves its own pass. A forward spin may look energetic with a moving camera but slide visibly in a fixed side view. Mark where a foot is carrying weight and where it is intentionally gliding or airborne. The root’s translation, pelvis height and planted-foot interval should tell one story. Do not stretch the whole clip to a different gameplay duration without rechecking the contact intervals. A dramatic acceleration that looks suitable for a cinematic may be incompatible with a responsive, interruptible arena move.

Only G may stun or knock down in SMASH Universe. Historical Maul text includes other control effects; that is a documentation conflict to resolve against current implementation during an authorized implementation task. This research does not add lifts, flings, wall pins or forced reactions to ordinary attacks. A hit response can remain a short visual accent while preserving the opponent’s controls and the existing gameplay contract.

## Camera and finishing review

Choose a main camera that lets the viewer understand the weapon plane. A low angle is useful only if the far blade still separates from the torso. A shoulder camera can communicate confrontation, but an oversized foreground arm may hide the exact event being studied. Review the same action from the intended gameplay camera and one neutral diagnostic angle. If the diagnostic view reveals a collision, repair the pose or path. Do not rely exclusively on framing to conceal a problem that opponents will see from other directions.

For a future cinematic duel, reserve the closest framing for a meaningful change: a grip transfer, a narrowed eye line, or a weapon that nearly enters the opponent’s space. Establish both bodies first. An orbit should reveal a new relationship rather than spin merely because a camera rig permits it. Keep screen direction continuous through contact, or cross the axis in a visibly continuous movement that lets the audience track the change.

The finishing order should be body mechanics, weapon contact, spacing, camera, then trails and impact accents. A narrow core and controlled halo can preserve the blade’s direction. Excess bloom makes two blades merge into an unreadable band. Avoid a persistent full-disc smear during moments when viewers need to distinguish which end is attacking. A stylized smear can be an intentional short event; it should resolve into a stable pose with an understandable grip.

Acceptance evidence for future work should contain the original and revised action at identical playback speed, a fixed-camera contact pass, the actual game camera, and a record of the one root cause repaired. Test the active attack, a missed attack, a dodge into it, an interruption, and the recovery to approved locomotion. If the prop returns correctly only when the animation plays uninterrupted from frame one, it is not ready for gameplay. No such implementation tests were performed in this research session.

## Questions to carry forward

Which hand owns the hilt during each phase? Where is the far blade when the near blade crosses the camera? Does the planted foot remain planted after retargeting? Does a throw return to the evaluated hand location or to an old cached position? Can the effect remain legible without trails? Does canceling the move leave a stale attachment or detached weapon? These questions are more useful than asking for “more cinematic” motion without specifying what must remain physically coherent.
