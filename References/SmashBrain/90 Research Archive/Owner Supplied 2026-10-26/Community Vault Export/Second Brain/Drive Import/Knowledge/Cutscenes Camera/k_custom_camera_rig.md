> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-cutscenes-camera
source: "Google Drive folder 'aihivemind' (brain/cutscenes_camera), imported 2026-10-23, scrubbed"
---
# Custom Camera Rig + Shake
Skills: [[skill_cutscenes_camera]] (+ [[skill_player_movement]], [[skill_horror_design]])
Source: `LugicalDev/CameraService/CameraService.lua, README.md; ve1yn/EasyMath/Modules/Tween.lua (CameraShake)`
- Custom cam: `camera.CameraType = Scriptable`, update CFrame every render step; switch back to `Custom` + MouseBehavior Default to restore Roblox camera.
- View presets in a table (first person, third person, shoulder/shift-lock, custom) with offset, smoothness, zoom, FOV; `SetCameraView(name)` swaps them.
- Smoothness: lerp toward target each frame `cf = cf:Lerp(goal, 1 - smooth^dt)`-style damping instead of snapping.
- Mouse lock: `UserInputService.MouseBehavior = LockCenter` for shift-lock/FPS; `LockCurrentPosition` while right mouse held.
- Collision: raycast from focus to desired cam pos (exclude character) and pull camera in to hit point.
- Extras: tilt (roll) on strafe, small wobble while walking, vertical angle clamp (~80 deg), FOV tween for sprint.
- Shake with noise not random: `offset = (math.noise(t*rough, 0, 0) - 0.5) * 2 * mag * strength` per axis + small rotation; strength ramps in (fadeIn 0.1) and out (fadeOut 0.2).
- Apply shake on top of base CFrame and restore base at the end; don't accumulate.
- HSP: low-magnitude slow shake (mag 0.2, rough 3) for dread, sharp short shake for monster hit.
Related: [[k_tween_procedural_effects]] · [[k_sprint_stamina_head_look]] · [[a_cutscene_and_dialogue_refs]]
