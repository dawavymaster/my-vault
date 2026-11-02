> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Part Color

> [!warning] Checked 2026-10-22
> [BasePart.Color](https://create.roblox.com/docs/reference/engine/classes/BasePart#color) and [BasePart.BrickColor](https://create.roblox.com/docs/reference/engine/classes/BasePart#brickcolor).

`Color` is a Color3. `BrickColor` is a [[BrickColor]]. Both are ReadWrite, and a normal script can read and write them. Both can load. The dumps say neither saves. Neither page publishes a default.

A script write of `Color` makes `BrickColor` the closest match to that `Color3`. The `BrickColor` page says the same thing from the other side: use `Color` when you need more control, and `BrickColor` then uses the closest named color. Neither page says a write of `BrickColor` changes `Color`.

If the part has a material, both descriptions say that color is also the tint used when rendering the material texture. See [[BasePart Material]].

The lowercase `brickColor` is deprecated. It is the old camel-case name of `BrickColor`. Use `BrickColor`. An unresolved named color is on [[BrickColor]].

## Links
Color3 · [[BrickColor]] · [[BasePart Material]]

## Left flagged
- Both dumps say `can_load` is true and `can_save` is false. The descriptions do not say which value a saved place keeps.
- Only a `Color` write is described as updating the other property. A `BrickColor` write's effect on `Color` is not stated.
