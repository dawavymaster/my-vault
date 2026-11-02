> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-animation
source: "Google Drive folder 'aihivemind' (brain/animation), imported 2026-10-23, scrubbed"
---
# Animation Editor, Curve Editor and IK
Skills: [[skill_animation]] (+ [[skill_avatar_characters]], [[skill_roblox_api]])
Source: `roblox-docs/animation/animation-editor`, `curve-editor`, `inverse-kinematics`, `face-recorder`
- Editor layout: media/playback controls + track list (left), timeline with keyframes (right); `...` menu = Load/Save/Import (From FBX Animation)/Publish.
- Saved animations live in `ServerStorage.RBX_ANIMSAVES.<Rig>`; publish to get an AnimationId.
- Looping toggle in playback bar; scrubber shows time like 0:15 (seconds:frames at 30fps... set fps in Settings).
- Keyframe ops: select across all tracks or one track; copy/paste/delete; Animation Events add named markers (`GetMarkerReachedSignal`) for footstep sounds/hit frames.
- Curve Editor (button in track list): edit per-channel curves; Euler angle curves vs Quaternion; drag tangent handles for ease in/out instead of adding keys.
- IK: in Explorer add `IKControl` under Humanoid: ChainRoot (LeftUpperArm), EndEffector (LeftHand), Target (an Attachment), Type Transform/Position, Weight 0-1.
- Put the Target Attachment in HumanoidRootPart (or a world object), move it at runtime to aim hands/feet (grab ledges, point flashlight).
- Joint constraints fix unnatural IK bends: set primary axis + cone limits for elbow/wrist so pose stays natural.
- Face Recorder: webcam drives FaceControls on dynamic heads (Face Capture tab).
Related: [[e_animation_graph_nodes]] · [[e_blender_fbx_export_roblox]] · [[lesson_blender_blocky_character]]
Used in: [[lesson_ellipsoid_hair]]
Linked from: [[i_scripting_animations_defaults]] · [[k_tween_procedural_effects]] · [[m_ik_solvers_ikcontrol]] · [[n_animation_audio_gotchas]]
