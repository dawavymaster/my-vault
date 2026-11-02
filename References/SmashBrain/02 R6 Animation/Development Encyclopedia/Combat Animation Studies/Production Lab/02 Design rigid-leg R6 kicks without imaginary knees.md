---
title: Design rigid-leg R6 kicks without imaginary knees
date: 2026-10-17
tags: [r6, combat-animation, kick, support, production-lab]
status: researched-production-guidance
evidence: primary-text-and-existing-vault
implementation: false
native_tested: false
media_viewed_for_this_note: false
scope: isolated-original-exercise
---

# Design rigid-leg R6 kicks without imaginary knees
## Evidence and the adaptation problem

A classic R6 leg is a rigid segment. A convincing kick must communicate a preparation, a directional leg action, a support relationship, and a recovery using the rig that actually exists. It cannot depend on a knee chamber, ankle articulation, or toe roll that the destination body does not possess. The following exercises are original production proposals, not observations of a completed R6 kick or a tested animation asset.

In his [body-first blocking tip](https://newsletters.animationmentor.com/newsletter/0606/feature_geek.html), Shawn Kelly credits Glen McIntosh with temporarily hiding legs while establishing the body's motion. Used carefully, this can expose a weak body performance. For R6, restore the legs immediately for reachability and support checks; the technique does not excuse impossible limb placement. No embedded media was viewed for this note.

## Establish the support and target contract

Begin with the real rig, not a generic human diagram. Record each leg's dimensions, hip transform, visible bottom face, and relationship to the torso and root. Inspect any authoring controls separately from the exported joint hierarchy. A control named knee does not prove the destination can bend there. The torso is also rigid; do not describe a chain of animated lumbar joints unless the inspected custom rig actually contains one.

Choose the intended target region before maximizing the leg's angle. Ask whether the rigid leg can reach that region while the other leg maintains a credible support relationship. There may be no exact solution at the chosen character spacing. The correct response is to revise the original proposed pose or staging within authorized movement, or report the conflict. Do not solve it by silently lengthening the leg, moving the victim, or changing the player's travel system.

Mark a review witness near the visible striking end of the attacking leg. Mark a separate support witness on the other leg. These are not gameplay collision definitions. During the exercise, show their paths against a simple ground reference. State which intervals are supported, transferring, intentionally sliding, or airborne. A jump kick is a different support story from a standing kick and should be planned as such, not introduced accidentally when the root rises to escape a collision.

## Translate the intention into available shapes

For a forward-directed kick proposal, compare a compact torso preparation with a clearer backward torso attitude while the rigid attacking leg changes its orientation. Neither is a literal human knee chamber. Select the version that communicates the attack without making the head and torso disappear behind the leg from the gameplay camera. The leg should point toward a meaningful target region rather than merely rotating to a visually dramatic extreme.

For a lateral sweep proposal, plan the arc of the rigid leg and the torso's facing relationship together. A wide leg arc can become unreadable when it passes behind the body or directly toward the camera. Compare alternate body orientations, maintaining the same gameplay intent. The camera should not be responsible for inventing a coherent path that is absent in the body motion.

For a side-directed strike proposal, examine the silhouette of the supporting leg and torso as carefully as the attacking leg. A long horizontal leg can look weightless if the rest of the body remains in an unrelated idle pose. A small, purposeful shift in the body's attitude may communicate commitment better than a large root displacement. These are artistic hypotheses to render and compare, not universal solutions for every character.

Use a small diagnostic set of poses: preparation, release from support, largest directional commitment, recovery clearance, and replant. Add breakdowns where the path or support transfer requires explanation. Avoid filling the timeline with arbitrary keys before these major relationships work. More keys can make a bad support story harder to identify without making it more convincing.

## Make pivoting and footwork explicit

A rotating rigid support leg cannot keep every point of its sole fixed on the floor. Choose the intended contact region and permit the remaining geometry to move consistently with that pivot. Do not label a visible pivot as a planted full-sole lock. If the intended motion requires contact that the rigid geometry cannot maintain, simplify the body turn, change the original exercise's support interval, or acknowledge the stylization.

On stationary ground, watch the support witness in world space while also checking the whole silhouette. For a translating or rotating support, measure the witness in that support's local rigid frame; correct world-space travel with the platform is not foot sliding. A numerically quiet witness can coexist with an ugly pose if the body is twisted into an implausible arrangement. Conversely, small intentional movement of a support point can be visually acceptable when it belongs to a clear transfer. The ledger exists to explain motion, not to award a pass for a single low number. See the [offline support-trace checks](../Roblox%20Combat/Code%20Lab/INDEX.md) for a synthetic example; those checks do not certify visual quality.

Inspect clearance through the entire sweep. A kick may look clean at preparation and impact but pass through the planted leg between them. Check the lower leg corners, the torso, and the ground plane. Diagnose whether the problem is path design, interpolation, or a mismatch between the authoring and destination pivots. Do not simply raise the entire character until the intersection disappears; that changes support and can create a more serious floating problem.

## Give retraction its own design

The attacking leg needs to leave the target region and return to a usable stance. For an R6 body, the available return path may be visually different from a detailed humanoid's bent-leg recovery. Compare a direct rigid-leg return with a deliberately routed arc that clears the support leg. Choose a path because it preserves readability and support, not because the curve editor makes it easy to mirror the outward motion.

Plan the replant as an event. Specify where the bottom of the rigid leg first becomes a support candidate, how body motion settles relative to that point, and when the move releases its authored channels. Do not keep sliding the same foot after labeling it replanted. If the character is allowed to continue moving, review the handover into approved locomotion instead of demanding an artificial stationary finish.

Keep the attack's mechanical timing separate from these proposed visual choices. Animation work does not authorize new stun, launch, knockdown, or anchoring behavior. Only G may impose the protected opponent control-denial behavior. Preserve the approved locomotion set and UI. An offline motion study can expose a design tension, but it cannot silently settle that tension by changing the live game.

## Run three bounded exercises

First, pose a stationary rigid-leg strike with a fixed diagnostic camera and no effects. Review contact reach and support before introducing dramatic timing. Second, preserve those major poses while trying two spacing arrangements within the same duration. Look for a clearer preparation-to-release contrast without adding unexplained reversals. Third, run the motion as a miss preview and as a proposed transition into the approved moving state. The third exercise remains untested until it is actually run in the relevant system.

For each exercise, capture a normal-speed view, a slowed review, and a side or three-quarter view that exposes depth. Record the phase of the first failure. “The footwork is weird” should become a concrete observation such as “the support witness moves outward during the interval labeled planted” or “the return path crosses the supporting leg.” Use real measured values only when a tool or manual measurement supplied them; do not invent a slip threshold after looking at the result.

## Claude construction and review prompt

“Inspect the actual R6 leg and torso hierarchy. Build an isolated kick study using only available rigid-segment channels. Choose a target region and document reachability before animation. Provide a support ledger, attacking-leg witness, support witness, and explicit replant event. Compare two pose adaptations for the same intent and two timing arrangements for the selected poses. Check ground clearance, self-intersection, gameplay silhouette, miss behavior, and recovery into the protected locomotion. Do not create knee, ankle, toe, or spine channels that are absent from the destination rig. Do not hide failures with camera cuts, target recoil, root drift, or particles. Report every untested integration case and identify the next concrete repair.”

Accept a kick when its purpose, direction, support, contact, and recovery can be explained from the animation itself. A stylized rigid-body adaptation can be convincing without reproducing every human anatomical detail. It fails when its missing articulation is concealed through unexplained teleporting, uncontrolled foot sliding, or invented rig capabilities.

## Related

- [Punch support construction](01%20Build%20an%20R6%20punch%20from%20support%20through%20recovery.md)
- [Fight rhythm and transitions](03%20Compose%20anime%20fight%20rhythm%20without%20jitter.md)
- [Quality audit](04%20Audit%20R6%20combat%20animation%20with%20reproducible%20evidence.md)
- [Reachability before IK](../../Animation%20Research/09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md)
- [Retarget intent into R6](../../Animation%20Research/08%20Retarget%20the%20performance%20without%20inventing%20R6%20joints.md)
- [Control rig versus export skeleton](../../Animation%20Research/05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md)
- [Prior fighting-step diagnostics](../../../R6%20Production/Mechanics/05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md)
- [Support ledger foundation](../../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)

<!-- current-owner-precedence -->
Current owner precedence (2026-10-17): all visual effects use spatial non-mesh carriers except Green Lantern constructs. Solid physical props, weapons, costume pieces and sets remain meshes. The owner R6 standard intentionally permits upper-leg overlap into the torso for a tucked crouch and requires whole-body kicks; rigid legs still have no anatomical knee. Its numbers are project requirements, not universal biomechanics. Always record authoring FPS when converting frame counts. Research does not authorize changes to movement authority or live controls. [Owner standard](../../../Development%20Studies/Animation%20and%20rigging/R6%20crouches%20and%20kicks%20owner%20standard.md)
<!-- /current-owner-precedence -->
