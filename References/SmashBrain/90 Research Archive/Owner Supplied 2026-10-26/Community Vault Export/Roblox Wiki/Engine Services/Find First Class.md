> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Find First Class

> [!success] Checked 2026-10-22
> [Instance:FindFirstChildOfClass](https://create.roblox.com/docs/reference/engine/classes/Instance#FindFirstChildOfClass). The same class page distinguishes [FindFirstChildWhichIsA](https://create.roblox.com/docs/reference/engine/classes/Instance#FindFirstChildWhichIsA). Security is `None`. Thread safety is `Safe`.

- `FindFirstChildOfClass(className)` returns the first child whose `ClassName` equals `className`, or `nil` when no child matches. The return type is `Instance?`.
- The signature lists only `className`. The page does not publish a recursive argument for this method. The parameter table publishes no default for `className`.
- The page does not say whether `className` is case-sensitive. It does not say which child is returned when several children share that class.
- Unlike `FindFirstChildWhichIsA`, this method ignores class inheritance. `FindFirstChildWhichIsA` uses `IsA`, so a search for `BasePart` can return a `WedgePart`, `MeshPart`, or `Part`. A missing match there is also `nil`. Its `recursive` argument defaults to `false`. `false` searches immediate children, and `true` searches all descendants. That method is also security `None` and thread safety `Safe`.
- A search by name stays on [[Find First Child]]. The `IsA` check stays on [[Instance IsA]].

## Links

[[Find First Child]] · [[Instance IsA]] · [[Engine Services]] · [[Roblox Wiki]]
