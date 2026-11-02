> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Playing Animations and Replacing Defaults
Skills: [[skill_animation]] (+ [[skill_avatar_characters]], [[skill_scripting_luau]])
Source: `creator-docs/content/en-us/animation/using.md`, `.../animation/events.md`
- Play: Humanoid > `Animator` > `animator:LoadAnimation(animObj)` gives an AnimationTrack; then `track:Play()`. Never use the old Humanoid:LoadAnimation.
- Non-humanoid rigs: add `AnimationController` with child `Animator`, then load the same way.
- Replace defaults: server Script on CharacterAdded, stop playing tracks (`track:Stop(0)`), then set IDs in the `Animate` script.
- Animate paths: run.RunAnim, walk.WalkAnim, jump.JumpAnim, idle.Animation1/Animation2, fall.FallAnim, swim.Swim, swimidle.SwimIdle, climb.ClimbAnim (`.AnimationId = "rbxassetid://ID"`).
- Several anims in one state are picked by `Weight` value: chance = weight / sum (idle weights 5 and 10 = 1/3 and 2/3).
- Events: in Animation Editor enable Show Animation Events, add named markers (optional string parameter), reuse the same name on many frames.
- Detect: `track:GetMarkerReachedSignal("FootStep"):Connect(function(param) ... end)` - footstep sounds, hit frames, VFX spawns.
- Pattern: preload tracks once per character and cache them; don't LoadAnimation every play.
- HSP: slow "scared walk" via walk.WalkAnim; monster footstep sounds from FootStep markers.
Related: [[e_animation_editor_curves_ik]] · [[f_animation_editor_publish]] · [[a_combat_animation_juice]] · [[e_animation_graph_nodes]]
