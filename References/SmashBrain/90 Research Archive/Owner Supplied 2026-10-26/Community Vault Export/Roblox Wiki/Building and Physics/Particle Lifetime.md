> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Lifetime

> [!warning] Checked 2026-10-22
> [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) for `Lifetime`, `Rate`, and `Speed`, and the [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters). The guide caps a lifetime at 20 seconds. The class page does not. The guide also says one emitter can create 400 particles per second, or 100 on mobile. The class page does not.

`Lifetime` is a `NumberRange`. A script can read and write it, and it saves. It is the minimum and maximum age of a newly emitted particle. Each particle keeps the age chosen for it. Changing the property leaves particles that are already alive until that chosen age ends. A lifetime of 0 stops emission. The class page does not name a unit and does not publish a default. The guide says the unit is seconds, and a value above 20 seconds is capped at 20.

`Rate` is a number. A script can read and write it, and it saves. It is how many particles emit per second while `Enabled` is on. The class page calls it the inverse of frequency: a rate of 5 emits one particle every 0.2 seconds. The page does not publish a default. Changing `Rate` leaves particles that are already alive unchanged. Automatic emission needs `Enabled` and a non-zero `Rate`. The guide says one emitter can create up to 400 particles per second, and 100 per second on mobile. The class page does not state that limit, and it does not say the `Rate` property itself is clamped. The scratch sample comment says the particle count equals `Rate` times `Lifetime`. The property descriptions do not say that.

`Speed` is a `NumberRange` in studs per second. A script can read and write it, and it saves. Each new particle picks a velocity in that range, and that velocity applies along `EmissionDirection`. A negative value travels in reverse. Changing `Speed` leaves active particles at the speed they already have. `Acceleration`, `Drag`, and `VelocityInheritance` can still change those particles. See [[Particle Drag]]. Neither page publishes a default or a speed clamp. The scratch sample assigns a range of 0 to 0. The page does not call that the default. A non-zero `Speed` is what the class description uses to set particles moving. How that motion uses the shape is on [[Particle Shape]].

## Links
[[Particle Shape]] · [[Particle Drag]] · [[NumberRange]] · [[ParticleEmitters]] · [[Building and Physics]]
