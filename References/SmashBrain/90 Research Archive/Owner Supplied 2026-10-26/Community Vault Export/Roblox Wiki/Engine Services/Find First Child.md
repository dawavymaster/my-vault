> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Find First Child

> [!success] Checked 2026-10-22
> [Instance:FindFirstChild](https://create.roblox.com/docs/reference/engine/classes/Instance#FindFirstChild). Security is `None`. Thread safety is `Safe`.

- `FindFirstChild(name, recursive?)` returns the first child whose `Name` matches, or `nil` when no such child exists. The return type is `Instance?`.
- `recursive` defaults to `false`. `false` searches only the immediate children. `true` searches all descendants. The page does not say which descendant wins when several share the name.
- The method page does not say whether `name` is case-sensitive. The `Name` section lists `Workspace.Baseplate`, `Workspace["Baseplate"]`, and `FindFirstChild("BasePlate")` as ways to reach an object, and it does not say those strings are the same search.
- Dot indexing throws when the child is missing. A name that matches a property returns the property. `FindFirstChild` returns the child instead.
- If several siblings share a name, indexing returns only one of them, similar to this method, and the page says that may not be the object you wanted.
- The call takes about 20% longer than the dot operator, and almost 8 times longer than a stored reference. The page says not to call it in a tight loop or on `RunService.Heartbeat` or `RunService.PreRender`. Store the result. For a child that arrives later, the page points at `ChildAdded` or `WaitForChild`. The wait rules stay on [[FindFirstChild and WaitForChild]].
- `findFirstChild` is deprecated. Use `FindFirstChild`. The old spelling is `Unsafe`. Its signature says it returns `Instance`. The current method says `Instance?`, and only the current description says a missing child is `nil`.

## Links
[[FindFirstChild and WaitForChild]] · [[Engine Services]] · [[Roblox Wiki]]
