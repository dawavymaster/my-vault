> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance Hierarchy Events

> [!warning] Checked 2026-10-22
> [Instance](https://create.roblox.com/docs/reference/engine/classes/Instance). These six events are on the class page. The page states one order: when the descendant is also a direct child, `DescendantRemoving` fires before `ChildRemoved`. It does not order the other events against each other.

- `ChildAdded` fires after an object is parented to this instance. It is only the immediate children. Parenting something on the server does not promise that its descendants have replicated yet. Index those descendants with `WaitForChild`. For every descendant, the page points at `DescendantAdded`.
- `ChildRemoved` fires after a child's parent changes to something else, including `nil`. `Destroy` sets the parent to `nil`, so this event also fires for a destroyed child. It is only the immediate children.
- `DescendantAdded` fires after a descendant is added. Parenting one object fires the event once for that object and once for each of its descendants.
- `DescendantRemoving` fires immediately before a parent change will make a descendant no longer a descendant. `Destroy` sets `Parent` to `nil`, so it fires. At fire time the descendant's parent is still unchanged. Setting that parent from the handler fails. If the descendant has children, the event fires for the descendant first, then for its descendants.
- `AncestryChanged` fires when this instance is reparented, or when any ancestor is reparented. `child` is the instance whose `Parent` changed. That can be this instance or a more distant ancestor. `parent` is that child's new parent. A Studio delete sets the parent to `nil` and does not call `Destroy`. The page says to track that with this event, and to use `Destroying` for `Destroy`.
- `Destroying` can yield. The instance stays in memory while a connected function is still using it. If that function yields, the instance and its descendants are parented to `nil`. With `SignalBehavior.Immediate`, the event fires immediately before `Destroy`. With `SignalBehavior.Deferred`, it fires at the next resumption point, after `Destroy`. Under deferred behavior, a script connected to its own `Destroying` event does not run, because the script is destroyed before the callback.

The `ChildRemoved` section says to use `DescendantRemoving` for all descendants. `DescendantRemoving` is the before-removal event. The page does not name an after-removal event for every descendant.

## Links
[[Engine Services]] · [[FindFirstChild and WaitForChild]] · [[SignalBehavior Deferred]] · [[Roblox Wiki]]
