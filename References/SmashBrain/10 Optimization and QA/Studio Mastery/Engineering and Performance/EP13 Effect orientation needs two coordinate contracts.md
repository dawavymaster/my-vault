---
title: "Effect orientation needs two coordinate contracts"
date: 2026-10-25
tags: [smashbrain, engineering, nonmesh-vfx, orientation, conformance]
review_state: primary-source-reading-and-original-synthesis
runtime_tested: false
---

# Effect orientation needs two coordinate contracts

## Evidence and question

A Forge user report says an effect changed orientation after scripting. That is a useful reproduction lead, not proof that Forge or the script is defective. The current campaign frontier records that the attached video was not inspected. Primary evidence establishes two independent mechanisms: Attachment has local and world transforms, while ParticleOrientation controls how rendered particles face the camera or their velocity. Sources: [Attachment](https://create.roblox.com/docs/reference/engine/classes/Attachment), [ParticleOrientation](https://create.roblox.com/docs/reference/engine/enums/ParticleOrientation), official creator-docs descriptions read 2026-10-25.

## Original production contract

Write an emission-space contract and a rendered-facing contract separately. The first states where the effect originates, which parent frame it follows, and what direction particles initially travel. The second states whether a visible particle turns toward the current camera, stays world-upright, or aligns with velocity. Rotating the attachment does not imply that a camera-facing texture will display the same apparent rotation from every viewpoint. A correct emitter transform can therefore coexist with a visually unexpected particle.

Use an asymmetric marker when diagnosing orientation. A plain circular flash cannot reveal a half-turn, and a symmetric ring can conceal mirrored or reversed placement. Choose a temporary diagnostic texture or coordinate sketch with a clear tip, left/right distinction and identifiable top. This is a proposed fixture, not an asset downloaded or installed in this session. Keep the eventual production effect within the nonmesh rule; the diagnostic marker is not permission to introduce mesh energy geometry.

For a parent pose P and local attachment pose L, the world pose is P composed with L. Reparenting while preserving world pose requires deriving the new local pose from the new parent and the desired world pose. Applying the old local numbers under a rotated parent generally changes the world result. The offline witness demonstrates this rigid-transform principle with asymmetric coordinates; it does not exercise Forge's export route or Roblox rendering.

## Four-case experiment

In a later authorized disposable destination, compare identity parent, quarter-turned parent, reversed parent and moving parent. Keep the same local attachment offset and record the expected world origin and axes before emitting. Inspect front, side and elevated cameras. Then vary only ParticleOrientation. If world origin remains correct while the rendered card rotates differently, investigate facing rather than applying an arbitrary corrective quarter-turn to the entire effect.

Next compare the authored and exported copies. Record attachment ancestry, local transform, emission direction, speed sign, spread and rendered-facing mode. A changed parent or lost property is a different defect from an intentional camera-facing mode. Preserve both copies so the earliest divergent stage can be identified. Do not use the output of an already-initialized runtime cache as a substitute for the original authoring asset.

For a moving character, decide whether living particles should follow the emitter or leave a trail in the world. [ParticleEmitter.LockedToPart](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#LockedToPart) distinguishes that behavior. A burst stuck to a rotating wrist can look as though its export axis is wrong when the actual disagreement is lifetime-space ownership. State the intended behavior for anticipation, contact and aftermath individually; a move may legitimately use different contracts for those phases.

## Acceptance and failure signatures

Failures include correct appearance at identity but wrong appearance after parent rotation, doubled world translation after reparenting, and a card that changes apparent direction with the camera despite an expected world-locked look. Acceptance requires the expected world pose and intended rendered-facing behavior in every named fixture, not one flattering preview. Compare actual motion because a still does not establish how the effect follows a rotating limb.

No plugin defect was reproduced here. The strongest completed evidence is primary API reading plus an independent mathematical witness of parent/local composition. Actual Forge authoring, export, runtime properties and continuous viewing remain separate future checks. Preserve the current R6 rig and approved locomotion while collecting that evidence.

## Claude task prompt

“Before correcting effect orientation, state its parent/local/world transform and rendered-facing mode. Use an asymmetric marker and identity, quarter-turn, reverse and moving-parent cases. Compare authored and exported properties. Fix the first demonstrated divergence; do not blame Forge or add an arbitrary rotation from a community report alone.”

Related: [Beam endpoint axes](EP14%20Beam%20endpoint%20axes%20and%20trail%20history.md), [Depth and occlusion](EP15%20Depth%20cues%20without%20false%20occlusion%20claims.md), [Camera transform witness](EP18%20Camera%20world%20transforms%20and%20parent%20motion.md), [Index](INDEX.md)
