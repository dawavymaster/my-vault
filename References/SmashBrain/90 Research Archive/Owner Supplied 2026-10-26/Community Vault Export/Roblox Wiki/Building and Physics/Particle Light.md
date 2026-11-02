> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Light

> [!warning] Checked 2026-10-22
> [ParticleEmitter.LightEmission](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#LightEmission) and [LightInfluence](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#LightInfluence). The [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters) says a higher `LightEmission` can make particles glow in low lighting. The class page does not, and it says this property does not light the surroundings. Drag stays on [[Particle Drag]].

`LightEmission` is a float. A script can read and write it, and it saves. It blends the particle texture colors with the colors behind them. `0` uses normal blending. `1` uses additive blending. A change applies at once to every particle the emitter owns, including particles already alive. The class page does not publish a default, a numeric range, or what a value other than `0` or `1` does. The same page's color text says a value greater than `0` makes darker colors look more transparent. The scratch sample sets `1`. That assignment is an example, not a default. The page publishes no brightness unit. It says this property does not light the environment, and it names a `PointLight` for that job. This note does not describe that light.

`LightInfluence` is a float. A script can read and write it, and it saves. It is how much environmental light changes a particle's color when the particle renders. The class page requires `0` through `1`. It says behavior outside that range is not defined. At `0`, light does not change the particle, and the particle keeps full brightness. At `1`, light fully changes the particle, and the particle is black in complete darkness. Inserting the emitter with Studio tools starts this value at `1`. `Instance.new()` starts it at `0`. The guide's short row does not repeat that range or those two starts. The scratch sample sets `0`. That assignment is an example.

## Links
[[Particle Drag]] · [[ParticleEmitters]] · [[Building and Physics]]
