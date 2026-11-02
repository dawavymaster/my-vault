> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Stream Out Does Not Destroy

> [!success] Checked 2026-10-22
> [Instance streaming](https://create.roblox.com/docs/workspace/streaming).

When an instance streams out, its parent becomes nil. `ChildRemoved` and `DescendantRemoving` fire on the old parent. The instance is not `Destroy`ed, so Luau state on it can reconnect when it streams back in.

A property you changed only on the client is dropped when the instance leaves and comes back. The server copy wins.

Regions inside `StreamingMinRadius` never stream out. `StreamOutBehavior` LowMemory is the default and only unloads past the minimum radius when memory is low. Opportunistic can unload past `StreamingTargetRadius` even when memory is fine, and it still keeps instances inside the target radius except under low memory. The guide recommends Opportunistic.

These Workspace streaming properties, including `StreamingEnabled`, cannot be set from a script.

A model with no `BasePart` does not stream out unless it is parented under a part. An instance a LocalScript created does not stream out unless it is parented under a server-created instance.

Only descendants of Workspace stream. ReplicatedStorage does not.

## Links
StreamingEnabled · [[Streaming Radius Settings]] · [[ModelStreamingMode]] · [[Script Memory Leaks]] · [[Networking and Security]]
