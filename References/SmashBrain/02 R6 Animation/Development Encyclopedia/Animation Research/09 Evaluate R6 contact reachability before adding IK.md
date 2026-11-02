---
title: Evaluate R6 contact reachability before adding IK
date: 2026-10-17
tags: [animation, r6, ik, footwork, contact]
status: researched-production-guidance
implementation: false
---

# Evaluate R6 contact reachability before adding IK

## Evidence and the question

Would IK fix strange R6 footwork, or merely hide an impossible contact plan? The useful first question is which points the actual rigid chain can reach while preserving the intended pose. This study designs a reachability review. It does not claim that IK is absent from all R6 workflows or that a tested solver configuration exists in this project.

In the September 28, 2022 [IKControl announcement](https://devforum.roblox.com/t/inverse-kinematics-control-instance-for-animation-is-now-in-beta/1999010), author sg3cko explicitly confirmed R6 support in reply 5. The current [IKControl API](https://create.roblox.com/docs/reference/engine/classes/IKControl) defines the affected chain, allows an attachment as an end-effector witness, and warns that zero Weight is not the same as disabling the control. It also describes SmoothTime and priority between controls. These capabilities do not create missing physical joints.

sstunickss’s August 18, 2026 [AJU/IK report](https://devforum.roblox.com/t/avatar-joint-upgrade-causes-ikcontrol-limbs-to-become-incorrectly-restricted-by-generated-ballsocketconstraint-limits/4817993) describes a reproduction where generated limits changed reach. It is an original author report, not a reproduced result here or proof that the same issue affects classic R6. Its blanket workaround is not adopted.

## Define the contact witness

Original protocol: choose a visible surface point that expresses the contact. The center of a rigid leg is not its sole. The center of an arm is not its striking end or prop grip. A witness can be an attachment or an analytically defined point, provided its relation to the geometry is recorded. The review should compare that point with the intended support or target.

For a standing foot, define whether the intended contact is a full sole, an edge, or a brief passing touch. A rigid rectangular leg cannot simultaneously conform its entire sole to arbitrary uneven terrain while preserving every torso orientation. The contact plan must tolerate that limitation. A small visual compromise might be acceptable at gameplay distance; a deep intersection or obvious floating support is not automatically acceptable because a solver found a mathematical pose.

Classify each contact interval as supported, transferring, airborne, sliding intentionally, or released. The solver should not keep chasing a planted target after the animator has intentionally released that foot. Conversely, a raycast that jitters between nearby surfaces should not repeatedly redefine a planted witness. Lock the contact’s intended support identity for the interval, with a deliberate policy for losing that support.

## Test reachable regions and conflicts

In a disposable rig specimen, vary the target through a small grid around the expected contact. Observe which positions can be reached without undesirable torso movement, rigid-limb intersection, or unacceptable rotation. Record the actual chain affected. Do not include the whole character root by habit merely to make every target reachable; that can solve the point while destroying the performance.

Then add the other essential contact. A single hand reaching a prop can look good until the second rigid arm is asked to reach another grip. A foot contact can look stable until both legs are constrained on different heights. Treat competing targets as a design problem. Establish which contact has priority, how the lesser contact may relax, and when the animation must release one support.

Test slope and moving-support cases separately. A world-fixed target on a moving platform will make the limb lag behind the platform. A support-relative target preserves the intended relationship only while that support remains valid. If the platform disappears or streams out, the behavior needs a fallback. None of these cases should be “fixed” by anchoring the player or silently freezing movement.

## Diagnose smoothing and limits independently

A slow approach to a target may come from smoothing, unreachable geometry, constraints, or a conflicting authored pose. Test those causes one at a time. Compare the raw target with the visual end-effector path. A target that changes discontinuously cannot be made into a sound contact plan merely by increasing smoothing. That can create lag and a soft sliding appearance instead of a convincing plant.

If a migrated or custom rig has constraints, inspect their intended limits before changing them. Limits may represent a deliberate physical or artistic restriction. Disable only in an isolated diagnostic comparison if authorized, preserve the baseline, and report what changed. A forum author’s successful workaround is a hypothesis to evaluate, not permission to remove every limit from production characters.

For anime-style action, allow authored control to dominate where the pose communicates force. Environmental correction should have a defined influence envelope. The exact balance depends on the move; a grounded stance may need stronger support correction, while an airborne flourish may need none. Review normal-speed playback to ensure the correction does not dissolve a deliberate snap into hesitant motion.

## Claude production directive and acceptance

Claude should provide a contact ledger, actual chain inventory, reachable-region observations, and a fallback policy before promising automatic foot placement. Negative prompt: do not refer to nonexistent R6 knees or ankles; do not say all R6 IK is impossible; do not treat Weight zero as a guaranteed off switch; do not move the root to satisfy a cosmetic target without considering approved locomotion.

Acceptance requires the intended witness to remain plausible through supported intervals, release deliberately, and recover cleanly after target loss. Include side views and moving-support tests if those scenarios exist. Only G may impose opponent control denial, and this contact research cannot add it elsewhere. No reachability, slope, or IK configuration was executed during this written pass; all production tests described here remain proposed.

## Related

- [Retargeting performance](08%20Retarget%20the%20performance%20without%20inventing%20R6%20joints.md)
- [Joint audit](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md)
- [Blend contact conflicts](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md)
- [Support ledger](../../Development%20Studies/Animation%20and%20rigging/A%20contact%20ledger%20for%20changing%20support.md)
- [Fighting pivots and stops](../../R6%20Production/Mechanics/05%20Fighting%20steps%20pivots%20and%20stops%20need%20contact%20intent.md)
- [Surface-relative effect frames](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Engine%20and%20Lifecycle/02%20Surface%20effects%20need%20contact%20frames%20and%20missing-hit%20policies.md)
