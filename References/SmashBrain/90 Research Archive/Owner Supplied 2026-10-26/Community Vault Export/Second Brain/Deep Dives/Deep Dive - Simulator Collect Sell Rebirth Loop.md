> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [deep-dive, type/project, genre/simulator]
created: 2026-10-23
---
# Deep Dive - Simulator Collect Sell Rebirth Loop

**What this is:** a working skeleton of the classic simulator loop: **click to collect → backpack fills → sell for coins → buy upgrades → rebirth for a permanent multiplier.** Everything runs on the server, with no RemoteEvents to exploit.
**Gap it fills:** the vault has pets (Guide - Pet Follow System) and leaderstats (Guide - Leaderstats and Leaderboards), but no full simulator loop or cost-curve math.

## The numbers (design first)
| Stat | Where it lives | Starts at |
|---|---|---|
| `Coins` | leaderstats IntValue | 0 |
| `Rebirths` | leaderstats IntValue | 0 |
| `Backpack` (stuff held) | player attribute | 0 |
| `Capacity` (backpack size) | player attribute | 10 |
| `PerClick` | player attribute | 1 |

**Cost curve:** upgrade *n* costs `base * growth ^ n`. With growth around 1.5, each upgrade costs 50% more than the last, so players always have a "next goal". **Rebirth** wipes Coins and upgrades but gives a permanent multiplier, so the second run is faster than the first. This is what keeps simulators going for weeks. More on economy tuning: h_virtual_economy_balancing and skill_progression_economy.

```lua
-- ServerScriptService/ModuleScript "SimMath" (original)
local SimMath = {}

function SimMath.upgradeCost(base: number, growth: number, level: number): number
	return math.floor(base * growth ^ level)
end

function SimMath.rebirthCost(rebirths: number): number
	return SimMath.upgradeCost(1000, 2.5, rebirths) -- 1000, 2500, 6250...
end

function SimMath.multiplier(rebirths: number): number
	return 1 + rebirths * 0.5 -- each rebirth: +50% coins
end

return SimMath
```

## 1. Player setup (Script in ServerScriptService)
```lua
local Players = game:GetService("Players")

Players.PlayerAdded:Connect(function(player)
	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	for _, name in { "Coins", "Rebirths" } do
		local v = Instance.new("IntValue")
		v.Name = name
		v.Parent = stats
	end
	stats.Parent = player
	player:SetAttribute("Backpack", 0)
	player:SetAttribute("Capacity", 10)
	player:SetAttribute("PerClick", 1)
	player:SetAttribute("CapacityLevel", 0)
end)
```

