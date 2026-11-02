> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Bright Simulator Lighting Settings"
tags: [source/tiktok, lesson/video, type/technique, art-assets, topic-lighting-atmosphere]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7672857524277693729
date: 2026-08-11
duration_seconds: 32
views: 103800
likes: 6069
comments: 162
shares: 744
saves: 4736
video_id: "7672857524277693729"
quality: keep
quality_score: 10.1
stale_risk: false
api_checked: 2026-10-24
---

# Bright Simulator Lighting Settings

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7672857524277693729) · 2026-08-11 · 0:32

**Stats (as reported by TikTok):** 103,800 views · 6,069 likes · 162 comments · 744 shares · 4,736 saves

**Original caption:** My roblox studio lighting settings for new devs! 💡 #robloxdev #robloxstudio #robloxstudiotutorial

![[flayodev-7672857524277693729-frame_01_002s.jpg|240]]

## Summary

His exact recipe for the bright, saturated "simulator" look. **Sky:** search the Toolbox for "obby sky" and use the one by *Saturday* (the version without the scrims). **Lighting:** Ambient `130,130,130` · Brightness `3` · ColorShift_Bottom `0,0,0` · ColorShift_Top `221,213,68` · EnvironmentDiffuseScale `0.807` · EnvironmentSpecularScale `0.303` · GlobalShadows on · LightingStyle **Soft**. **Atmosphere:** Density `0.269`, Offset `0`. **ColorCorrection:** Brightness `0.1`, Contrast `0.5`, Saturation `0.5`, TintColor `221,210,255`. **SunRays (optional):** Intensity `0.25`, Spread `0.2`.

## Key points

- The look comes from high saturation and contrast plus a cool lavender tint, balanced by a warm yellow `ColorShift_Top` on sun-facing surfaces. Expect cartoony and punchy, not realistic.
- Contrast 0.5 and Saturation 0.5 are strong. If your textures are already bright, start around 0.2-0.3 and raise from there.
- `LightingStyle = Soft` gives the flatter, softer shadows that suit simulators and obbies.
- Always check UI and skin tones on a phone after heavy color correction. Post-processing also tints the 3D world under your UI.

## API check and corrections (Creator Docs, 2026-10-24)

- All names match the current `Lighting` class: `Ambient`, `Brightness`, `ColorShift_Top`, `ColorShift_Bottom`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `GlobalShadows`, `LightingStyle` (Realistic or Soft).
- `LightingStyle` (with `PrioritizeLightingQuality`) replaces the deprecated `Lighting.Technology` property. Older tutorials that say "set Technology to Future" are out of date.
- `Atmosphere` (Density, Offset, plus Color, Decay, Glare, Haze), `ColorCorrectionEffect` (Brightness, Contrast, Saturation, TintColor) and `SunRaysEffect` (Intensity, Spread) are children of Lighting. The values above are all in valid ranges.
- His Explorer also shows extra effects (a blur and a "WORLDFX" folder) that he doesn't explain. They aren't part of this recipe.

## Example (original, written for this vault)

```lua
-- Command Bar (edit mode): apply the recipe to the open place
local Lighting = game:GetService("Lighting")
Lighting.Ambient = Color3.fromRGB(130, 130, 130)
Lighting.Brightness = 3
Lighting.ColorShift_Top = Color3.fromRGB(221, 213, 68)
Lighting.ColorShift_Bottom = Color3.new(0, 0, 0)
Lighting.EnvironmentDiffuseScale = 0.807
Lighting.EnvironmentSpecularScale = 0.303
Lighting.GlobalShadows = true
Lighting.LightingStyle = Enum.LightingStyle.Soft

local function get(class: string)
	return Lighting:FindFirstChildOfClass(class) or Instance.new(class, Lighting)
end
local atmo = get("Atmosphere")
atmo.Density, atmo.Offset = 0.269, 0
local cc = get("ColorCorrectionEffect")
cc.Brightness, cc.Contrast, cc.Saturation = 0.1, 0.5, 0.5
cc.TintColor = Color3.fromRGB(221, 210, 255)
```
The sky still comes from the Toolbox.

## Keyframes

**0:02** · Result in game
![[flayodev-7672857524277693729-frame_01_002s.jpg]]

**0:06** · Toolbox "obby sky" results
![[flayodev-7672857524277693729-frame_02_006s.jpg]]

**0:11** · Sky applied
![[flayodev-7672857524277693729-frame_03_011s.jpg]]

**0:16** · Lighting properties
![[flayodev-7672857524277693729-frame_04_016s.jpg]]

**0:20** · Atmosphere properties
![[flayodev-7672857524277693729-frame_05_020s.jpg]]

**0:25** · ColorCorrection properties
![[flayodev-7672857524277693729-frame_06_025s.jpg]]

**0:29** · SunRays properties
![[flayodev-7672857524277693729-frame_07_029s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** Art - Lighting and Post-Processing · Lighting Service · i_lighting_service_props · Atmosphere Object · Post-Processing Effects · n_lighting_safe_value_ranges · skill_lighting_atmosphere · Extras - Lighting Atmosphere · [[TikTok - whyitsjohnny - 3 Plugins - Resurface, Easy Textures and a Lighting Preset Plugin]]

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- Values were read from the Properties panel in the keyframes and the transcript. The package cover image was corrupted, so the first keyframe stands in for it.
- Import filter: substantive: 5 dev terms (atmosphere, lighting, obby, server, toolbox), 8 step cues, 105 transcript words
