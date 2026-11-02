---
title: "Judo balance and redirection as a two-body animation problem"
date: 2026-10-17
tags: [animation, r6, real-motion, choreography, sampled-reference]
status: researched-proposed
implementation: false
continuous_viewing: false
audio_reviewed: false
---

# Judo balance and redirection as a two-body animation problem

## Evidence and question

How do two bodies appear connected without one looking like a prop attached to the other? [KODOKAN's Basic movements](https://www.youtube.com/watch?v=zbBtzBd9Eg4), published 2020-04-14, is a Kodomo-no-Kata instructional production. The [International Judo Federation's channel announcement](https://www.ijf.org/news/show/kodokan-launched-official-youtube-channel) explicitly links the same KODOKAN channel ID and describes the Kodokan, IJF, and French federation collaboration.

Observed samples: at 60.000–61.267 seconds the pair travels with maintained upper-body connection while their feet take different positions. At 61.500–62.500 their orientation relative to the camera changes markedly; one briefly obscures the other. The separate 84.000–86.267 sequence is captioned Ushiro-sabaki and shows a turn to a new facing. At 87.767 the next movement title appears. These are cooperative movement demonstrations, not a resisted contest, a wrestling rules lesson, or proof of pressure transfer.

Evidence sheets: [Partner travel](Media/zbBtzBd9Eg4/Frames/partner-travel-60-64.jpg) · [Change of facing](Media/zbBtzBd9Eg4/Frames/turn-84-88.jpg). No audio or continuous playback was reviewed. The source does not authorize a game throw or provide exact joint-force data.

## Original production guidance: solve a shared scene

Begin with the pair as one composition containing two independent support systems. Give each actor a root path, facing path, contact schedule, and visible intention. Then define only the connections that the scene actually needs. A temporary hand-to-torso contact does not mean every body transform should inherit from the other actor. Parenting an entire opponent to the attacker can make a convenient preview, but it removes independent weight and often hides contradictions until the camera changes.

For an animation study, make a neutral two-person turn with no throw. Actor A changes facing while Actor B adjusts to preserve a readable relationship. The target quality is that both sets of feet explain their positions. Start with a top view and mark three or four route landmarks. If the roots cross the same point, decide whether that is intentional staging or a collision. Do not postpone that decision until after arm poses are polished.

A contact pair should have an explicit start, maintained interval, and release. Before contact, the hand approaches a surface. During contact, the hand-end witness stays associated with a chosen region of the other actor. After release, it follows its own path. If the hand is constrained before it visibly arrives, it can pop onto the partner. If the constraint survives release, the arm can pull the body back or overshoot. These are animation and scene-ownership questions, not evidence of a sports technique's effectiveness.

## Translating connection into rigid R6

Human gripping demonstrations rely on fingers, wrists, elbows, shoulder motion, and fabric. R6 has a rigid arm block instead of that articulated chain. Choose a readable approximation: a block end near the shoulder, chest, or forearm region can communicate contact without a simulated grip. Do not call it an anatomically accurate hold. The aim is clear staging for a fictional performance, and the camera must make the intended connection legible.

The contact point cannot be solved independently of body spacing. If both rigid arms must reach incompatible targets, first adjust spacing, root facing, or the chosen contact region. Avoid repeated per-frame corrections that stretch arms, teleport roots, or force the torso through the partner. A proposed solve should show the reach envelope of the actual rigid limb. When only one contact is needed to explain the action, removing an unnecessary second contact may be better than overconstraining both.

The owner crouch standard applies to lowered poses in this study. Use forward/back pitch, planned root/torso lowering, and intended upper-leg overlap for the bent-knee illusion. Do not widen the stance into a side split to manufacture clearance. The contact ledger should identify whether each foot stays, pivots, or steps as the bodies change direction. Intentional torso-leg overlap does not authorize foot-floor penetration or arbitrary intersection between the two characters.

For a stationary-floor shot, a ground witness can be compared in world space. On a moving platform, use platform-local coordinates. For a hand touching another actor, the target region moves with that actor, so the witness belongs in the relevant body-local frame. These are different coordinate contracts. A single world-space error value cannot answer all three contact questions, especially if the camera also moves.

## Redirection without unauthorized control denial

The game's rule is explicit: only G may stun, knock down, anchor, drag, freeze input, or otherwise deny the opponent control. This research therefore does not prescribe ordinary grabs, throws, forced facing, or forced root trajectories for normal attacks. A non-G move can borrow the attacker's visible preparation and turn while leaving the opponent's control intact. Do not disguise a mechanical pull as a “visual-only adjustment” if it moves the live opponent.

For a G-authorized cinematic, first establish a shared action coordinate frame and write the outcome contract. State which actor owns each phase, how cancellation releases both actors, and how the scene returns to normal controllers. The hand-contact solve should follow that approved choreography. Reference footage can inform appearance, but it cannot decide network authority, damage, stun duration, or when control is restored.

A useful offline diagnostic is a pair of proxy characters and visible contact markers, with no live-game integration. Run the staging once with only root paths, again with arm poses, and again with the camera. If the root-only version is confusing, arm detail is unlikely to rescue it. If the arm version works in a fixed camera but fails under the planned orbit, the connection may have been a projection trick. Decide whether that trick is acceptable for a locked cinematic or needs a more robust solve.

## Phase design and rejection criteria

Propose a sequence of approach, contact recognition, shared turn, separation, and independently balanced recovery. The recognition pose gives the viewer a chance to understand why the next turn is connected. It need not be a long freeze. Test a brief readable pose against a continuously flowing version, keeping the event intent constant. These durations would be authoring experiments; none were measured as a universal judo timing rule.

During the shared turn, inspect each actor separately. Hide Actor A and check whether Actor B's feet form a coherent movement, then reverse the test. This does not mean both must be fully self-supporting at every instant of an authorized throw, but it exposes accidentally omitted steps. If an actor is intentionally airborne, mark that interval and stop demanding a foot plant until the next contact.

Ask Claude: “Use the Kodokan samples to study connected travel and changes of facing, not injury mechanics. Build a two-actor rigid-R6 scene with declared body spacing, reachable contact regions, separate support schedules, and a release event. Explain which details are adapted because elbows and wrists are absent. Keep opponent control denial exclusively within G and show the cancellation destination for both actors.”

Reject a scene if contact begins invisibly, a rigid arm changes effective length, one actor becomes a permanently attached prop, both feet skate during a declared plant, or release leaves a hidden constraint active. A numeric contact pass still needs visual playback because a correct distance can accompany an ugly silhouette. This study includes no native two-actor implementation or measured runtime result; it defines the review the eventual implementation must survive.

## Related production notes

- [Owner requirements for crouches and kicks](../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
- [Landing and deceleration as contact then settling](04%20Landing%20and%20deceleration%20as%20contact%20then%20settling.md)
- [Parkour trajectories and changing support for rigid avatars](05%20Parkour%20trajectories%20and%20changing%20support%20for%20rigid%20avatars.md)
- [Kicking support rotation and recovery without imaginary knees](02%20Kicking%20support%20rotation%20and%20recovery%20without%20imaginary%20knees.md)
- [Two-actor contact as a shared spatial solve](../../Development%20Studies/Animation%20and%20rigging/Two-actor%20contact%20as%20a%20shared%20spatial%20solve.md)
- [A contact ledger for changing support](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Prop release and handoff without a jump](../../Development%20Studies/Animation%20and%20rigging/Prop%20release%20and%20handoff%20without%20a%20jump.md)
- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
