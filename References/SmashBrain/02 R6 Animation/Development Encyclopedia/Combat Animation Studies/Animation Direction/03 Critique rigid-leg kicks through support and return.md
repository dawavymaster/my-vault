---
title: "03 Critique rigid-leg kicks through support and return"
date: 2026-10-17
tags: [research, r6, combat-animation, animation-direction, claude-workflow]
evidence: primary-text-and-sampled-image-inspection
continuous_review: false
audio_review: false
implementation_tested: false
---

# 03 Critique rigid-leg kicks through support and return

## A good kick is more than a high leg

The direction problem is to make a rigid body appear to choose and complete a demanding action. A leg reaching an impressive height does not establish support, commitment, or a useful return. The reviewer must distinguish what the pose communicates from what its mechanics would require. This note proposes visual critique and revision methods for the existing R6 contract. It does not add knees, ankles, toe joints, a segmented spine, or unapproved deformation.

Use the whole silhouette. If the striking leg occupies the upper half of the image while the torso, arms, and lower leg have no coherent relationship, increasing extension will amplify the confusion. First decide whether the kick reads as planted, stepping, jumping, spinning, or deliberately stylized beyond ordinary balance. Each choice has different evidence requirements. Do not criticize an airborne pose for lacking a planted foot, and do not describe a floating support foot as a jump unless the surrounding action communicates takeoff and landing.

## What was inspected

Hwoarang's targeted sheets contain extended kicks, leaning torso shapes, and returns toward guard. Sparks and camera changes limit contact judgments. Janxt's inspected kick-detail sheet shows a block-bodied performer lowering, leaning, and extending a rigid-looking leg toward the other performer around the labeled 15.15–15.20 second samples. It does not reveal the rig or certify that a support point stays planted between samples. These are silhouette references, not proof of compatible animation data.

