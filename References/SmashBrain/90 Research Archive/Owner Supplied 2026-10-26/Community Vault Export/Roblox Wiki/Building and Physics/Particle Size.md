> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Particle Size

> [!success] Checked 2026-10-22
> [ParticleEmitter.Size](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Size) and [Squash](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter#Squash). The [particle emitters guide](https://create.roblox.com/docs/effects/particle-emitters#size) says the Size graph starts as a straight line. The class page does not name a number. Light stays on [[Particle Light]].

`Size` is a `NumberSequence`. A script can read and write it, and it saves. It is the world size of every active particle across that particle's lifetime, and it is the dimensions of the square texture. The present size is a linear interpolation of the sequence by the particle's age divided by its lifetime. A keypoint with a non-zero envelope picks a random value in that envelope for each keypoint, for each particle, when it emits. The class page publishes no default and no numeric range, and it does not name a unit. The guide says the graph defaults to a straight line, so a particle stays the same size for its whole life, and it does not name that size. The scratch sample sets a keypoint of `0` and a keypoint of `10`. Those are examples, not a default and not a cap. The guide warns that a larger size costs more GPU fill-rate. Sequence time order stays on [[NumberSequence]].

`Squash` is a `NumberSequence`. A script can read and write it, and it saves. It is non-uniform scaling, curve-controlled over the lifetime. A value greater than `0` shrinks the particle horizontally and grows it vertically. A value less than `0` grows it horizontally and shrinks it vertically. The class page and the guide use that same pair of sentences. Neither page publishes a default, a range, or what `0` does. The guide says to set it the same way as `Size`, as a constant or as a sequence.

No two sentences disagree about a number.

## Links
[[Particle Light]] · [[NumberSequence]] · [[ParticleEmitters]] · [[Building and Physics]]
