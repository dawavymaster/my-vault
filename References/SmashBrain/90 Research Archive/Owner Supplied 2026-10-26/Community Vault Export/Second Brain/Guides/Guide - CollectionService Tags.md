> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - CollectionService Tags

**Use this for:** one script that controls *every* kill brick, coin, door, spinner or lava part, instead of copying a Script into each one. Tag the parts, write the behavior once.

## Steps
1. Tag parts in Studio: select them, then in the **Properties** window open the **Tags** section and add a tag like `KillBrick`. (Or in code: `part:AddTag("KillBrick")`.)
2. In one server Script, write `setup(instance)` and `cleanup(instance)` functions.
3. Run `setup` for everything already tagged: `CollectionService:GetTagged("KillBrick")`.
4. Connect `CollectionService:GetInstanceAddedSignal("KillBrick")` for parts tagged or added **later** (clones, streamed-in parts, new rounds).
5. Connect `CollectionService:GetInstanceRemovedSignal("KillBrick")` to disconnect events when a part is destroyed or untagged (no memory leaks).
6. Check one with `instance:HasTag("KillBrick")`; list all on one instance with `instance:GetTags()`.
7. Per-part settings (damage, speed) go in **Attributes** (`GetAttribute("Damage")`), so one tag + attributes covers many variants.

## Code (server Script in ServerScriptService)
```lua
local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")

local TAG = "KillBrick"
local connections: { [Instance]: RBXScriptConnection } = {}

local function setup(inst: Instance)
	if not inst:IsA("BasePart") or connections[inst] then return end
	local damage = inst:GetAttribute("Damage") or 100
	connections[inst] = inst.Touched:Connect(function(hit)
		local char = hit.Parent
		local hum = char and char:FindFirstChildOfClass("Humanoid")
		if hum and Players:GetPlayerFromCharacter(char) then
			hum:TakeDamage(damage)
		end
	end)
end

local function cleanup(inst: Instance)
	local conn = connections[inst]
	if conn then
		conn:Disconnect()
		connections[inst] = nil
	end
end

CollectionService:GetInstanceAddedSignal(TAG):Connect(setup)
CollectionService:GetInstanceRemovedSignal(TAG):Connect(cleanup)
for _, inst in CollectionService:GetTagged(TAG) do
	setup(inst)
end
```

## Gotchas
- `GetTagged` only returns tagged instances **in the DataModel right now**. Without the added-signal, parts cloned in later never get the behavior.
- The `connections[inst]` guard stops double setup if both the loop and the signal see the same part.
- **Replication:** tags set on the server replicate to clients, and all tags on an instance replicate together (a server change overwrites tags the client added). Tags added on a client stay on that client.
- With StreamingEnabled, the *client* sees removed/added signals as parts stream out and back in. That's why cleanup + setup must be safe to run many times.
- Tag names are case-sensitive strings; keep them in one ModuleScript of constants to avoid typos.
- `CollectionService:GetCollection` and the `ItemAdded`/`ItemRemoved` events are **old and deprecated** (they're for a few special classes). Don't confuse them with tags or with the newer `CreateCollection(query)`, which returns a live `Collection` from a selector query like `".KillBrick"`.
- Touched-based damage fires many times per second; add a per-player cooldown for anything other than instant kill ([[Guide - Tools and Combat Hitboxes]]).

## Official / source docs
- https://create.roblox.com/docs/reference/engine/classes/CollectionService
- https://create.roblox.com/docs/studio/properties#instance-tags

## Related notes
- [[Guide - Obby Checkpoint System]]
- [[Guide - ProximityPrompts]]
- [[Guide - NPC Pathfinding Patrol and Chase]]
- [[Reference - Performance Checklist]]
- [[Reference - Roblox Services Cheat Sheet]]

## Skills
- Skill - Scripting (Luau)
- Skill - Map Building
- Skill - Performance

## In my existing vault
- CollectionService
- Instance Attributes
- Script Memory Leaks
- RBXScriptSignal Connections

Back to Second Brain Home
