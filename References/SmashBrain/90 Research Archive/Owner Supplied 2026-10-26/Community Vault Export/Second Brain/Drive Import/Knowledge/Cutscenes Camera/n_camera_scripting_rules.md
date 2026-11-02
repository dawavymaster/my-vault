> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-cutscenes-camera
source: "Google Drive folder 'aihivemind' (brain/cutscenes_camera), imported 2026-10-23, scrubbed"
---
# Camera Scripting Rules
Skills: [[skill_cutscenes_camera]] (+ [[skill_scripting_luau]])
Source: `TabooHarmony/roblox-brain/skills/gameplay/roblox-camera/SKILL.md`
- Camera is client-only (`workspace.CurrentCamera`); server writes are ignored.
- Set `CameraType = Scriptable` before driving CFrame, else default scripts overwrite it each frame. Restore `Custom` after cutscene.
- Update in `RunService.PreRender` (RenderStepped's successor); Heartbeat lags a frame and jitters.
- Smooth follow: `cam.CFrame = cam.CFrame:Lerp(goal, math.min(dt*10, 1))` (frame-rate independent alpha).
- Use `CFrame.lookAt(pos, target)`; `CFrame.new(pos, look)` is legacy. Roll via `CFrame.Angles(0,0,r)`, not SetRoll.
- Mouse picking: `ScreenPointToRay` includes GUI inset, `ViewportPointToRay` doesn't; ray is 1 stud long, scale Direction before Raycast.
- CameraSubject can't be nil. VR true view = `GetRenderCFrame()`.
- HSP horror: Scriptable shake = small random CFrame.Angles offset decaying over ~0.3 s; lower FieldOfView (50-60) for tense chase shots.
Related: [[c_intro_title_and_dialogue]] · [[a_cutscene_and_dialogue_refs]] · [[e_cframe_positioning_patterns]]
