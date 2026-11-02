> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Is Descendant

> [!warning] Checked 2026-10-22
> [Instance:IsDescendantOf](https://create.roblox.com/docs/reference/engine/classes/Instance#IsDescendantOf). The method returns true when this instance is a descendant of the given ancestor. That description does not say whether the instance is a descendant of itself. The parent rule is on `IsAncestorOf`, which this method points at.

- `IsDescendantOf` returns true if this instance is a descendant of the ancestor argument. The argument is an `Instance`. The return is a boolean. Security is `None`. Thread safety is `Safe`.
- The page says the call cannot take `nil` to check whether the object was removed.
- `IsAncestorOf` on the same page says an instance is an ancestor when the object's `Parent`, or one of that parent's `Parent`, is the instance. That sentence includes the direct parent and further parents. It does not say the object is an ancestor of itself.
- `IsDescendantOf` does not repeat that parent sentence. It also does not say what the call returns when the ancestor is the instance itself.
- `isDescendantOf` is a deprecated spelling of `IsDescendantOf`. That spelling is `Unsafe`.
- Class checks stay on [[Instance IsA]].

## Links
[[Instance IsA]] · [[Engine Services]] · [[Roblox Wiki]]
