> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Clone and Archivable

> [!success] Checked 2026-10-22
> [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance).

`Clone()` copies the instance and its descendants, then returns the copy with `Parent` set to nil. If `Archivable` is false on the instance you call it on, the method returns nil.

A descendant with `Archivable` false is left out of the copy. The rest of the tree still clones.

A reference property such as `ObjectValue.Value` follows two rules:

- If it pointed at something that was also cloned, the copy points at the copy.
- If it pointed at something that was not cloned, the copy keeps the original reference.

Studio Duplicate and Copy ignore `Archivable` on the original and set `Archivable` true on the new object. A script does not.

`Archivable` does not save with the place. Set it at runtime if a template must not be cloned.

## Links
[[Instance.new and Parent]] · [[Instance Destroy and Cleanup]] · [[Luau Language]]
