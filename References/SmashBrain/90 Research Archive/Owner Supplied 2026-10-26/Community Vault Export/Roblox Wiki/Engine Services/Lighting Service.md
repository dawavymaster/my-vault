> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Service

The Lighting service controls global lighting: time of day, sun, ambient color, the lighting technology and post-processing effects.

- Time: `ClockTime` (0-24), `GeographicLatitude`, `SetMinutesAfterMidnight`.
- Look: `Brightness`, `Ambient`, `OutdoorAmbient`, `ExposureCompensation`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `GlobalShadows`.
- ~~`Technology`: Voxel, ShadowMap or Future (see [[Lighting Technologies]]).~~ `Technology` is Deprecated. Since Unified Lighting (full release 23 Jul 2025) use `LightingStyle` (Realistic / Soft) + `PrioritizeLightingQuality`; neither is scriptable. Future = Realistic + quality on, ShadowMap = Soft + on, Voxel = Soft + off (checked 2026-10, source: https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512).
- Effects as children: `Atmosphere`, `Sky`, `BloomEffect`, `ColorCorrectionEffect`, `SunRaysEffect`, `DepthOfFieldEffect`, `BlurEffect`.
- Change it on the client for per-player moods (zones, menus); server changes replicate to all.
- Tween `ClockTime` with TweenService for day/night cycles.

```lua
local Lighting = game:GetService("Lighting")
Lighting.ClockTime = 14
Lighting.Atmosphere.Density = 0.3
```

## Links
[[Engine Services]] - [[Lighting Technologies]] - Lighting - TweenService - Workspace - SoundService - [[Roblox Wiki]]
