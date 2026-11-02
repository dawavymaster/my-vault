> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Velocity Inheritance

> [!warning] Checked 2026-10-22
> [VelocityInheritance](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#VelocityInheritance) on the [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) class page, and the [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters). The property is a float and it saves. The page publishes no default and no range. The property says inheritance happens when particles are emitted. The Speed section says this property can change the speed of particles that are already alive.

`VelocityInheritance` is a float. It is `ReadWrite`. Read and write security are both `None`. It loads and it saves. Thread safety is `ReadSafe`.

The property determines how much of the parent part's `Velocity` is inherited by particles when they are emitted. A value of `0` means no velocity is inherited. A value of `1` means the particle will have the exact same speed as the parent `BasePart`. The page does not publish a default. The scratch sample sets `0` and comments that the particles do not inherit parent velocity. That assignment is a sample write, not a stated default. The page does not publish a minimum or a maximum, and it does not say a value outside those two examples is clamped.

The same paragraph says the inherited quantity is the parent part's `Velocity`, and it says a value of `1` matches the parent's speed. Both stay.

The class introduction says particles move as their parent moves when `VelocityInheritance` is not zero. The property text names the parent part and the parent `BasePart`. The guide table says the parent object's velocity, inherited when the particles are emitted. The page does not say which object supplies the velocity when the emitter is parented to an `Attachment`.

The `Speed` section on the class page and the guide says `VelocityInheritance` can affect the speed of active particles over their lifetime. The property text and the guide table say the inheritance happens when particles are emitted. Both stay.

Used with `Drag`, the property says an emitter can appear to shed particles from a moving part. The `Drag` text says drag scales the expected velocity from `Speed` and from any velocity inherited through this property. Those details stay on [[Particle Drag]]. The `LockedToPart` section offers a value of `1` as another way for particles to follow the parent. That stays on [[Particle Emission]]. The render offset stays on [[Particle ZOffset]].

## Links
[[Particle ZOffset]] · [[Particle Drag]] · [[Particle Emission]] · [[ParticleEmitters]] · [[Building and Physics]]
