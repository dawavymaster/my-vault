---
title: Design a per-joint blend matrix for combat
date: 2026-10-17
tags: [animation, blending, combat, r6]
status: researched-production-guidance
implementation: false
---

# Design a per-joint blend matrix for combat

## Evidence and the question

Why does an upper-body attack disturb the feet even when its priority seems correct? Priority is only part of the contract. The authored channels, active track weights, transition phase, and root contribution determine which joints are affected. This study proposes a blend matrix and diagnostic specimen; it does not change approved locomotion.

AllYourBlox’s October 11, 2022 [runtime rollout post](https://devforum.roblox.com/t/new-animation-runtime-rollout-upcoming-property-removal/2018704) retired reliance on the old implicit stacking behavior and announced removal of AnimationWeightedBlendFix. That historical switch is not a modern repair strategy. Current [AnimationPriority documentation](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority) describes descending priority evaluation per joint until accumulated weight reaches one, with same-priority tracks blended proportionally. Current [AnimationTrack documentation](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) distinguishes current weight from target weight during fades. Read these as engine semantics, not a guarantee that any two attractive poses blend attractively.

## Build the joint coverage matrix

Proposed protocol: give each action a row for every classic R6 body joint it intentionally owns. Record whether the channel is absent, intentionally neutral, animated, or procedurally adjusted. An identity key is still authored information; it should not be treated as equivalent to an omitted channel. Inspect the imported animation’s actual coverage instead of assuming the exporter retained only visually moving limbs.

For a standing hand strike, the desired row might own the shoulder and torso during anticipation, keep a limited neck contribution, and leave the hips under approved locomotion when movement is allowed. That is a proposal requiring artistic review, not a universal prescription. A grounded full-body attack may legitimately need different coverage. The matrix exposes that choice before a blanket high-priority track overrides everything.

Add a column for each phase: entry, anticipation, strike, follow-through, recovery, and return. Ownership can change over the action. A torso contribution that is appropriate at impact can become a visible snap when recovery hands the root back to movement. The matrix should identify the pose expected at the handover and which track remains responsible for support.

## Design transitions around compatible states

Blending between two planted-foot poses is not necessarily a planted-foot transition. Their roots may occupy different locations, or their support feet may differ. Compare the source and destination in the same character frame and ask which contact survives the interval. If neither pose is compatible with the other’s support, design a small authored transfer or choose a different entry point. Increasing fade duration can simply lengthen the visible slide.

Use an asymmetric locomotion phase as a stress case. Starting every preview from a symmetrical idle hides the most common gameplay transition problems. Test an attack entered while the left leg is forward, while the right leg is forward, during a turn, and immediately after a stop. These tests preserve the approved locomotion clips; they evaluate how the new action cooperates with them.

Define an explicit policy for movement during the attack. If the move permits player movement, its body pose must tolerate the approved travel system. Do not secretly anchor the character to make the preview look grounded. If an existing authorized move has particular motion constraints, reference those rules rather than inventing new ones in the animation layer. Only G may impose the protected opponent control-denial behavior.

## Measure the blend actually happening

In a diagnostic implementation, capture the active track identities, priorities, current weights, target weights, speeds, and authored joint coverage near the first bad frame. A target weight of zero does not prove a track has already stopped affecting the pose. Likewise, seeing a track in an active-track list does not by itself mean it is the visible cause. Interpret the data against the joint matrix.

Run controlled variants: attack alone; locomotion alone; both with the intended fade; and both with procedural layers disabled. Do not change priority, speed, and fade duration simultaneously. One variable per comparison allows a reviewer to distinguish a coverage problem from a transition timing problem. Keep the same asset revisions and input sequence across variants.

Use an impact-side silhouette view and a normal gameplay view. The silhouette reveals arm and torso ownership; the gameplay view reveals whether the transition reads under practical camera distance. A blend that is mathematically continuous can still weaken the attack by dissolving its strongest pose. Decide which intervals require a crisp authored statement and which can tolerate gradual weight transfer.

## Claude production directive

Before choosing Action4, explain why the proposed priority is necessary and which joints it should dominate. Do not promote every attack to the highest priority, because that makes later interactions harder to reason about. Do not add neutral hip keys as a reflexive export cleanup step. Do not delete approved locomotion channels to hide an attack integration defect. Produce the coverage matrix first.

Acceptance requires the intended channels to dominate only during their intended phases, with stable support and a deliberate return to the baseline. Include one failed combination and the reason it failed in the review record. If an attack cannot cooperate with movement without changing its performance, state that design tension explicitly. The next decision should be an authorized gameplay or animation revision, not an accidental behavior introduced through track priority. No combination has been tested as part of this written research.

## Related

- [Procedural ownership](02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md)
- [Transition scenarios](12%20Test%20interruptions%20as%20animation%20state%20transitions.md)
- [Curve timing](07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md)
- [Contact-aware blend windows](../../Development%20Studies/Animation%20and%20rigging/Blend%20windows%20that%20preserve%20contact%20poses.md)
- [Root and travel separation](../../Development%20Studies/Animation%20and%20rigging/Separating%20body%20motion%20from%20travel%20distance.md)
- [Support planning](../../R6%20Production/Mechanics/02%20Plan%20support%20before%20moving%20the%20root.md)
