> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Technologies

> [!warning] Checked 2026-10-22
> The current [global lighting](https://create.roblox.com/docs/environment/lighting) guide documents `LightingStyle` (Realistic or Soft). It does not describe `Lighting.Technology`. This note still records Voxel, ShadowMap, and Future. [[Global Lighting]] records the style properties. Confirm in Studio which property the place is using. Do not treat either note as the only switch.

`Lighting.Technology` is the older place-wide rendering enum: Voxel, ShadowMap, or Future. It is marked Deprecated on the Lighting class page. Unified Lighting (full release 23 Jul 2025) maps Future to `LightingStyle` Realistic + `PrioritizeLightingQuality` on, ShadowMap to Soft + on, Voxel to Soft + off (checked 2026-10, source: https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512).

- **Voxel:** cheapest. Light is computed on a coarse 4-stud grid; soft blobby shadows. Legacy and Compatibility now map to it.
- **ShadowMap:** sharp sun shadows from the sky. Local lights do not cast precise shadows.
- **Future:** this older description says per-pixel lighting, so PointLights, SpotLights, and SurfaceLights cast shadows and specular highlights. The [Light](https://create.roblox.com/docs/reference/engine/classes/Light) class page says `Shadows` true projects shadows and does not name a technology. The current lighting guide attributes advanced shadows to `LightingStyle`, not to `Technology`.
- **Fallback:** low-end devices can drop to simpler lighting. Test on phones.
- **Related properties that the current guide does document:** `Brightness`, `ClockTime`, `Ambient`, `OutdoorAmbient`, `EnvironmentDiffuseScale`, `EnvironmentSpecularScale`, `ExposureCompensation`, `GlobalShadows`, `ShadowSoftness`. See [[Global Lighting]].

## Links
[[Building and Physics]] · [[Global Lighting]] · [[Light Objects PointLight SpotLight SurfaceLight]] · [[Atmosphere Object]] · [[Sky Object and Skyboxes]] · [[Post-Processing Effects]] · [[SurfaceAppearance and PBR]] · Lighting · [[Roblox Wiki]]
