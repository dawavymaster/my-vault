> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Containers and Where Code Runs

Where you put a script decides if it runs at all, and on which side.

- **ServerScriptService**: server Scripts and server-only modules. Never replicated. The default home for game logic.
- **ServerStorage**: server-only assets and modules (not run automatically).
- **ReplicatedStorage**: shared modules, remotes, assets both sides need. Readable by clients.
- **ReplicatedFirst**: LocalScripts that run first on join (loading screens).
- **StarterPlayerScripts / StarterCharacterScripts**: LocalScripts copied per player / per character spawn.
- **StarterGui**: UI and its LocalScripts, copied to PlayerGui.
- **Workspace**: legacy Scripts run here (server); LocalScripts do not, unless inside the player's character. Avoid putting code here.

## Links
[[Networking and Security]] · [[Script vs LocalScript vs ModuleScript]] · [[RunContext Property]] · [[What Replicates to Clients]] · [[Secrets in ServerStorage]] · [[ScreenGuis]] · [[Roblox Wiki]]
