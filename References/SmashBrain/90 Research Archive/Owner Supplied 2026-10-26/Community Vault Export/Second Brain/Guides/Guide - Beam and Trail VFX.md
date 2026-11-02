> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Beam and Trail VFX

**Use this for:** lasers, lightning, ropes, tractor beams and glowing paths (**Beam**), and sword swings, dash streaks and bullet tracers (**Trail**). Both are cheap and need two **Attachments**.

## Beam: steps
1. Add two `Attachment`s (e.g. gun tip and target) and a `Beam`. Set `Attachment0` and `Attachment1`.
2. Look: `Texture` (an image asset), `Color` (`ColorSequence`), `Transparency` (`NumberSequence`, 0 = solid, 1 = invisible), `Width0` / `Width1`, `LightEmission` (1 = glowy additive), `Brightness`.
3. Shape: `CurveSize0` / `CurveSize1` bend it (Bezier); `Segments` = smoothness of the curve.
4. Movement: `TextureSpeed` scrolls the texture; `TextureMode` (`Wrap`, `Static`, `Stretch`) with `TextureLength` controls repeat.
5. `FaceCamera = true` so a flat beam never looks paper-thin from the side.

## Trail: steps
1. Add two `Attachment`s **inside the moving part** (e.g. sword base and blade tip) and a `Trail`. The gap between them = trail width.
2. `Lifetime` = how long each segment stays (shorter = snappier). `WidthScale` (`NumberSequence`) tapers it.
3. `MinLength` stops tiny segments when barely moving; `MaxLength` caps total length.
4. `Enabled = false` stops new segments; `Trail:Clear()` wipes existing ones (use it before re-enabling so you don't get a streak from the old position, e.g. after a teleport).

## Code (laser zap + sword swing trail)
```lua
local Debris = game:GetService("Debris")
local Workspace = game:GetService("Workspace")

-- Brief beam between two world points, then auto-cleaned.
local function zap(fromPos: Vector3, toPos: Vector3)
	local a0 = Instance.new("Attachment")
	a0.WorldPosition = fromPos
	a0.Parent = Workspace.Terrain
	local a1 = Instance.new("Attachment")
	a1.WorldPosition = toPos
	a1.Parent = Workspace.Terrain

	local beam = Instance.new("Beam")
	beam.Attachment0, beam.Attachment1 = a0, a1
	beam.Width0, beam.Width1 = 0.4, 0.1
	beam.FaceCamera = true
	beam.LightEmission = 1
	beam.Color = ColorSequence.new(Color3.fromRGB(255, 90, 90))
	beam.Transparency = NumberSequence.new(0, 0.6)
	beam.Parent = a0

	Debris:AddItem(a0, 0.15)
	Debris:AddItem(a1, 0.15)
end

-- In a Tool: Handle has Attachment0/Attachment1 + a Trail set up in Studio.
local tool = script.Parent
local trail = tool:WaitForChild("Handle"):WaitForChild("Trail")
trail.Enabled = false

tool.Activated:Connect(function()
	trail:Clear()
	trail.Enabled = true
	task.delay(0.35, function() trail.Enabled = false end)
end)
```
Call `zap` with the hit position from [[Guide - Raycasting and Projectiles]].

## Gotchas
- Nothing shows: an attachment is missing, both attachments are in the same spot, or `Transparency` is 1. A Trail also needs the part to **move**.
- A Beam is flat; without `FaceCamera` it disappears when viewed edge-on.
- Attachments parented to `Workspace.Terrain` are a handy "world space" holder for one-off effects. Always clean them up (`Debris:AddItem` or `:Destroy()`), or they pile up.
- Play cosmetic effects on **clients** (FireAllClients with the positions) instead of creating them on the server for busy games; it saves replication.
- `LightEmission = 1` looks great on dark scenes but washes out in bright daylight; tweak `Brightness`.
- Animate a beam by tweening `Width0`/`Width1` or changing `TextureSpeed` ([[Guide - Tweening UI]] uses the same TweenService).

## Official / source docs
- https://create.roblox.com/docs/effects/beams
- https://create.roblox.com/docs/effects/trails
- https://create.roblox.com/docs/reference/engine/classes/Trail

## Related notes
- [[Guide - Raycasting and Projectiles]]
- [[Guide - Tools and Combat Hitboxes]]
- [[Guide - Tweening UI]]
- Repo - Particle-UI-Module

## Skills
- Skill - VFX and Particles
- Skill - Animation
- Skill - Performance

## In my existing vault
- Beams
- Trails
- Juice and Game Feel

Back to Second Brain Home
