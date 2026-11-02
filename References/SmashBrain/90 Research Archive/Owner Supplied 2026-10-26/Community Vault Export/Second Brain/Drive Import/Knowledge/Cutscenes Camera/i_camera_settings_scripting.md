> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-cutscenes-camera
source: "Google Drive folder 'aihivemind' (brain/cutscenes_camera), imported 2026-10-23, scrubbed"
---
# Camera Settings and Scripting Basics
Skills: [[skill_cutscenes_camera]] (+ [[skill_player_movement]], [[skill_horror_design]])
Source: `creator-docs/content/en-us/workspace/camera/index.md`, `.../camera/free-camera.md`
- StarterPlayer camera props (no script needed): `CameraMaxZoomDistance`, `CameraMinZoomDistance` (also settable per player in a LocalScript).
- `CameraMode`: Classic (3rd person, zoomable) or LockFirstPerson (own body hidden except Tools). Horror FPS: LockFirstPerson.
- `DevCameraOcclusionMode`: Zoom (pulls in when walls with Transparency < 0.25 block) or Invisicam (fades blockers with Transparency < 0.75).
- Movement modes (DevComputer/DevTouchCameraMovementMode): UserChoice, Classic, Follow, Orbital (no pitch), CameraToggle (PC only, RMB free-look).
- Each client has its own camera: `workspace.CurrentCamera`; script it only from LocalScripts.
- Cutscene: set `CameraType = Enum.CameraType.Scriptable`, then drive `CFrame` (tween it); restore `Custom` after.
- `FieldOfView` 1-120, default 70. Lower FOV = zoom/tension, higher = speed feel.
- With Scriptable cam, update `Focus` every frame; detail/LOD streams around the focus point.
- Freecam: Left Shift+P in playtest or live (owner/editors only); hides UI; good for trailer and thumbnail shots.
Related: [[a_cutscene_and_dialogue_refs]] · [[c_intro_title_and_dialogue]] · [[e_cframe_positioning_patterns]] · [[g_character_controller_abilities]]
