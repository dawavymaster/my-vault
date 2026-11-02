> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Animation Graph Editor Nodes and State Machines
Skills: [[skill_animation]] (+ [[skill_player_movement]], [[skill_scripting_luau]])
Source: `roblox-docs/animation/graph-editor`, `graph-editor-state-machine`, `graph-editor-expressions`
- Graph = nodes wired into `Graph Output` (Pose). Clip node: AnimationId, PlayMode Loop/Once, Speed, Reverse, Trim start/end.
- Blend1D: Position param picks between inputs A(0)..B(1) - idle/walk/run by speed. Blend2D: X/Y Cartesian for strafing.
- Add (Base + Additive weight) layers e.g. breathing on top; Over overrides with weight; Subtract removes; Mask limits to body parts (upper body wave while running), Invert flips.
- Speed node scales playback; OneShot plays a clip on Trigger (Cancel, Interruptible, Blend Mode Over, transition in/out).
- Select / Priority Select pick one input by Selection value; Sequence / Random Sequence chain clips (LoopCount 0 = infinite, Seed -1 = random).
- Parameters pane: declare MaxSpeed, MovementSpeed etc.; wire params into node inputs; set from script.
- Expression node: Luau-like math e.g. `math.clamp(Speed,0,1)`, `Speed*0.5`, `if Speed > 0 then 1 else 0`.
- State Machine: (Entry) -> Locomotion -> Fall/Land; (Any) state for interrupts; transitions have Length (0.1-0.2s), Curve Linear, Wait For Finished, Priority.
- Preview with the Play button in the graph toolbar before publishing.
Related: [[e_animation_editor_curves_ik]] · [[e_blender_fbx_export_roblox]]
Used in: hsp_config (not imported)
Linked from: [[i_scripting_animations_defaults]] · [[m_procedural_motion_authoring]]
