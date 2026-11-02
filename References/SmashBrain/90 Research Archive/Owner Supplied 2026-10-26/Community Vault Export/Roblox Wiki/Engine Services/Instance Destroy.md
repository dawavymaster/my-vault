> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance Destroy

> [!warning] Checked 2026-10-22
> [Instance:Destroy](https://create.roblox.com/docs/reference/engine/classes/Instance#Destroy). The method disconnects every connection and locks `Parent`. The class page does not name `IsDestroyed`, and it does not say what a second `Destroy` does.

- `Destroy` sets `Parent` to `nil`, locks `Parent`, disconnects all connections, and calls `Destroy` on every child. The page calls this the way to dispose of an object that is no longer required.
- The `Parent` section says the same call sets `Parent` to `nil` on the instance and on all of its descendants, and locks `Parent`. Setting `Parent` on a destroyed object raises an error.
- A destroyed instance cannot be reused, because `Parent` is locked. To take an object out and put it back later, set `Parent` to `nil` instead of calling `Destroy`.
- After `Destroy`, set variables that still point at the object or its descendants to `nil`. The page's sample still reads `Name` while that variable remains.
- `destroy` is a deprecated spelling of `Destroy`.
- `Debris:AddItem` is the call the page names for destroying an object after a delay. When `Destroying` fires stays on [[Instance Hierarchy Events]].

## Links
[[Instance Hierarchy Events]] · [[Debris Service]] · [[Engine Services]] · [[Roblox Wiki]]
