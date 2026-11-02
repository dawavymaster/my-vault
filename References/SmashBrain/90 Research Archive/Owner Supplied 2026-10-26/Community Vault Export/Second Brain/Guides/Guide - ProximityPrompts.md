> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - ProximityPrompts

**Use this for:** "Press E to open/buy/talk/pick up". It works on keyboard, gamepad and touch with no UI code.

## Steps
1. Insert a **ProximityPrompt** into a Part or Attachment (that's where it shows).
2. Set the properties:
   - `ActionText` ("Open") and `ObjectText` ("Chest")
   - `KeyboardKeyCode` (default E)
   - `HoldDuration` (seconds to hold; 0 = tap)
   - `MaxActivationDistance` (studs)
   - `RequiresLineOfSight`
   - `ClickablePrompt`
3. Handle `prompt.Triggered` in a **server Script**. It passes the player who triggered it.

## Code (server)
```lua
local prompt = script.Parent.ProximityPrompt -- inside the chest part
local COOLDOWN = 10
local opened: { [Player]: number } = {}

prompt.Triggered:Connect(function(player)
	-- exploiters can fire prompts from any distance: re-check range
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not root or (root.Position - script.Parent.Position).Magnitude > prompt.MaxActivationDistance + 2 then return end
	local now = os.clock()
	if opened[player] and now - opened[player] < COOLDOWN then return end
	opened[player] = now
	player.leaderstats.Coins.Value += 25
end)
```

## Many prompts, one script
Tag the parts with CollectionService, or use `ProximityPromptService.PromptTriggered:Connect(function(prompt, player) ... end)` and branch on `prompt.Name` or an attribute.

## Gotchas
- Official security note: exploiters can trigger prompts at **any range and frequency**, so validate distance and cooldowns on the server.
- `Enabled = false` hides the prompt for everyone. To hide it for one player, change it from a LocalScript, or set `Style = Custom` and build your own UI.
- `PromptButtonHoldBegan` / `PromptButtonHoldEnded` let you show progress or sounds while holding.
- If the prompt doesn't appear: its parent part may be inside a model that isn't streamed in, `RequiresLineOfSight` may be blocked by the part itself (move it to an Attachment), or `MaxActivationDistance` is too small.

## Official / source docs
- https://create.roblox.com/docs/ui/proximity-prompts

## Related notes
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - Tools and Combat Hitboxes]]
- [[Guide - Pet Follow System]]

## Skills
- Skill - UI and GUI
- Skill - Scripting (Luau)
- Skill - Security and Anti-Exploit

## In my existing vault
- ProximityPrompts
- ProximityPromptService
- ProximityPrompt Hold
- ProximityPrompt Line of Sight

Back to Second Brain Home
