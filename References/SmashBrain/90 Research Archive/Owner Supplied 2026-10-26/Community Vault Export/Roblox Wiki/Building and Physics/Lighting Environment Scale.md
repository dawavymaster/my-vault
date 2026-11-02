> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Lighting Environment Scale

> [!success] Checked 2026-10-22
> Source: [Lighting](https://create.roblox.com/docs/reference/engine/classes/Lighting). Both scales default to `0` and both save. The page publishes no numeric range for either one.

`EnvironmentDiffuseScale` is ambient light taken from the environment. `EnvironmentSpecularScale` is specular light taken from the environment. Exposure, brightness, and the ambient hues stay on [[Lighting Exposure]].

- `EnvironmentDiffuseScale` defaults to `0`. It is similar to `Ambient` and `OutdoorAmbient`, but it is dynamic and can change with the sky and the time of day. When it is increased, the page recommends decreasing `Ambient` and `OutdoorAmbient`. It is a float, it can load, and it saves. The page publishes no range.
- `EnvironmentSpecularScale` defaults to `0`. It makes smooth objects reflect the environment, and the page says that is especially important for metal. It is a float, it can load, and it saves. The page publishes no range.

## Links
[[Lighting Exposure]] · [[Sky Object and Skyboxes]] · [[SurfaceAppearance and PBR]] · [[Global Lighting]] · [[Lighting Technologies]] · [[Atmosphere Object]] · [[Lighting Service]] · [[Building and Physics]] · [[Roblox Wiki]]
