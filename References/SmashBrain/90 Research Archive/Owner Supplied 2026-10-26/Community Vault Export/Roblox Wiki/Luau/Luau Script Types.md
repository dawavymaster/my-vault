> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Script Types

Roblox runs Luau in three container types - Script, LocalScript and ModuleScript - and where they live decides whether and where they run.

- **Script** - runs on the server when in `Workspace` or `ServerScriptService`. With `RunContext = Client` it runs on clients instead (from more locations, including `ReplicatedStorage` and `Workspace`).
- **LocalScript** - runs on a client only from player-owned places: `StarterPlayerScripts`, `StarterCharacterScripts`, `StarterGui`, `ReplicatedFirst`, the character, or a Backpack tool.
- **ModuleScript** - never runs on its own; see [[ModuleScripts]].
- **Server-only storage:** `ServerScriptService` and `ServerStorage` never replicate to clients.
- **Globals:** `script` (the running container), `game`, `workspace`, `plugin` (plugins only).
- **Directives** like `--!strict` and `--!native` go at the top of any of them.
- Keep secrets and authority on the server ([[Server Authority]]); anything in a LocalScript can be read and modified by exploiters.
- `RunContext = Legacy` is the old behaviour.

```lua
-- StarterPlayerScripts/ClientMain (LocalScript)
local player = game:GetService("Players").LocalPlayer
print("Client started for", player.Name)
```

## Links
[[Luau Language]] - [[ModuleScripts]] - [[Luau require Patterns]] - [[Client-Server Model]] - [[Server Authority]] - [[Replication]] - [[Roblox Wiki]]
