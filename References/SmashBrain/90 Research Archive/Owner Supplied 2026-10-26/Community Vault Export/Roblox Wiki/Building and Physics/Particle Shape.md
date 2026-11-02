> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Shape

> [!success] Checked 2026-10-22
> [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [ParticleEmitterShape](https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShape), [ParticleEmitterShapeInOut](https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeInOut), [ParticleEmitterShapeStyle](https://create.roblox.com/docs/reference/engine/enums/ParticleEmitterShapeStyle), and [ParticleOrientation](https://create.roblox.com/docs/reference/engine/enums/ParticleOrientation). All four properties save.

`Shape` is a box, a sphere, a cylinder, or a disc. The enum items are `Box`, `Sphere`, `Cylinder`, and `Disc`. The class page does not publish a default, and the enum page does not either.

`ShapeInOut` sets the travel direction. `Outward` leaves the shape surface. `Inward` travels toward the center. `InAndOut` uses both, and the enum page says the choice is random for each particle. The enum page says the property defaults to `Outward`. The class page does not repeat that default.

`ShapeStyle` is `Volume` or `Surface`. `Volume` emits from the interior. `Surface` emits only from the outer surface. The enum page says the property defaults to `Volume`. The class page says volumetric or surface-only and does not repeat that default.

`Orientation` is how each particle faces:

- `FacingCamera` is a camera-facing billboard. The class table calls this the default behavior, and the class description says particles face the camera by default.
- `FacingCameraWorldUp` faces the camera and rotates only around the world Y axis.
- `VelocityParallel` lines up with the direction of movement.
- `VelocityPerpendicular` sits across that direction.

The orientation enum page does not state a default.

## Links
[[ParticleEmitters]] · [[Building and Physics]]
