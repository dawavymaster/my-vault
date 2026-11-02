---
title: Audit the actual R6 joint contract before migration
date: 2026-10-17
tags: [animation, r6, compatibility, engine-contracts]
status: researched-production-guidance
implementation: false
---

# Audit the actual R6 joint contract before migration

## Evidence and the question

Can an animation repair safely use the newest avatar architecture without changing the game’s classic R6 assumptions? The answer requires inspecting the particular character, its creation path, and its dependencies. This study proposes an audit; it does not report an inspected live character or a completed migration.

Homeomorph’s January 26, 2026 [AJU release announcement](https://devforum.roblox.com/t/avatar-joint-upgrade-for-physically-simulated-character-movement-is-now-live/4298561) explicitly excludes R6 from automatic conversion and distinguishes spawned characters from existing saved models. The May 27 [Phase 2 update](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414) supersedes earlier procedural attachment-writing advice. Both original posts were read through their public JSON endpoints on October 17. Their future rollout targets are dated plans, not proof of the current experience configuration.

The current [AnimationConstraint reference](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint) describes legacy `C0`, `C1`, `Part0`, and `Part1` as read-only compatibility aliases. This differs from older announcements that described those fields as unavailable. The current [Motor6D reference](https://create.roblox.com/docs/reference/engine/classes/Motor6D) still describes the automatic upgrade specifically in relation to R15. Read the current class contract before transforming historical advice into code.

## Build a compatibility specimen

Proposed production protocol: capture a structural report from a disposable copy of each supported character creation path. Include the player’s normal spawn, a respawn, a selected roster character, any cinematic duplicate, and an existing NPC. These are separate specimens even if they look identical. A template saved months ago can carry a different joint hierarchy from a newly generated avatar. Record the model path, rig type, relevant instance classes, joint endpoints, rest transforms, and the location of each Animator.

Do not conclude that a character is classic R6 merely because it has block-shaped limbs. Conversely, finding an AnimationConstraint somewhere in a character does not establish that every body joint uses the new architecture. A weapon mechanism or decorative object may have its own constraints. Classify actual animation chains by function: body, accessory, equipment, camera fixture, and effect anchor. That classification prevents a broad search-and-replace from changing an unrelated mechanism.

Keep the report small enough to compare. A useful joint row contains a semantic role, class, parent path, endpoint identities, and whether game code writes it. A separate dependency row names each consumer: animation loader, look controller, weapon attachment, hitbox attachment, cinematic controller, or ragdoll logic. Unknown consumers remain an explicit gap. Counting joints alone cannot reveal who depends on their old paths.

## Decide what must remain stable

The repair objective is better motion on the approved rig. A platform migration is a different change with different regression risks. For SMASH Universe, preserve approved Loco190 locomotion, character selection behavior, and existing effect attachments while researching a particular attack. Do not rebuild the body simply to satisfy an imported rig’s expectations. Instead, first determine whether the source animation can be authored against the current body contract.

Create a compatibility table with four outcomes: usable unchanged, usable through a narrowly defined adapter, requires a separate experimental rig, or unsupported pending evidence. For example, a helper that only reads a joint’s endpoints might be adaptable across architectures. A helper that mutates rest offsets every frame is a deeper ownership problem. A script that hardcodes elbow and wrist paths is structurally inappropriate for a rigid six-joint body even if those names exist in the tutorial.

Treat semantic role resolution as a checked process. Searching recursively by name can find the wrong duplicate attachment in equipment or a preview model. A resolver should confirm ancestry, intended class, unique match, and endpoint relationship. If those checks fail, return a clear diagnostic rather than selecting the first result. This is a proposed engineering policy, not a claim that one particular lookup API guarantees semantic correctness.

## Make migration experiments reversible

If an isolated migration experiment becomes authorized, preserve an untouched specimen and a machine-readable before/after structure report. Change one body chain first. Run a neutral pose, an asymmetric shoulder gesture, a torso turn, and a prop contact before trying an elaborate ultimate. A visually complicated sequence obscures the earliest mismatch. Compare equivalent camera views and the same animation version on both specimens.

Document what the experiment actually changed. Was the animation clip unchanged while the rig changed? Were both changed at once? Did a new import alter part names, pivot offsets, scale, or accessory attachment placement? If several variables changed together, the result cannot isolate the cause of improvement. A successful screenshot does not establish continuous playback compatibility or remote-client behavior.

Do not interpret physics-capable joints as permission to add control denial. G remains the only action authorized to stun, knock down, anchor, drag, or otherwise deny the opponent control. A non-G cinematic must not gain a ragdoll or forced restraint merely because a new joint system makes that easier to implement. Visual research and runtime authority are separate review concerns.

## Claude production directive

Before proposing any joint migration, provide the actual rig inventory, the smallest failing animation case, and a dependency map. State whether the recommendation is a documented API fact, a dated announcement, an author report, or an untested project proposal. Reject instructions such as “upgrade everything to fix jitter” or “replace all Motor6Ds because they are old.” Age does not establish the cause of an animation defect.

Acceptance means the compatibility report accounts for every affected chain, preserves unrelated approved behavior, and exposes unresolved cases. It does not mean the game has become future-proof. Record engine and tool versions when the experiment is eventually performed, because the documentation and rollout state can evolve independently. This note authorizes no live migration and certifies no animation quality.

## Related

- [Procedural composition and skipped evaluation](02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md)
- [Retargeting compatibility](08%20Retarget%20the%20performance%20without%20inventing%20R6%20joints.md)
- [Replication specimens](03%20Prove%20animation%20replication%20with%20three%20observers.md)
- [Classic R6 foundations](../../R6%20Production/Mechanics/01%20Classic%20R6%20is%20a%20rigid%20silhouette%20system.md)
- [Rest-pose compatibility](../../Development%20Studies/Animation%20and%20rigging/Rest-pose%20axes%20as%20a%20rig%20compatibility%20contract.md)
- [Reference-first acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
