> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - RemoteEvent Security and Server Validation

**Rule #1 (official): never trust the client.** Exploiters can read every LocalScript and ModuleScript that replicates to them, fire any RemoteEvent with any arguments as often as they want, move their own character and any unanchored parts they own, and fire `Touched` or ProximityPrompts from any distance. The **only** argument you can trust is the `player` that Roblox adds as the first parameter.

## Checklist for every `OnServerEvent` / `OnServerInvoke`
1. **Type-check** every argument (`typeof`, `IsA`, `math.floor(x) == x`, string length).
2. **Validate the request:** does the player own it, can they afford it, are they close enough, are they alive?
3. **Rate-limit:** per-player cooldown, because exploiters fire 1000+ times a second.
4. **Compute on the server.** The client sends *intent* ("buy item X"), never results ("give me 500 coins", "I hit for 9999").
5. Keep server logic in **ServerScriptService** / ServerStorage; anything in ReplicatedStorage or Workspace can be read by exploiters.

## Code: a validated shop purchase
```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local buyRemote = ReplicatedStorage.Remotes.BuyItem

local ITEMS = { Sword = 100, Shield = 250 } -- prices live on the server
local SHOP_RANGE = 15
local lastCall: { [Player]: number } = {}

buyRemote.OnServerEvent:Connect(function(player, itemName)
	-- 1. type check
	if typeof(itemName) ~= "string" or #itemName > 30 then return end
	-- 2. rate limit (0.5s)
	local now = os.clock()
	if lastCall[player] and now - lastCall[player] < 0.5 then return end
	lastCall[player] = now
	-- 3. validate
	local price = ITEMS[itemName]
	if not price then return end
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not root or (root.Position - workspace.Shop.Counter.Position).Magnitude > SHOP_RANGE then return end
	local coins = player.leaderstats.Coins
	if coins.Value < price then return end
	-- 4. act (server decides)
	coins.Value -= price
	game.ServerStorage.Items[itemName]:Clone().Parent = player.Backpack
end)

game.Players.PlayerRemoving:Connect(function(p) lastCall[p] = nil end)
```

## Remote facts (official)
- **RemoteEvent:** reliable and ordered. Over the throttle, messages are **delayed**, not dropped. If no handler is connected yet, messages are **queued**.
- **UnreliableRemoteEvent:** may drop or reorder; extra messages are **dropped**. Use it for frequently updated visuals (cursor position, VFX), never for purchases or damage.
- **RemoteFunction:** avoid `InvokeClient`; a client can hang it forever or error. Prefer RemoteEvents both ways.
- Tables: non-string keys turn into strings, mixed tables lose data, metatables are stripped, and functions can't be sent. An Instance the other side can't see arrives as `nil`.

## Gotchas
- Debounces in LocalScripts protect nothing. Put cooldowns on the server.
- Don't put a "DamageRemote(target, amount)" in your game. Let the server work out the damage from its own weapon stats.
- Kicking for every failed check causes false bans (lag). Ignore bad requests; log and kick only for clear cheating (impossible values).

## Official / source docs
- https://create.roblox.com/docs/scripting/security/security-tactics
- https://create.roblox.com/docs/scripting/security/client-server-boundary
- https://create.roblox.com/docs/scripting/events/remote

## Related notes
- [[Guide - Tools and Combat Hitboxes]]
- [[Guide - Game Passes and Developer Products Shop]]
- [[Guide - ProximityPrompts]]

## Skills
- Skill - Security and Anti-Exploit
- Skill - Networking and Client-Server
- Skill - Scripting (Luau)

## In my existing vault
- RemoteEvents
- RemoteFunctions
- Remote Argument Validation
- Rate Limiting Remotes
- Type Checking Remote Arguments
- Server Authority
- Exploits and Cheaters
- Client-Server Model
- Network Ownership of Parts

Back to Second Brain Home
