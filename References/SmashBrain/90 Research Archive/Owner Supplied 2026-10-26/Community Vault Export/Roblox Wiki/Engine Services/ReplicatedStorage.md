> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ReplicatedStorage

> [!success] Checked 2026-10-22
> [ReplicatedStorage](https://create.roblox.com/docs/reference/engine/classes/ReplicatedStorage). The class page does not mark this service deprecated.

ReplicatedStorage is available to the server and to connected clients. Objects parented here are fully replicated, and normal replication rules apply.

- A change made on the client persists on that client and is not replicated to the server. A later server change can overwrite it.
- Moving an object from Workspace to ReplicatedStorage on the client can desynchronize it. The page gives physics updates that are not replicated to that object as the example.
- A LocalScript does not run here, even when Enabled. The page names StarterPlayerScripts, StarterCharacterScripts, and StarterGui as places a LocalScript does run. It does not say that list is complete.
- A Script does not run here while RunContext is the default, Legacy. It runs here only after RunContext is changed. A server script that should run on its own belongs in ServerScriptService. See [[RunContext Property]].
- A ModuleScript here runs when some other script requires it. The page names ModuleScript, RemoteEvent, and RemoteFunction as the usual contents.

## Links
[[Engine Services]] · ServerStorage · ServerScriptService · [[ReplicatedFirst]] · [[ModuleScripts]] · [[RemoteEvents]] · [[RunContext Property]] · [[Roblox Wiki]]
