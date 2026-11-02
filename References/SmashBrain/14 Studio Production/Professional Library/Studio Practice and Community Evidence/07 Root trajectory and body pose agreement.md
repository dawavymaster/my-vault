---
title: Root trajectory and body pose agreement
date: 2026-10-24
tags: [smash, professional-library, animation, root-motion, physics]
type: applied-study
implementation: false
---

# Root trajectory and body pose agreement

Evidence context: [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text); [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

An action's body pose and its path through the world must tell the same story. A powerful push can look weak if the root drifts before contact. A convincing planted pose can look weightless if the whole character slides underneath it. This study proposes an agreement check between authored performance and intended displacement. It does not prescribe a particular root-motion implementation or claim that one is already used by SMASH.

Draw the root path independently of the limb poses. Mark the intended support changes, direction of travel, and moments when movement is constrained by contact or recovery. Then compare the body pose against those milestones. The root should not be inferred only from the camera, because camera movement can conceal or exaggerate travel. Include a stable side or overhead diagnostic view when implementation review is authorized.

For a hypothetical Hulk shove, identify when the body gathers, when force is directed, and when balance is recovered. A chest-forward pose before any support change may be an intentional exaggeration, but the feet and root must still provide a readable explanation. On R6, use torso tilt, leg orientation, silhouette, and timing rather than inventing joints that the rig does not have. The aim is convincing intent within the rig, not anatomical imitation at any cost.

Keep displacement ownership explicit. If animation, a movement controller, and a scripted cinematic all influence the root, the resulting path may not match any one source. Inspect actual ownership rather than assuming the animation asset controls everything. A correction to the root can improve one camera angle while breaking target alignment or collision. The agreement sheet should therefore link the path to contact, target spacing, and exit state.

Test three contexts: the intended setup, a modest initial-distance variation, and a failed or interrupted start. The latter reveals whether the system relies on a perfect authored arrangement. If a move cannot safely start from a certain geometry, define rejection or adaptation rather than forcing the character through the obstacle. Current gameplay rules and the approved locomotion baseline remain constraints. This note is a review specification, not permission to alter gravity or movement values.

Pass when pose, displacement, contact, and recovery support one coherent action in the selected cases. Fail when the camera is the only reason foot sliding is hidden, when a prop drives the actor accidentally, or when root correction creates an unexplained teleport. Record untested contexts honestly. A strong root path is an artistic and systems agreement, not merely a smooth curve.

**Prompt:** Separate root trajectory from body posing. Identify support and contact milestones, inspect all displacement owners, and compare normal and interrupted starts. Diagnose whether the mismatch comes from staging, authored pose, or runtime movement before changing the whole take.

Related:
- [[04 Rig provenance before animation comparison]]
- [[24 Vertical combat and falling expectations]]
- [[12 Camera collision and composition bailout]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
