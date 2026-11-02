---
title: Lighting preset as data and audit script
tags: [roblox, lighting, luau, audit, preset, tooling, research, track-n]
date: 2026-10-25
---
# Lighting preset as data and audit script

## Purpose
Store each map's lighting recipe (notes 62 to 68) as plain data, and give future sessions a **read-only** Command Bar script that dumps the current lighting state. Reviews can then compare actual values against the recipe instead of guessing from screenshots.

## Mechanism (own words)
- **Plain data.** Lighting, Atmosphere, Sky, Clouds and post-effect properties are ordinary instance properties. A table keyed by instance and property name describes a preset completely, except LightingStyle and PrioritizeLightingQuality, which only Studio can change ([37](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md)).
- **Applying without fighting.** The Batcave brief's claim/release protocol has the applier:
  - save old values only for the properties it changes;
  - restore on exit only the properties still at its values.
  That lets multiple zone appliers coexist ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).
- **Where effects live.** Post-effects only work when parented to Lighting or the camera. Clouds only render under Terrain.

## Application to Smash Universe
**1. Preset data shape (proposal; a ModuleScript per map or one shared module):**

```lua
-- ReplicatedStorage.SpiderCombat.LightingPresets (proposal, not installed)
return {
	Metropolis = {
		Lighting = {
			ClockTime = 14.8, GeographicLatitude = 35, Brightness = 3,
			Ambient = Color3.fromRGB(88, 86, 82), OutdoorAmbient = Color3.fromRGB(138, 146, 160),
			ColorShift_Top = Color3.fromRGB(255, 240, 215), ColorShift_Bottom = Color3.fromRGB(0, 0, 0),
			EnvironmentDiffuseScale = 0.5, EnvironmentSpecularScale = 0.7,
			ExposureCompensation = 0, ShadowSoftness = 0.2,
		},
		Atmosphere = {
			Density = 0.28, Offset = 0.25, Haze = 1.2, Glare = 0.3,
			Color = Color3.fromRGB(205, 220, 235), Decay = Color3.fromRGB(255, 225, 190),
		},
		Bloom = { Intensity = 0.25, Size = 18, Threshold = 1.6 },
		ColorCorrection = { Brightness = 0, Contrast = 0.05, Saturation = 0.05, TintColor = Color3.fromRGB(255, 252, 248) },
		SunRays = { Enabled = true, Intensity = 0.06, Spread = 0.6 },
		Clouds = { Enabled = true, Cover = 0.45, Density = 0.25 },
		GlobalWind = Vector3.new(6, 0, 2),
	},
	-- Gotham, Kahndaq, Watchtower ... from notes 63-66
}
```

**2. Read-only audit (Command Bar, Edit mode or Play client view):**

```lua
-- Prints current lighting state. Changes nothing.
local Lighting = game:GetService("Lighting")
local function fmt(v)
	if typeof(v) == "Color3" then
		return string.format("(%d, %d, %d)", math.round(v.R * 255), math.round(v.G * 255), math.round(v.B * 255))
	elseif typeof(v) == "Vector3" then
		return string.format("(%.1f, %.1f, %.1f)", v.X, v.Y, v.Z)
	end
	return tostring(v)
end
local function dump(inst, props)
	for _, p in props do
		local ok, v = pcall(function() return inst[p] end)
		print(inst:GetFullName() .. "." .. p .. " = " .. (ok and fmt(v) or "<unreadable>"))
	end
end
dump(Lighting, {"LightingStyle", "PrioritizeLightingQuality", "ClockTime", "GeographicLatitude",
	"Brightness", "Ambient", "OutdoorAmbient", "ColorShift_Top", "ColorShift_Bottom",
	"EnvironmentDiffuseScale", "EnvironmentSpecularScale", "ExposureCompensation",
	"ShadowSoftness", "GlobalShadows"})
for _, c in Lighting:GetChildren() do
	if c:IsA("Atmosphere") then
		dump(c, {"Density", "Offset", "Haze", "Glare", "Color", "Decay"})
	elseif c:IsA("BloomEffect") then
		dump(c, {"Enabled", "Intensity", "Size", "Threshold"})
	elseif c:IsA("ColorCorrectionEffect") then
		dump(c, {"Enabled", "Brightness", "Contrast", "Saturation", "TintColor"})
	elseif c:IsA("SunRaysEffect") then
		dump(c, {"Enabled", "Intensity", "Spread"})
	elseif c:IsA("DepthOfFieldEffect") then
		dump(c, {"Enabled", "FocusDistance", "InFocusRadius", "NearIntensity", "FarIntensity"})
	elseif c:IsA("ColorGradingEffect") then
		dump(c, {"Enabled", "TonemapperPreset"})
	elseif c:IsA("Sky") then
		dump(c, {"CelestialBodiesShown", "SunAngularSize", "MoonAngularSize", "StarCount", "SkyboxOrientation"})
	end
end
for _, c in workspace.Terrain:GetChildren() do
	if c:IsA("Clouds") then dump(c, {"Enabled", "Cover", "Density", "Color"}) end
end
dump(workspace, {"GlobalWind"})
-- Shadowed local lights count (budget check, note 45/56)
local shadowed, total = 0, 0
for _, d in workspace:GetDescendants() do
	if d:IsA("Light") then
		total += 1
		if d.Shadows and d.Enabled then shadowed += 1 end
	end
end
print(("Local lights: %d total, %d enabled with Shadows"):format(total, shadowed))
```

**3. Use:**
- Run the audit once in the lobby and once inside each map zone during a Play test (client view). Paste the output into the map note.
- Compare it against the recipe table and record the differences.
- The applier itself (claim/release, zone test) is code work that needs owner approval and backups (`ServerStorage.UltimateBackups/<Name>_preNNN`).

## Failure checklist
- [ ] The audit script edited to write values (it must stay read-only).
- [ ] Presets stored only in prose, not data.
- [ ] Two appliers using different preset sources.
- [ ] Audit run only in Edit mode, which misses client overrides.
- [ ] LightingStyle expected to change from data (it can't).

## Sources (what was read)
- Roblox docs: [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting), [Atmosphere](https://create.roblox.com/docs/reference/engine/classes/Atmosphere), [BloomEffect](https://create.roblox.com/docs/reference/engine/classes/BloomEffect), [ColorCorrectionEffect](https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect), [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect), [DepthOfFieldEffect](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect), [Sky](https://create.roblox.com/docs/reference/engine/classes/Sky), [Clouds](https://create.roblox.com/docs/reference/engine/classes/Clouds) (property names), [Dynamic clouds](https://create.roblox.com/docs/environment/clouds) (Terrain parenting), [Post-processing effects](https://create.roblox.com/docs/environment/post-processing-effects) (parenting).
- Vault: [Batcave lighting brief section 3.5](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) (claim/release), [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) (backups).

## Evidence limits
- The audit script hasn't been executed. It uses standard API names; run it once and fix any errors.
- `typeof` and `Light` class names are standard Luau and Roblox API but weren't re-verified in this session.

## Next exercise
Run the audit script in a Play test (client) in the lobby, Metropolis and Gotham. Paste the outputs into the respective map notes, dated.

Related: [50 Per-map lighting zones](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md) · [62 Recipe Metropolis](62%20Recipe%20Metropolis%20sunny%20deco%20plaza.md) · [70 Map review checklist](70%20Map%20review%20checklist.md) · [INDEX](INDEX.md)
