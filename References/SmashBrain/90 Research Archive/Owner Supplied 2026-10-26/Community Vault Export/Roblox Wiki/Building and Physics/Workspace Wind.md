> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Workspace Wind

> [!warning] Checked 2026-10-22
> [Workspace.GlobalWind](https://create.roblox.com/docs/reference/engine/classes/Workspace#GlobalWind) and the [Global Wind](https://create.roblox.com/docs/environment/global-wind) article it points to. The property page says the wind affects particles. The article says a particle emitter follows it only when `WindAffectsDrag` is on and `Drag` is greater than 0.

`Workspace.GlobalWind` is a `Vector3`. It sets the direction and strength of the wind through the experience. A script can read and write it, and it saves with the place. Neither page publishes a default. Neither page names a unit, and neither page publishes a cap. The article's sample calls a `Vector3` a wind speed. That sample is not a default, and it does not name the unit.

The property page says the wind affects terrain grass, dynamic clouds, and particles.

The article says the same grass and dynamic clouds. A `ParticleEmitter` follows the vector only when `WindAffectsDrag` is enabled and `Drag` is greater than 0. `Fire` and `Smoke` follow the vector by default. Reduce Motion slows animated grass. It does not change the wind direction.

The property page does not say `GlobalWind` moves a `BasePart`.

## Links
[[Workspace Gravity]] · [[Dynamic Clouds]] · [[ParticleEmitters]] · [[Fire Smoke and Sparkles]] · [[Fluid Forces]] · Workspace · [[Building and Physics]]