## 2. Collect tool (a **Script**, not LocalScript, inside the Tool in StarterPack)
A Script inside a Tool runs on the server. The server keeps its own cooldown, so an autoclicker can't go faster than you allow.
```lua
local Players = game:GetService("Players")
local tool = script.Parent
local COOLDOWN = 0.35
local lastUse: { [Player]: number } = {}

tool.Activated:Connect(function()
	local player = Players:GetPlayerFromCharacter(tool.Parent)
	if not player then return end
	local now = os.clock()
	if now - (lastUse[player] or 0) < COOLDOWN then return end
	lastUse[player] = now

	local held = player:GetAttribute("Backpack")
	local cap = player:GetAttribute("Capacity")
	if held >= cap then return end -- full: client can show "Go sell!"
	player:SetAttribute("Backpack", math.min(cap, held + player:GetAttribute("PerClick")))
end)

Players.PlayerRemoving:Connect(function(player)
	lastUse[player] = nil
end)
```
(The vault's Guide - Tools and Combat Hitboxes uses the same server-Script-in-Tool pattern. Note: the `Tool.Activated` reference page describes the event but doesn't say explicitly that it fires on the server. That's the common, working pattern, but test it in **Server & Clients** mode.)

## 3. Sell, upgrade and rebirth with ProximityPrompts
A server Script can listen to `ProximityPrompt.Triggered`, which passes the player who triggered it (`playerWhoTriggered`), so no RemoteEvent is needed. Put three Parts in the map, each with a ProximityPrompt, and tag the prompt's parent with an attribute `Action` = `Sell`, `Upgrade` or `Rebirth`.
```lua
local SimMath = require(game:GetService("ServerScriptService"):WaitForChild("SimMath"))

local function onSell(player: Player)
	local stats = player.leaderstats
	local held = player:GetAttribute("Backpack")
	if held <= 0 then return end
	stats.Coins.Value += math.floor(held * SimMath.multiplier(stats.Rebirths.Value))
	player:SetAttribute("Backpack", 0)
end

local function onUpgrade(player: Player)
	local level = player:GetAttribute("CapacityLevel")
	local cost = SimMath.upgradeCost(50, 1.5, level)
	local coins = player.leaderstats.Coins
	if coins.Value < cost then return end
	coins.Value -= cost
	player:SetAttribute("CapacityLevel", level + 1)
	player:SetAttribute("Capacity", 10 + (level + 1) * 10)
end

local function onRebirth(player: Player)
	local stats = player.leaderstats
	local cost = SimMath.rebirthCost(stats.Rebirths.Value)
	if stats.Coins.Value < cost then return end
	stats.Rebirths.Value += 1
	stats.Coins.Value = 0
	player:SetAttribute("Backpack", 0)
	player:SetAttribute("CapacityLevel", 0)
	player:SetAttribute("Capacity", 10)
end

local ACTIONS = { Sell = onSell, Upgrade = onUpgrade, Rebirth = onRebirth }

for _, prompt in workspace:GetDescendants() do
	if prompt:IsA("ProximityPrompt") then
		local action = ACTIONS[prompt.Parent:GetAttribute("Action")]
		if action then
			prompt.Triggered:Connect(action)
		end
	end
end
```
Labels: set `ActionText` ("Sell", "Upgrade") and `ObjectText` on each prompt. A `HoldDuration` of about 1 second on Rebirth stops accidental resets. More prompt tips: Guide - ProximityPrompts.

## 4. Client HUD (LocalScript, display only)
Read values the server already replicates. Never write to them from the client.
```lua
local player = game:GetService("Players").LocalPlayer
local label = script.Parent -- a TextLabel

local function refresh()
	label.Text = ("%d / %d"):format(player:GetAttribute("Backpack") or 0, player:GetAttribute("Capacity") or 0)
end
player:GetAttributeChangedSignal("Backpack"):Connect(refresh)
player:GetAttributeChangedSignal("Capacity"):Connect(refresh)
refresh()
```
Attribute changes replicate, so clients see them right away (Studio docs, Instance attributes). For UI animation, see Guide - Tweening UI.

## 5. What to add next (in order)
1. **Saving**: Coins, Rebirths, CapacityLevel. Use Guide - ProfileStore Save System.
2. **Zones**: areas behind walls that need N Rebirths. A new area is the strongest reason to come back.
3. **Pets** that add to `PerClick`: Guide - Pet Follow System. If pets come from paid eggs, read Roblox's **paid random items** policy first (see the genre note).
4. **Game passes**: 2x Coins, +Capacity, auto-collect. **Developer products**: coin packs (handle them in `ProcessReceipt`).
5. **Daily rewards**: Guide - Daily Rewards with DataStore.

## Common mistakes
- Letting the client send "I collected 50". The server must do the math.
- Rebirth costs that grow slower than income. Rebirths become instant and meaningless.
- Selling only at a far-away pad with no shortcut. A "Sell anywhere" pass is a classic, but give free players a reasonable walk.

## Related
- Skill - Game Design
- Skill - Monetization
- Skill - Scripting (Luau)
- Guide - Leaderstats and Leaderboards
- a_simulator_thumbnail_formulas
- [[Deep Dive - Genre Design Breakdown]]
- [[Deep Dives Index]]

## Sources
- https://create.roblox.com/docs/reference/engine/classes/Tool (Activated)
- https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt (Triggered, ActionText, ObjectText, HoldDuration)
- https://create.roblox.com/docs/reference/engine/classes/Instance (SetAttribute, GetAttribute, GetAttributeChangedSignal, GetDescendants; IsA comes from the base Object class)
- https://create.roblox.com/docs/studio/properties (attribute values replicate to clients)
- https://create.roblox.com/docs/reference/engine/classes/Players (GetPlayerFromCharacter, PlayerAdded, PlayerRemoving, LocalPlayer)
- https://create.roblox.com/docs/reference/engine/libraries/math (floor, min)
- https://create.roblox.com/docs/production/monetization/paid-random-items
