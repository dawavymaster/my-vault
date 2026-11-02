---
title: Animation research source review
date: 2026-10-17
tags: [sources, animation, evidence]
status: source-reviewed
implementation: false
---

# Animation research source review

Thirteen distinct topics were directly opened through public DevForum JSON endpoints, with relevant original-author text read and evaluated. This is a content retrieval method, not browser playback. Search-result discovery alone is not counted as an opened topic. No embedded video or linked package was inspected or executed.

| Topic | Original author | Created / updated UTC dates | Evaluation |
|---|---|---|---|
| [[Action Required] Advancing Avatars on Roblox](https://devforum.roblox.com/t/action-required-advancing-avatars-on-roblox/4541689) | yungzrk | 2026-03-27 / 2026-03-27 | Scope optional articulation and attachment hierarchy changes to the relevant advanced R15 rigs; inspect actual destination hierarchy. |
| [Animation Clip Editor Update: Better Authoring & Playback!](https://devforum.roblox.com/t/animation-clip-editor-update-better-authoring-playback/3956668) | NeoShr3dder | 2025-09-24 / 2025-09-24 | Historical editor-evaluation change and interpolation-version distinction; compare current artifact boundaries rather than assuming every mismatch is fixed. |
| [Avatar Joint Upgrade (AJU) Phase 2 Rollout & Updated Migration Recommendations](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414) | Homeomorph | 2026-05-27 / 2026-05-27 | Evaluate procedural Transform scheduling against current RunService and EvaluationThrottled; older statements about unavailable legacy properties differ from current read-only alias documentation. |
| [Avatar Joint Upgrade causes IKControl limbs to become incorrectly restricted by generated BallSocketConstraint limits](https://devforum.roblox.com/t/avatar-joint-upgrade-causes-ikcontrol-limbs-to-become-incorrectly-restricted-by-generated-ballsocketconstraint-limits/4817993) | sstunickss | 2026-08-18 / 2026-08-18 | First-person author reproduction only, not independently reproduced or a general classic R6 diagnosis; no blanket limit removal adopted. |
| [Avatar Joint Upgrade for Physically-Simulated Character Movement is Now Live!](https://devforum.roblox.com/t/avatar-joint-upgrade-for-physically-simulated-character-movement-is-now-live/4298561) | Homeomorph | 2026-01-26 / 2026-02-19 | Compare explicit R15 automatic migration scope and saved-model caveats with current Motor6D and AnimationConstraint references; do not apply automatically to classic R6. |
| [Blender rig exporter/animation importer](https://devforum.roblox.com/t/blender-rig-exporteranimation-importer/34729) | Den_S | 2017-03-30 / 2023-01-31 | Historical exporter-specific metadata and hierarchy requirements; not universal engine requirements or a current package compatibility certificate. |
| [Deprecating LoadAnimation on Humanoid and AnimationController](https://devforum.roblox.com/t/deprecating-loadanimation-on-humanoid-and-animationcontroller/857129) | ContextLost | 2020-11-06 / 2020-11-06 | Animator creation and replication explanation remains relevant; do not adopt unfulfilled future hierarchy plans from the historical post. |
| [[Full Release] Adaptive Animation: Use One Animation Across Any Rig](https://devforum.roblox.com/t/full-release-adaptive-animation-use-one-animation-across-any-rig/4605672) | NeoShr3dder | 2026-04-29 / 2026-04-29 | Compare broad cross-rig support with current HRD R6 subset and narrower custom-character guide; compatibility is distinct from artistic acceptance. |
| [Inverse Kinematics Control Instance for animation is now in Beta!](https://devforum.roblox.com/t/inverse-kinematics-control-instance-for-animation-is-now-in-beta/1999010) | sg3cko | 2022-09-28 / 2022-09-29 | Original author reply 5 confirms R6 applicability; current IKControl contract still requires an actual valid chain and does not invent joints. |
| [New Animation Curve Editor: Fine Grain Control of Animations](https://devforum.roblox.com/t/new-animation-curve-editor-fine-grain-control-of-animations/1770367) | Parraing | 2022-04-27 / 2022-07-13 | Evaluate representation conversion against current editor context; preserve source and compare between-key motion. |
| [New Animation Runtime Rollout - Upcoming Property Removal](https://devforum.roblox.com/t/new-animation-runtime-rollout-upcoming-property-removal/2018704) | AllYourBlox | 2022-10-11 / 2022-10-11 | Treat obsolete blend opt-out as history; use current per-joint AnimationPriority semantics. |
| [New property: Motor6D.Transform](https://devforum.roblox.com/t/new-property-motor6dtransform/46813) | TheGamer101 | 2017-08-03 / 2017-08-03 | Retain Transform composition concept; use current PreSimulation scheduling instead of copying historical Stepped and R15-specific joint paths. |
| [R6 IK + FK Blender Rig | V2.4](https://devforum.roblox.com/t/r6-ik-fk-blender-rig-v24/3586405) | Aeresei | 2025-03-31 / 2026-10-11 | Author-maintained Blender control/export rig contract; no plugin installation or compatibility test; subsection version differences remain a verification task. |

## Current documentation cross-check

Current Roblox class and enum text was retrieved from the official creator-docs repository and compared with the historical statements. Relevant contracts: Motor6D.Transform, AnimationConstraint, RunService, Animator, AnimationTrack, AnimationPriority, IKControl, HumanoidRigDescription, Adaptive Animation, and Animation Editor publication guidance. Exact cited URLs are in the manifest and each study. Treat the source review as documentation evidence, not a tested implementation.

Blender evidence is versioned: the 4.4 developer release notes explain action-slot changes; current official manual text returned by search describes baking; the explicitly labeled 3.2 curve page supports only the stable interpolation distinction. No installed-version compatibility is asserted. Direct current English manual retrieval returned access errors, which is preserved as a limitation.

## Related

- [Animation research index](../INDEX.md)
- [Structured topic receipts](source-review.json)
- [Validation results](validation.json)
- [Manifest](../manifest.json)
