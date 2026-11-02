> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ServerScriptService

> [!success] Checked 2026-10-22
> [ServerScriptService](https://create.roblox.com/docs/reference/engine/classes/ServerScriptService). The class page does not mark this service deprecated.

ServerScriptService holds Script, ModuleScript, and other scripting assets meant only for the server. Its contents are never replicated to player clients. A Script here runs when it is not Disabled. A Folder inside the service does not change that.

- The only property is `LoadStringEnabled`. It toggles `loadstring` for server scripts, defaults to false, and saves. The page says to leave it disabled because misuse can allow remote code execution.
- Non-script assets that a server script clones, such as models, belong in ServerStorage. A Script there does not run even when it is not Disabled.
- A ModuleScript or asset that both sides use belongs in ReplicatedStorage.

## Links
[[Engine Services]] · ServerStorage · ReplicatedStorage · [[ModuleScripts]] · [[Roblox Wiki]]
