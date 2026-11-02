---
title: Build an R6 punch from support through recovery
date: 2026-10-17
tags: [r6, combat-animation, punch, contact, production-lab]
status: researched-production-guidance
evidence: primary-text-and-existing-vault
implementation: false
native_tested: false
media_viewed_for_this_note: false
scope: isolated-original-exercise
---

# Build an R6 punch from support through recovery
## Evidence and the production question

How can a rigid R6 arm deliver a convincing punch without an elbow, wrist, or detailed hand? Treat the strike as a coordinated change in the whole silhouette, with a deliberate contact event and a legible recovery. This note proposes an authoring exercise. No punch animation, gameplay clip, or native engine test was produced or viewed for this exercise.

Wayne Gilbert's [written body-mechanics explanation](https://www.animationmentor.com/blog/animation-tips-tricks-what-makes-or-breaks-a-good-body-mechanics-shot/) emphasizes consistent forces and breakdowns that explain how and why a body moves between poses. The application here is original: make the support, directional commitment, and recovery of an R6 strike visible through its available rigid segments. Human examples in that article do not supply extra joints to this rig.

## Establish the specimen before posing

Work in an isolated authoring specimen that uses the real destination proportions and hierarchy. Record the actual shoulder, hip, neck, and root relationships, including local axes and rest transforms. A Blender control rig can provide convenient handles, but its extra controls must not be confused with exported articulation. Classic R6 does not gain an elbow because an authoring handle has that label. Inspect the destination joint contract before choosing any channel.

Choose one uncomplicated strike first. State whether it is a straight forward commitment, a sweeping whole-arm blow, or an upward attack. The names describe an intended visual path rather than a promise of anatomically detailed technique. Identify the visible striking end of the rigid arm and mark a diagnostic witness there. Mark the target's intended contact region independently. A witness is a review aid, not a new gameplay hitbox.

Write the existing move duration, permitted player movement, and authoritative hit timing beside the specimen. If these facts are unknown, label the exercise as an offline proposal. Do not invent a hit window, anchor the character, or change travel distance merely to make the pose look grounded. Approved Loco190 locomotion, Theme089/Inked Steel UI, and the G-only opponent control-denial rule remain protected.

## Give every phase a physical job

Create a short phase ledger: entry, preparation, travel toward contact, contact presentation, follow-through, and recovery. The preparation tells the viewer which side will act and where the force will go. Travel makes the direction legible. The contact presentation locates the meeting of attacker and target. Follow-through shows that the attack had commitment. Recovery returns the body to a usable state. A phase can be brief, but it should have a reason to exist.

For each phase, state which foot is supporting, whether support is transferring, and whether a visible slide is intentional. Do not label every interval planted. A planted witness means a selected point on the bottom of the rigid leg should remain near its intended support location for that interval. It does not mean the entire leg can simultaneously rotate around every corner without movement. When a pivot is intended, name the pivot region and let the remaining sole change position coherently.

Now draw the body's commitment independently from the striking arm. A torso turn can reveal the attacking side, while the opposite arm preserves a recognizable guard silhouette. The head can keep attention on the target without copying every torso change. These are optional staging choices to compare, not a universal sequence of body parts. A heavy character may benefit from a broader transfer than a compact fighter. Relevant character references must justify that choice before it becomes a character claim.

## Build a small set of meaningful poses

Start with the entry silhouette and the contact silhouette. Put the target in the actual gameplay relationship, rather than moving it to wherever the arm happens to end. Check the rigid arm's reach from the real shoulder. If reaching the target requires stretching a limb, passing the arm through the torso, or shifting the whole character beyond permitted travel, redesign the staging. Reachability failure is not a problem to hide with a flash.

Add a preparation pose that creates directional contrast without making the attacker unrecognizable. A whole-arm drawback, changed torso attitude, and asymmetric shoulder line may communicate what a detailed rig would express with an elbow bend. Keep the action readable when rendered as a flat silhouette. At gameplay distance, a tiny shoulder change hidden behind the torso may contribute almost nothing even if it looks sophisticated in the editor.