[Shawn Kelly's body-first discussion](https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html) credits an exercise in which body motion is evaluated before the legs are restored. For R6 direction, use that as a way to identify the main body intent, then restore the legs and check whether the actual rigid chain can support the proposal. Hiding the legs is a diagnostic exercise, not permission to ignore them in the finished move.

## Name the support witness correctly

The corrected Hwoarang study states an important distinction: hip or root translation alone does not establish foot sliding. A chosen contact witness may remain fixed while a rigid support leg rotates. Conversely, a nearly stationary root does not guarantee that the chosen witness remains planted. The test concerns the witness relative to its support, together with reachability and the intended contact interval.

For a proposed planted kick, choose a specific visible or debug point on the supporting limb and a corresponding point or region on the supporting surface. State when that relationship is expected to hold and when it is allowed to release. Do not require the entire rectangular sole to remain flush through every rotation. If the intended contact rolls or pivots, identify that change instead of silently treating one witness as universal. This is a proposed review convention, not an assertion about hidden source-game collision.

## Counterrotation is a choice, not a magic correction

A torso leaning away from an extended leg can create a readable opposition of masses. That does not mean every kick needs the same counterrotation or that an equal-and-opposite angle is physically correct. In a spinning kick, the torso may carry rotation into the strike; in a compact front action, excessive backward lean may weaken the attack's direction. Start with the intended line of force and viewing silhouette, then compare alternative torso relationships.

In R6, describe the relationship using available whole-body and hip/shoulder orientations rather than imaginary waist or spinal segments. Where this note says torso counterrotation, it means the available torso/root relationship within the verified rig contract. Do not introduce a new joint to satisfy a prose instruction. If the needed shape cannot be achieved without unacceptable penetration or detachment, choose another pose design.

## Concrete revision: the high kick with a wandering support

Imagine a kick whose striking leg clearly reaches the target, but whose lower leg drifts sideways through the planted interval. The first task is to establish whether the design intends a pivot, step, slide, or fixed contact. If the intention is fixed contact, revise the relationship between torso travel and support-leg orientation while checking reachability. If a pivot is intended, show its beginning and release instead of disguising it as a frozen plant.

Do not repair this by freezing the root indiscriminately. That can force the upper body into a different and equally unconvincing motion, or conflict with gameplay movement authority. Compare an animation-space revision with the same approved movement setup. If the design requires new displacement behavior, report that dependency for separate review. The animation review must not secretly expand movement range or alter collision.

## Concrete revision: the scissor return

Suppose a strong extension is followed by both legs snapping through one another before the character becomes upright. The failure is in the return path, not necessarily in the accent. Identify a route for the striking leg back into a reachable stance and decide whether the supporting limb remains support, releases, or trades roles. Test the return without the opponent or impact flash. This reveals whether the apparent contact was hiding a difficult transition.

Let the torso recover in a relationship with that return rather than resetting all channels simultaneously. A returning leg may lead the body into a new facing, or the torso may settle first while the leg follows into readiness. Choose one intention and verify the silhouette from the gameplay view. Do not add multiple little settling bounces to suggest weight; they can recreate the owner's complaint about twitchy footwork.

## Failure matrix for kick direction

| Observable problem | Direction question | Controlled revision |
| --- | --- | --- |
| High leg reads like a detached prop | Does the torso participate in a clear action? | Compare one coherent torso relationship without raising the leg further |
| Support seems to skate | Which point is meant to stay on which surface? | Track the declared witness and revise only its unexplained drift |
| Return passes through the body | Is there a viable route back to stance? | Redesign the return arc before changing the impact pose |
| Spin loses the target | Where should facing become readable again? | Add a purposeful orientation destination, not continuous head tracking |
| Landing feels switched on | How does motion resolve into the next permitted action? | Compare a supported recovery that preserves existing locomotion |

Use “unobservable” when effects, cropping, or skipped frames hide the relevant point. A confident verdict from an occluded foot is worse than a clear request for a better review view. The matrix helps Claude choose the next comparison; it cannot certify biomechanics from a contact sheet.

## Make the return safe for the existing game

Here, safe return means a visually coherent transition that does not require unapproved gameplay behavior. It is not a claim about real-world exercise safety. Preview interruption into the approved Loco190 locomotion and allowed action states. Keep target reaction separate from attacker animation. A source kick launching its opponent does not authorize SMASH ordinary kicks to launch, stun, anchor, or knock down targets. Control denial remains G-only.

## Direct instruction to Claude

“Inspect the linked Hwoarang and Janxt sheets. State what each reveals and what it hides. Classify my kick's support intention, nominate a contact witness where appropriate, and show the worst three silhouette or return failures. Propose one change to the body relationship and one change to the return path. Keep R6 limbs rigid and preserve approved movement ownership. Do not confuse root travel with foot sliding. Supply fixed-camera, effect-free comparisons and label any native-runtime or temporal judgment that remains untested.”

Accept a kick when its chosen intention, direction, and return are legible in the available evidence. Do not claim that a more extreme angle is automatically better. The desired improvement is a coherent action that survives its return to play.

## Sources and evidence

- [Animation Tips and Tricks: body-first blocking discussion](https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html) — Original animator text read in preceding Production Lab work and reused.
- [Inspection and source receipts](Records/source-receipts.json) — distinguishes reused sheet inspections from the three newly inspected Roblox sheets.

## Related

- [Timing critique](01%20Direct%20intentional%20anime%20timing%20without%20excusing%20twitch.md)
- [Punch vocabulary](02%20Give%20compact%20R6%20punch%20combinations%20a%20clear%20vocabulary.md)
- [Comparison criteria](04%20Compare%20combat%20references%20without%20false%20quality%20scores.md)
- [Corrected Hwoarang support study](../Anime%20and%20Fighting%20Games/01%20Hwoarang%20-%20kick%20support%20and%20readable%20recovery.md)
- [Janxt rigid-looking kick study](../Roblox%20Combat/01%20Janxt%20-%20staged%20counters%20and%20a%20rigid-limb%20kick.md)
- [Rigid-leg construction lab](../Production%20Lab/02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md)
- [R6 contact reachability](../../Animation%20Research/09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)
- [Actual joint contract](../../Animation%20Research/01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Animation Direction index](INDEX.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
