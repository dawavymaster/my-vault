> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SharedTable

> [!success] Checked 2026-10-22
> [SharedTable](https://create.roblox.com/docs/reference/engine/datatypes/SharedTable).

A `SharedTable` is a table that scripts under different Actors can share. A normal Luau table is not.

Keys are strings, or nonnegative integers below 2^32. Values are boolean, number, Vector, string, another `SharedTable`, or a serializable type. A function is not a value. A nested Luau table passed to `SharedTable.new` becomes a nested `SharedTable`. Two shared tables never compare equal, even when their contents match.

`SharedTable.update` changes one key atomically. The function can run more than once if another script writes at the same time. `increment` is the faster path when the value is a number, and it returns the old value. `size` can already be wrong by the time you use it.

`clone` with `deep` false is one atomic snapshot, and nested shared tables stay shared. A deep clone copies each table atomically, but the whole tree is not one snapshot. `cloneAndFreeze` makes the clone read-only. Writing a frozen table errors.

Name one in `SharedTableRegistry` so any script in the same data model can find it. Sending one with `Actor:SendMessage` does not copy it. See [[Actor Thread Safety]].

## Links
[[Actor Thread Safety]] · [[Luau Parallel Luau and Actors]] · [[Luau Tables]] · [[Luau Language]]
