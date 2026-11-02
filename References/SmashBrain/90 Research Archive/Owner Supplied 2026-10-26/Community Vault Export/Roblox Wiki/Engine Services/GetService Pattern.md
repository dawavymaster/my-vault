> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetService Pattern

Every engine service is fetched with `game:GetService("Name")`, which returns the singleton and creates it if it was not loaded yet.

- Always use `GetService` instead of `game.Players`: it works even if a service is renamed or not yet created.
- Cache services in locals at the top of each script.
- `workspace` is a built-in global shortcut for `game:GetService("Workspace")`.
- Some services only work on one side: DataStoreService, [[HttpService]] and MessagingService are server-only; ContextActionService and [[User Input Service]] are client-only.
- Studio-only services like [[ChangeHistoryService]] are for [[Studio Plugins]].

```lua
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
```

## Links
[[Engine Services]] - Workspace - [[Players Service]] - ReplicatedStorage - RunService - [[ModuleScripts]] - [[Roblox Wiki]]
