> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Number Range

> [!success] Checked 2026-10-22
> [NumberRange](https://create.roblox.com/docs/reference/engine/datatypes/NumberRange).

`Min` is always less than or equal to the maximum. `Max` is always greater than or equal to the minimum. The page does not say `Min` can be greater than `Max`.

`NumberRange.new(minimum, maximum)` says `minimum` must be less than or equal to `maximum`. The page does not say the constructor swaps those arguments. It also does not say what the call does when `minimum` is greater than `maximum`.

`NumberRange.new(value)` sets both ends to that number. The page publishes no default range.

Both ends are stored as 32-bit floats. See [[NumberRange]]. A particle lifetime uses this type. See [[Particle Lifetime]] and [[NumberSequence]].

## Links
[[NumberRange]] · [[NumberSequence]] · [[Particle Lifetime]] · [[Luau Data Types]] · [[Luau Language]]
