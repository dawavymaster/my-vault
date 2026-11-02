> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Acceleration

> [!success] Checked 2026-10-22
> [ParticleEmitter.Acceleration](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Acceleration). The type is `Vector3`, the unit is studs per second squared, and the property saves. The page publishes no default.

`Acceleration` is a `Vector3`. A script can read and write it, and it loads and saves. Security is `None`. It is how `Speed` changes over a particle's lifetime, on the global X, Y, and Z axes, in studs per second squared. The page does not publish a default. The scratch sample assigns `Vector3.new(0, 0, 0)`. That sample is not a stated default.

A change affects particles already alive and particles emitted later. If the vector points opposite `EmissionDirection`, particles slow down. Otherwise the page says they speed up. How that direction is chosen stays on [[Particle Emission]]. Rotation and angular speed stay on [[Particle Rotation]].

## Links

[[Particle Emission]] · [[Particle Rotation]] · [[Building and Physics]]
