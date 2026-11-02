> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ModelStreamingMode

A Model property that controls how the model streams under StreamingEnabled.

- `Nonatomic` is the default. With `ModelStreamingBehavior` Legacy, the model and its non-part children replicate on join, then parts stream later. With Improved, a model that contains parts streams in only when one of those parts is eligible, and the model streams out when its last part streams out. A model with no parts still replicates soon after join. Improved is the recommended setting. Checked 2026-10-22 on [instance streaming](https://create.roblox.com/docs/workspace/streaming).
- `Atomic`: every initial descendant arrives with the model once any descendant part is eligible, and the whole model leaves together. `WaitForChild` the model, not the parts inside it.
- `Persistent`: sent as one unit soon after join, before `Workspace.PersistentLoaded`, and never streamed out. Use it rarely.
- `PersistentPerPlayer`: same as Persistent for players passed to `Model:AddPersistentPlayer`. Everyone else gets Atomic behavior. `RemovePersistentPlayer` reverts that player.

## Links
[[Networking and Security]] · StreamingEnabled · [[Streaming Radius Settings]] · [[WaitForChild and Streaming]] · [[Replication]] · [[Roblox Wiki]]
