> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sky Object and Skyboxes

A Sky instance parented to Lighting replaces the default sky with a six-sided skybox, plus sun, moon and star settings.

- **Skybox faces:** `SkyboxBk`, `SkyboxDn`, `SkyboxFt`, `SkyboxLf`, `SkyboxRt`, `SkyboxUp` (image ids).
- **Celestial:** `SunAngularSize` defaults to 21 degrees and is clamped to 0–60. `CelestialBodiesShown` false hides the sun, moon, and stars. `SkyboxOrientation` is degrees and rotates around Y first. Checked 2026-10-22 on [Sky](https://create.roblox.com/docs/reference/engine/classes/Sky). A Sky can also be the reflection cubemap in a ViewportFrame, using only the six skybox faces.
- **Lighting effect:** the sky feeds environment lighting and reflections (see `EnvironmentDiffuseScale`/`EnvironmentSpecularScale`), so a dark sky makes shiny materials dark.
- **Time:** `Lighting.ClockTime` moves the sun; the skybox itself does not rotate.
- **Gotcha:** only one Sky should exist in Lighting; extras cause unpredictable picks.
- **Tip:** swap or clone a Sky locally on the client for per-zone skies.

## Links
[[Building and Physics]] · [[Atmosphere Object]] · [[Dynamic Clouds]] · [[Lighting Technologies]] · [[Bloom and SunRays Effects]] · Lighting · [[Roblox Wiki]]
