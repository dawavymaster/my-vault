---
title: Luau Architecture
created: 2026-11-02
tags:
  - system
  - luau
  - architecture
type: system
status: active
---

# Luau Architecture

## TL;DR
- Server logic = `<Name>Service` modules, client logic = `<Name>Controller` modules, each with Init/Start.
- Only the two `Runtime` scripts are Scripts; they load and start every module.
- Includes the Runtime bootstrap and Service/Controller templates.

The required code structure for this project. It extends [[CLAUDE#3. Project Structure]] and is enforced by [[Agent-Core-Directives#4. Writing Rules]].

## 1. Rules
1. **Server logic = Services.** Each Service is a ModuleScript in `src/server/Services/` (→ `ServerScriptService.Services`) named `<Name>Service.luau`.
2. **Client logic = Controllers.** Each Controller is a ModuleScript in `src/client/Controllers/` (→ `StarterPlayerScripts.Controllers`) named `<Name>Controller.luau`.
3. **One Script per side.** Only `src/server/Runtime.server.luau` and `src/client/Runtime.client.luau` are Scripts. They load every module and run its lifecycle. No other `.server.luau` / `.client.luau` files.
4. **Shared code** (types, constants, pure rules such as `EconomyManager`) lives in `src/shared/` (→ `ReplicatedStorage`). Never put server-only logic or secrets there.
5. **Lifecycle:** `Init()` runs on every module first and must not yield. `Start()` then runs on each module in its own thread and may yield.
6. **Remotes:** Services create them in `Init()` under `ReplicatedStorage.Remotes`. Controllers wait for them in `Start()`. The server validates every request; the client only sends intent.
7. **Dependencies:** a module may `require` another of its own kind or a shared module. It calls that module's API only from `Start()` or later, never from `Init()`. Services never require Controllers, and Controllers never require Services.

```mermaid
flowchart LR
  RS[Runtime.server] -->|Init → Start| S[Services]
  RC[Runtime.client] -->|Init → Start| C[Controllers]
  S & C --> Sh[src/shared]
  C -- RemoteEvent / RemoteFunction --> S
```

## 2. Runtime (bootstrap)
The server version is below. For the client, write the same code in `Runtime.client.luau`, but replace the line that finds the modules folder with `script.Parent:WaitForChild("Controllers")`.

```lua
--!strict
-- src/server/Runtime.server.luau
local ServerScriptService = game:GetService("ServerScriptService")

type Module = { Init: ((self: any) -> ())?, Start: ((self: any) -> ())? }

local modules: { [string]: Module } = {}
for _, child in ServerScriptService:WaitForChild("Services"):GetChildren() do
	if child:IsA("ModuleScript") then
		modules[child.Name] = require(child) :: any
	end
end

for name, module in modules do
	if module.Init then
		local ok, err = pcall(module.Init, module)
		assert(ok, `[Runtime] {name}.Init failed: {err}`)
	end
end

for _, module in modules do
	if module.Start then
		task.spawn(module.Start, module)
	end
end
```

## 3. Service template
```lua
--!strict
-- src/server/Services/ExampleService.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

export type PlayerState = { joinedAt: number }

local ExampleService = {}
local states: { [Player]: PlayerState } = {}
local pingRemote: RemoteEvent

function ExampleService.Init()
	local remotes = ReplicatedStorage:FindFirstChild("Remotes") or Instance.new("Folder")
	remotes.Name = "Remotes"
	remotes.Parent = ReplicatedStorage

	pingRemote = Instance.new("RemoteEvent")
	pingRemote.Name = "ExamplePing"
	pingRemote.Parent = remotes
end

function ExampleService.Start()
	Players.PlayerAdded:Connect(function(player: Player)
		states[player] = { joinedAt = os.time() }
	end)
	Players.PlayerRemoving:Connect(function(player: Player)
		states[player] = nil
	end)
	pingRemote.OnServerEvent:Connect(function(player: Player, payload: unknown)
		if typeof(payload) ~= "string" or #payload > 50 then
			return -- validate all client input
		end
		pingRemote:FireClient(player, payload)
	end)
end

function ExampleService.GetState(player: Player): PlayerState?
	return states[player]
end

return ExampleService
```

## 4. Controller template
```lua
--!strict
-- src/client/Controllers/ExampleController.luau
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local ExampleController = {}
local localPlayer = Players.LocalPlayer

function ExampleController.Init()
	-- Build UI and bind input here. No yields.
end

function ExampleController.Start()
	local pingRemote = ReplicatedStorage:WaitForChild("Remotes"):WaitForChild("ExamplePing") :: RemoteEvent
	pingRemote.OnClientEvent:Connect(function(payload: unknown)
		if typeof(payload) == "string" then
			print(`[ExampleController] {localPlayer.Name} got {payload}`)
		end
	end)
	pingRemote:FireServer("hello")
end

return ExampleController
```

---

## Related
- Bridges: [[Multiplayer-Mechanics]] · [[GDD/Core-Loop]] · [[Economy]]
- [[Agent-Core-Directives]] · [[CLAUDE]]
- Standards: [[Security-Standards]] (remotes) · [[Memory-Management]] (Maid, cleanup) · [[DataStore-Protocol]] (persistence)
- Backlog: [[Task-Backlog]]

## LihFolk References
- [[Project Structure and Bootstrapping]]
- [[Frameworks - Knit Matter and Others]]
- [[Module Scripts and Requiring]]
