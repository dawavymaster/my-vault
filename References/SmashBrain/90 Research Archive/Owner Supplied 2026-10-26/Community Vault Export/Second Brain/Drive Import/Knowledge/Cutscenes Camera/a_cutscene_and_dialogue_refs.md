> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-cutscenes-camera
source: "Google Drive folder 'aihivemind' (brain/cutscenes_camera), imported 2026-10-23, scrubbed"
---
# Cutscene Mood, Dialogue Boxes and Hit-Stop
Skills: [[skill_cutscenes_camera]] (+ [[skill_ui_gui]], [[skill_horror_design]])
Source: `visual-refs/animation-refs/CutScene.mp4`, `cutscenes/05-*`, `cutscenes/10-impact-hit-stop`, `cutscenes/17-*`
- Cinematic cutscene ref: dark corridor, single overhead strip lights, tight over-the-shoulder close-up on a blocky armed character, slow push/pan. Darkness + one key light = mood.
- Camera: CameraType=Scriptable, tween CFrame between parts placed as shots, FieldOfView 40-55 for close-ups, 1.5-3s per shot.
- Over-the-shoulder dialogue: camera behind listener's shoulder, speaker framed at 1/3.
- Visual novel dialogue box: bottom panel (~25% height) with rounded corners, name tag pill top-left (pink/red), text body, side buttons (skip, auto, log, settings).
- Typewriter text: reveal MaxVisibleGraphemes over time (~30-40 chars/s), click to finish/advance.
- Box style options: dark translucent, pastel solid, or cloud/bubble shape — match game tone.
- Impact hit-stop: freeze anims 0.05-0.1s (AnimationTrack:AdjustSpeed(0)), white flash or impact frame, camera shake, then resume.
- Add letterbox bars (two black Frames top/bottom) during cutscenes to signal "watch, no control".
- HSP: intro cutscene = ranger station at night, flicker light, slow push toward forest edge, short text box from ranger radio.
Related: [[horror_lighting_moods]] · [[a_combat_animation_juice]] · [[horror_ui_style]]
Linked from: [[a_combat_vfx_pack_catalog]] · [[i_camera_settings_scripting]] · [[k_custom_camera_rig]] · [[n_camera_scripting_rules]]
