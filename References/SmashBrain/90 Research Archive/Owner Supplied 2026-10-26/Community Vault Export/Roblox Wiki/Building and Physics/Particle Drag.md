> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Drag

> [!warning] Checked 2026-10-22
> [ParticleEmitter.Drag](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Drag) and [WindAffectsDrag](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#WindAffectsDrag). The drag page publishes no default and no numeric cap. Wind follows [[Workspace Wind]] only when this flag is on and drag is above 0. The GlobalWind property page says wind affects particles and does not repeat that condition.

`Drag` is a number. A script can read and write it, and it saves. It is the time in seconds at which a particle loses half its speed, by exponential decay. The scale uses the speed from `Speed` and any speed inherited through `VelocityInheritance`. A negative value makes the speed grow instead of fall. The property text does not publish a default. The scratch sample sets `Drag` to 0 and calls that no drag. That sample is not a stated default. The page publishes no maximum.

`WindAffectsDrag` is a boolean. A script can read and write it, and it saves. The page does not publish a default. When it is true, emitted particles follow the `Workspace.GlobalWind` vector. That only happens when `Drag` is greater than 0.

Used with inherited velocity, drag can make particles look like they shed off a moving part. The page states that as an appearance, not a second drag rule.

## Links
[[ParticleEmitters]] · [[Particle Shape]] · [[Particle Flipbooks]] · [[Workspace Wind]] · [[Building and Physics]]