Add one or more breakdowns only where they explain a path or resolve an overlap. Watch the striking witness in both side and three-quarter views. Its projected path should agree with the intended strike direction, while its depth path should avoid accidental body penetration. A mathematically smooth curve can still describe the wrong attack. Conversely, a deliberately large spacing change can be appropriate when the major poses and timing make its purpose clear.

Design recovery before polishing the strike. The rigid arm needs a deliberate exit from the target region, and the body needs a believable route back toward the approved entry state. Do not reverse the entire attack automatically. An exact reversal can suggest that force simply rewinds, and it can make the return as visually emphatic as the hit. Compare an economical recovery that preserves readiness with a larger recovery that communicates effort.

## Use controlled timing variants

Keep the same approved total duration and contact event while testing two or three spacing arrangements. One proposed variant can spend more of the available preparation interval establishing the pose before a concentrated travel phase. Another can begin moving earlier and reserve more change near contact. A third can simplify the follow-through. These are controlled experiments; none is declared superior without playback at the real viewing distance.

Avoid adding tiny alternating keys to suggest energy. First inspect the arm witness, torso direction, and support witness over the problematic interval. If they reverse without an intended action, remove or redesign the cause. Do not simply smooth all channels, because that may erase the contrast that made the strike readable. Preserve deliberate holds and accents while correcting unexplained direction changes.

Evaluate the strike without particles, trails, sound, camera shake, or target recoil first. Then add presentation layers one at a time and compare the perceived contact event with the actual body relationship. A non-mesh trail should clarify the arm path, not imply a reach the body never achieves. A flash may emphasize the event, but it should not be the only evidence that attacker and target occupy compatible positions.

## Test misses and handovers

Create an offline miss preview using the same attacker animation and an absent or displaced target. The action should still show intention and commitment. If it only reads when the victim shakes violently, the attacker performance needs more work. Do not add ordinary-move stun or forced knockdown to compensate. Only the protected G behavior may deny opponent control under the current project rules.

Check entry from representative approved locomotion phases and return into those same states when implementation is later authorized. Preserve the locomotion assets. The new attack's channel ownership and blend must cooperate with them. A perfect stationary preview does not prove a moving transition, and a longer blend does not automatically eliminate foot sliding. If runtime testing is unavailable, leave these cases explicitly untested.

## Claude construction and review prompt

“Read the current vault rules and relevant reference receipts. Inspect the destination R6 hierarchy and state which channels are available. Build an isolated punch study with a support ledger, a visible arm-end witness, a target contact region, and meaningful entry, preparation, contact, follow-through, and recovery poses. Preserve authorized movement and hit timing. Compare at least two timing arrangements without changing their total duration. Show normal-speed and slowed reviews from the gameplay view and an orthogonal diagnostic view. Identify the first unsupported support change, unreachable contact, silhouette loss, or unexplained reversal. Repair the largest defect, then repeat the same review. Do not add elbows, wrists, limb stretch, new opponent control denial, or camera noise to conceal a failure. Report proposals, rendered observations, and native tests separately.”

Acceptance requires a readable intention, plausible contact, deliberate recovery, and an explicit support story. It does not require photographic human biomechanics from a rigid character. If a stylized pose intentionally violates a physical expectation, identify the departure and demonstrate that it improves the intended read without breaking the game's actual constraints. “Perfect” and “anime quality” are not substitutes for the review evidence.

## Related

- [Rigid-leg kick construction](02%20Design%20rigid-leg%20R6%20kicks%20without%20imaginary%20knees.md)
- [Rhythm and combination design](03%20Compose%20anime%20fight%20rhythm%20without%20jitter.md)
- [Evidence-based quality audit](04%20Audit%20R6%20combat%20animation%20with%20reproducible%20evidence.md)
- [Actual R6 joint contract](../../Animation%20Research/01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Contact reachability](../../Animation%20Research/09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)
- [Joint ownership during combat](../../Animation%20Research/04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Prior combo staging foundation](../../../../03%20VFX/R6%20Production/Direction%20and%20VFX/R6%20combo%20contact%20and%20recovery%20staging.md)
- [Reference-first acceptance](../../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
