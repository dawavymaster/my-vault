> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Emission

> [!warning] Checked 2026-10-22
> [EmissionDirection](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#EmissionDirection), [SpreadAngle](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#SpreadAngle), [LockedToPart](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#LockedToPart), [NormalId](https://create.roblox.com/docs/reference/engine/enums/NormalId), and the [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters). All three properties save. The class page publishes no defaults and no degree cap. The guide's spread sentence says the range is measured from both sides and also says a value of 45 covers 0° to 45°.

`EmissionDirection` is a `NormalId`. It chooses the face particles emit from. The items are `Right` (0), `Top` (1), `Back` (2), `Left` (3), `Bottom` (4), and `Front` (5). The enum page describes those as part faces. A script can read and write the property, and it saves. The class page does not publish a default. A negative `Speed` emits the opposite way. `SpreadAngle` varies that direction further.

The class page says this is the face of the parent object. The guide says the face applies when the emitter is parented to a `BasePart`, and that rotating that part rotates the face. Both pages say that an emitter on an `Attachment` should be aimed by rotating the attachment instead of using this property.

`SpreadAngle` is a `Vector2`, in degrees. A script can read and write it, and it saves. The class page calls it the size of the random angle spread. Its example is `EmissionDirection` set to `Top` (+Y), where the two components are the X and Z axes. That `Top` sentence is an example, not a stated default direction. Setting one component to 360 emits in a circle. Setting both to 360 emits in a sphere. The page does not say 360 is a maximum.

The guide says the range is calculated from both sides around the axes. The same sentence says `(45, 0)` emits from 0° to 45° away from `EmissionDirection` across the X axis. The class page does not say the range is measured from both sides, and it does not say a value of 45 means 0 to 45. Both stay.

`LockedToPart` is a boolean. A script can read and write it, and it saves. When it is true, active particles move with the parent `Attachment` or `BasePart`. The page does not publish a default. The scratch sample sets it to false. That sample is not a stated default. The page also points at `VelocityInheritance` of 1 as another way for particles to follow the parent.

`VelocitySpread` is deprecated. The class page says new work should use `SpreadAngle`.

The shape modes stay on [[Particle Shape]].

## Links
[[Particle Shape]] · [[ParticleEmitters]] · [[Building and Physics]]
