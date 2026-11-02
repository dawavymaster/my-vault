> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Rotation

> [!success] Checked 2026-10-22
> [ParticleEmitter.Rotation](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Rotation) and [RotSpeed](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#RotSpeed). Both are degrees, both save, and the class page publishes no default and no degree cap.

`Rotation` is a `NumberRange`. It is the range of rotations, in degrees, for a newly emitted particle. Positive values are clockwise. A script can read and write it, and it loads and saves. The page does not publish a default. It says the property is commonly set to `[0, 360]` so each new particle starts at a random angle. The scratch sample assigns `NumberRange.new(0, 360)`. Those are a common setting and a sample, not a stated default.

A change affects only new particles. Particles already alive keep the rotation they were emitted with. `RotSpeed` also changes that angle over the particle's life. Color and transparency stay on [[Particle Color]].

`RotSpeed` is a `NumberRange`. It is a random range of angular speeds, in degrees per second, chosen when the particle emits. A script can read and write it, and it loads and saves. The page does not publish a default or a speed cap. Changing it leaves particles that are already alive at the speed they already have. The scratch sample assigns `NumberRange.new(0)` and calls that no rotation during simulation. That sample is not a stated default.

A very high angular speed can look slower, or look still, because the drawn angle stays in step with the render speed. The page's example is a particle that turns exactly 360 degrees every frame: the picture does not appear to change.

## Links

[[Particle Color]]
