> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, skill-hub]
---
# Skill - Cameras

Camera scripting: cutscenes, shoulder cams, shakes.

## Key ideas
- CameraService wraps common modes (first person, over-shoulder, cinematic).
- Set CameraType = Scriptable for cutscenes, restore to Custom after.
- Humanoid.CameraOffset for simple over-shoulder.
- Camera code always runs in a LocalScript (`workspace.CurrentCamera`); bind updates with `RunService:BindToRenderStep` at `Enum.RenderPriority.Camera.Value + 1`.

## Sources
- Repo - CameraService
- Repo - cc humanoidless character controller

## Related skills
- [[Skill - Player Movement and Character Controllers]]
- [[Skill - Animation]]

## In my existing vault
- Current Camera
- Camera Type
- Camera Subject
- Humanoid CameraOffset

Back to Second Brain Home
