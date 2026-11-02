> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# QueryDescendants

> [!success] Checked 2026-10-22
> [Instance:QueryDescendants](https://create.roblox.com/docs/reference/engine/classes/Instance).

`instance:QueryDescendants(selector)` returns descendants that match a selector. The grammar is close to a [[StyleSheet and StyleRule|StyleRule]], with a few differences.

- A class name matches `IsA`. `.Tag` is a CollectionService tag. `#Name` is `Instance.Name`.
- `[CanCollide = false]` matches a property. `[$Fuel]` matches an attribute that exists. `[$Fuel = 75]` matches its value. Boolean, number, and string values work. Do not test a missing attribute as nil. Use `:not([$Fuel])`.
- `>` is a direct child. `>>` is a descendant, and it is the default. A comma is a union. Missing matches are left out. The array does not contain nil holes.
- `:not(...)` excludes matches. `:has(...)` matches an instance by what it contains.

## Links
CollectionService · [[Style Selectors]] · [[Instance Attributes]] · [[Engine Services]]
