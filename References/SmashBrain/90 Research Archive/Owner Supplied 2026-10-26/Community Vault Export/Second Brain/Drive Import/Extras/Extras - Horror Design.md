> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - extras
  - topic-horror-design
---
# Extras - Horror Design

Added on top of the Drive notes in [[skill_horror_design]]: fixes I checked against create.roblox.com/docs, gaps I filled, and an original example.

## Fixes, checks and gaps
- **Gap filled:** fear comes from *anticipation*. Use sound first (distant steps, a door), then a glimpse, then the scare. Space big scares out (a common rule is one big scare per few minutes), with quiet beats in between.
- **Gap filled:** keep darkness readable. Use `Lighting.Ambient` near black, but give the player a light source (a flashlight SpotLight) and have important paths glow faintly.
- **Safety:** Roblox content maturity labels apply. Gore and strong horror need the right Maturity & Compliance answers.

## Original Luau example
```lua
-- LocalScript: simple flashlight
local light = Instance.new("SpotLight")
light.Range, light.Angle, light.Brightness, light.Shadows = 45, 50, 3, true
light.Parent = game.Players.LocalPlayer.Character:WaitForChild("Head")
```

## Links
Drive hub: [[skill_horror_design]] · Second Brain: Skill - Game Design · Skill - Map Building · Second Brain Home · Index: [[Drive Import Home]]
