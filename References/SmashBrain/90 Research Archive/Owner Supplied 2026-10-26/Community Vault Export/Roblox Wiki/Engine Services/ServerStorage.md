> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ServerStorage

> [!success] Checked 2026-10-22
> [ServerStorage](https://create.roblox.com/docs/reference/engine/classes/ServerStorage). The class page does not mark this service deprecated.

ServerStorage is only accessible on the server. Descendants do not replicate to the client, and a LocalScript cannot access them. Reach the service with `GetService`.

- A Script parented here does not run. A ModuleScript here can still be required. Running server scripts belong in ServerScriptService.
- The page says to keep large objects, such as maps, here until they are needed so joining clients are not sent them.
- A client can use an object from here only after the server parents that object somewhere else, such as Workspace.
- When both sides need the same container, the page says to use ReplicatedStorage.

## Links
[[Engine Services]] · ServerScriptService · ReplicatedStorage · Workspace · [[ModuleScripts]] · [[Roblox Wiki]]
