---
title: Rig provenance before animation comparison
date: 2026-10-24
tags: [smash, professional-library, animation, r6, rigging]
type: applied-study
implementation: false
---

# Rig provenance before animation comparison

Evidence context: [Reddit R6 authoring discussion](https://www.reddit.com/r/robloxgamedev/comments/1c4f5sx/r6_animating_problem/) (community anecdote text; no independent reproduction); [Reddit reported animation fix](https://www.reddit.com/r/RobloxDevelopers/comments/1uldnue/animation_bug/) (community anecdote text; no independent reproduction); [Roblox AnimationPriority documentation](https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/engine/enums/AnimationPriority.yaml) (primary technical text). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

Two animations cannot be compared fairly if their rigs differ in ways the review ignores. Root conventions, joint names, proportions, attachment offsets, and imported transforms can change the visible result before timing is considered. A rig provenance sheet establishes what the clip was authored against and what is actually being played. This is a separate problem from judging whether the pose itself is appealing.

Record the rig source, R6 or other structure, root convention, joint inventory, scale, and any custom accessories. Note which parts are rigid and which are deliberately deforming. In SMASH, do not invent knees or elbows to imitate a reference that uses a different skeleton. A stylized pose must be translated through the actual rig's available controls. The absence of a joint is a design constraint, not a reason to claim an unsupported import feature.

Use a neutral calibration pose and a small asymmetric test pose. Symmetry can hide mirrored axes or swapped joints. A raised left arm, turned torso, and offset prop make orientation errors easier to identify. Compare authored preview, exported artifact, and runtime result separately. If the preview matches but runtime differs, inspect playback and integration before reauthoring the pose. If both differ from the reference, investigate rig interpretation and staging.

For a Wolverine claw attack, check the hand-to-claw relationship before judging the arc. A small attachment offset can make a good arm pose appear to miss or penetrate the target. Record the prop transform relative to its intended parent and inspect both sides of the action. Avoid correcting the entire body to compensate for a wrongly aligned prop. The provenance sheet should expose which object owns the mismatch.

Preserve a known accepted calibration result. When the rig or export path changes, rerun the small comparison before a long cutscene. This is cheaper than discovering after forty seconds of animation that the root was interpreted differently. Keep current BZ1 locomotion and unchanged fliers out of scope unless the task explicitly requires their compatibility to be checked. A new authored action does not authorize replacing the movement baseline.

Pass when the comparison names the same rig assumptions or explicitly accounts for their differences. Fail when an R15 tutorial result is presented as proof of an R6 workflow, when root identity is guessed from appearance, or when a one-line forum fix replaces inspection. Community reports are useful prompts for checking provenance; they are not a universal diagnosis.

**Prompt:** Create a rig provenance sheet and asymmetric calibration test. Separate authoring, export, and playback observations. Identify whether the failure belongs to pose design, rig interpretation, prop alignment, or runtime integration before editing the animation.

Related:
- [[05 Per-joint priority experiments]]
- [[07 Root trajectory and body pose agreement]]
- [[08 Props and negative-space readability]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
