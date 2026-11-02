> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# NumberRange

> [!success] Checked 2026-10-22
> [NumberRange](https://create.roblox.com/docs/reference/engine/datatypes/NumberRange).

`NumberRange.new(value)` sets both ends to that number. `NumberRange.new(minimum, maximum)` requires `minimum` to be less than or equal to `maximum`. `Min` is always less than or equal to `Max`.

Both ends are stored as 32-bit floats. A very large number, or a number that needs more decimal places than that, can lose accuracy.

Particle lifetime uses this type. See [[ParticleEmitters]] and [[NumberSequence]].

## Links
[[NumberSequence]] · [[ParticleEmitters]] · Color3 · [[Luau Language]]
