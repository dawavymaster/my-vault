> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Procedural Motion Authoring Pipeline
Skills: [[skill_animation]] (+ [[skill_studio_workflow]])
Source: `kaziislam11/roblox-motion-tools (README, docs, studio/*)`
- Inspect the rig first: list Motor6D / AnimationConstraint / Bone joints and topology. R6 has no elbow/knee joints, so it can not bend limbs; use R15 for IK or gait detail.
- Locomotion cycles are built IN PLACE (limb swing + optional torso bob + support phases). Forward travel comes from Humanoid movement, never from root motion in the clip.
- Gait from phases: each limb gets phase offset (left leg 0, right leg 0.5, arms opposite legs); swing angle = amp * sin(2pi*(t/period + phase)). Walk/run/sneak differ in amp, period, torso lean.
- Fix loop seams: first and last key must match exactly; check velocity across the seam, not only pose.
- Use layers: base locomotion + additive layer (breathing, flashlight shake) + override layer (upper-body action). Keep revisions immutable so you can compare A/B on the same rig.
- Markers (KeyframeMarker) on foot contacts drive footstep sounds: `track:GetMarkerReachedSignal("Footstep")`.
- Save result as KeyframeSequence in the place for review, then publish via Animation Editor to get an asset id. Keep test rigs in ServerStorage, not Workspace.
- Always review on the real rig in gameplay; metrics (residuals, loop checks) do not prove it looks good.
- Pattern: secondary motion = spring-damped lag on child joints (tail, antenna, backpack strap) computed per frame from parent velocity.
Related: [[m_ik_solvers_ikcontrol]] · [[f_animation_editor_publish]] · [[e_animation_graph_nodes]]
