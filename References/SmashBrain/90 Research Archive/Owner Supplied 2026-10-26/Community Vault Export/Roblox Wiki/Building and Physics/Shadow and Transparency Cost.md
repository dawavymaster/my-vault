> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Shadow and Transparency Cost

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

Shadows get cheaper as the client graphics level drops, and they turn off below quality level 4. You can still turn them off yourself while they are on:

- `BasePart.CastShadow = false` on small parts and on parts far from the camera. The guide warns this can leave a wrong shadow.
- Turn shadows off on things that move, when the shadow is not the point.
- `Light.Shadows = false` on lights that do not need to cast.
- Fewer lights, shorter range, narrower angle. Turn off lights the player cannot see.

Stacked partial transparency redraws the same pixels. Do not pile transparent parts, decals, and particles on the same spot.

MicroProfiler: `computeLightingPerform`, `LightGridCPU`, `ShadowMapSystem`.

## Links
[[Light Objects PointLight SpotLight SurfaceLight]] · [[Lighting Technologies]] · [[Draw Calls and Instancing]] · [[Building and Physics]]
