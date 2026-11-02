> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau require Patterns

`require` loads a [[ModuleScripts|ModuleScript]] and returns its value; how you organize requires decides how clean a codebase stays.

- **By instance:** `require(game.ReplicatedStorage.Modules.Config)` or `require(script.Parent.Util)`.
- **Wait on the client:** `require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))` if replication may not be done.
- **By string path:** recent Roblox versions support require-by-string like `require("./Util")` and `require("@self/Child")`; check your Studio version before relying on it.
- **By asset ID:** `require(1234567)` only loads modules you or your group own (third-party public loading is restricted) - a common backdoor vector in free models.
- **Top of file:** group services and requires at the top for readability.
- **Lazy require** inside a function to break cycles or delay heavy modules.
- **Typed exports:** `local Types = require(...)` then `Types.Pet`.
- **Bootstrap pattern:** one server Script and one client LocalScript require and `:Init()`/`:Start()` all services.
- [[Rojo]] maps folders to modules, so file paths mirror require paths.

```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Shared = ReplicatedStorage:WaitForChild("Shared")
local Config = require(Shared.Config)
local Pet = require(Shared.Pet)
```

## Links
[[Luau Language]] - [[ModuleScripts]] - [[Luau Script Types]] - [[FindFirstChild and WaitForChild]] - [[Rojo]] - [[Exploits and Cheaters]] - [[Roblox Wiki]]
