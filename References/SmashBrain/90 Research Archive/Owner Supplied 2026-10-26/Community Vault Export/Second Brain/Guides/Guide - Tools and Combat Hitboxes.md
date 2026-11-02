> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Tools and Combat Hitboxes

**Use this for:** swords, punches, M1 combos, any melee weapon.

## Tool basics (official)
- A `Tool` in **StarterPack** goes into every player's backpack. With `RequiresHandle = true` (default) it needs a part named exactly **`Handle`**, which attaches to the right hand.
- No handle (fists, spells)? Set `RequiresHandle = false`.
- `Tool.Activated` fires on click/tap while equipped. `Equipped` / `Unequipped` are for animations and UI. `ManualActivationOnly = true` stops clicks from activating it (you call `tool:Activate()` yourself).
- A **Script** inside the Tool runs on the server; a **LocalScript** inside it runs for the owner.

## Hitbox choice
| Method | Use when | Notes |
|---|---|---|
| `workspace:GetPartBoundsInBox` | most melee | one query at the moment of the swing; simple and reliable |
| `workspace:Raycast` | guns, lasers, lunges | precise line; cheap |
| `Touched` on the blade | quick prototypes only | unreliable at speed, fires many times, easy to exploit |

## Code (server Script inside the Tool)
```lua
local tool = script.Parent
local DAMAGE, COOLDOWN, RANGE = 15, 0.6, Vector3.new(5, 5, 6)
local lastSwing = 0

tool.Activated:Connect(function()
	local char = tool.Parent
	local hum = char and char:FindFirstChildOfClass("Humanoid")
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not (hum and root) or hum.Health <= 0 then return end

	local now = os.clock()
	if now - lastSwing < COOLDOWN then return end -- server-side cooldown
	lastSwing = now

	-- box 3 studs in front of the player
	local boxCFrame = root.CFrame * CFrame.new(0, 0, -3)
	local params = OverlapParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { char }

	local hitHumanoids = {}
	for _, part in workspace:GetPartBoundsInBox(boxCFrame, RANGE, params) do
		local targetHum = part.Parent:FindFirstChildOfClass("Humanoid")
		if targetHum and targetHum.Health > 0 and not hitHumanoids[targetHum] then
			hitHumanoids[targetHum] = true -- each target hit once per swing
			targetHum:TakeDamage(DAMAGE)
		end
	end
end)
```

## Making it feel good without trusting the client
- Play the swing animation and sound in a LocalScript right away (instant feedback), but let the **server** decide hits like above.
- For fast combat you can do the hitbox on the client and send the target to the server, but then the server **must** re-check distance (`(root.Position - targetRoot.Position).Magnitude <= 8`), cooldown, that the target is alive, and that the attacker is alive. See [[Guide - RemoteEvent Security and Server Validation]].
- Use `Humanoid:TakeDamage()` (respects ForceFields) rather than setting Health directly.
- Visualise hitboxes while testing: spawn a transparent, anchored, CanCollide-off part with the same CFrame/size, and `Debris:AddItem(part, 0.2)`.

## Official / source docs
- https://create.roblox.com/docs/players/tools
- ~~https://create.roblox.com/docs/workspace/spatial-query~~ dead link; use https://create.roblox.com/docs/workspace/raycasting and https://create.roblox.com/docs/workspace/collisions (checked 2026-10, source: https://create.roblox.com/docs/workspace/raycasting)
- https://create.roblox.com/docs/scripting/security/security-tactics

## Related notes
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - ProximityPrompts]]

## Skills
- Skill - Scripting (Luau)
- Skill - Security and Anti-Exploit
- Skill - Animation
- Skill - Networking and Client-Server

## In my existing vault
- Tools
- Spatial Queries GetPartBoundsInBox and Radius
- OverlapParams
- Raycasting with WorldRoot Raycast
- RaycastParams
- Humanoid Health
- Cooldown Checks
- Animator and AnimationTrack

Back to Second Brain Home
