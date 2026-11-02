> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# WaitForChild and Streaming

With StreamingEnabled, workspace objects might not exist yet on the client, so direct indexing (`workspace.Shop.Door`) throws errors.

- Use `parent:WaitForChild("Name", timeout)` for something that should arrive. With no timeout, a wait past 5 seconds warns and keeps waiting. A streamed part may never arrive, so pass a timeout or use `FindFirstChild`. See [[FindFirstChild and WaitForChild]].
- Better for many objects: tag them and use `CollectionService:GetInstanceAddedSignal(tag)` plus `GetTagged`, which handles streaming in and out.
- Handle stream-out too: objects can be removed from the client and come back as new instances; disconnect old connections.
- ReplicatedStorage contents are not streamed, so `WaitForChild` there is just for join-time [[Replication Lag]].
- Set models to Atomic ([[ModelStreamingMode]]) so a model's children arrive together.

```lua
local door = workspace:WaitForChild("Shop", 10)
```

## Links
[[Networking and Security]] · StreamingEnabled · [[ModelStreamingMode]] · [[Replication Lag]] · CollectionService · [[Roblox Wiki]]
