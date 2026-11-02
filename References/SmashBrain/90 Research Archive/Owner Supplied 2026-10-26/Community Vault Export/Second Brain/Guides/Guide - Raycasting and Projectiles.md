> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Raycasting and Projectiles

**Use this for:** guns, lasers, line-of-sight checks, "what's under my feet", and fast projectiles that shouldn't tunnel through walls.

## Steps
1. Build a ray from an **origin** and a **direction**. The direction's length *is* the ray's length: `direction = (target - origin).Unit * range`. Max length is 15,000 studs.
2. Make a `RaycastParams.new()`:
   - `FilterDescendantsInstances = { shooterCharacter }`
   - `FilterType = Enum.RaycastFilterType.Exclude` (or `Include` to only hit a whitelist)
   - `IgnoreWater = true`, optional `CollisionGroup = "Bullets"`
3. Call `workspace:Raycast(origin, direction, params)`. It returns a **RaycastResult** or `nil` (nothing hit).
4. Read `result.Instance`, `result.Position`, `result.Normal`, `result.Material`, `result.Distance`.
5. For thick bullets or melee sweeps use `workspace:Spherecast(origin, radius, direction, params)` or `workspace:Blockcast(cframe, size, direction, params)`. They return the same RaycastResult.
6. **Projectiles with travel time:** step the bullet yourself each frame and raycast from the last position to the new one, so a fast bullet can't skip past a thin wall between frames.
7. **Who decides the hit:** the client fires a RemoteEvent with the aim direction. The **server** re-casts from the character's real position and applies damage (see [[Guide - RemoteEvent Security and Server Validation]]).

## Code (server: hitscan from a remote, with checks)
```lua
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Workspace = game:GetService("Workspace")

local fireRemote = ReplicatedStorage:WaitForChild("FireGun") -- RemoteEvent
local RANGE, DAMAGE, COOLDOWN = 300, 20, 0.25
local lastShot: { [Player]: number } = {}

fireRemote.OnServerEvent:Connect(function(player, aimDir)
	if typeof(aimDir) ~= "Vector3" or aimDir.Magnitude < 0.5 then return end
	local now = os.clock()
	if lastShot[player] and now - lastShot[player] < COOLDOWN then return end
	lastShot[player] = now

	local char = player.Character
	local head = char and char:FindFirstChild("Head")
	if not head then return end

	local params = RaycastParams.new()
	params.FilterType = Enum.RaycastFilterType.Exclude
	params.FilterDescendantsInstances = { char }
	params.IgnoreWater = true

	local result = Workspace:Raycast(head.Position, aimDir.Unit * RANGE, params)
	if not result then return end
	local model = result.Instance:FindFirstAncestorOfClass("Model")
	local hum = model and model:FindFirstChildOfClass("Humanoid")
	if hum and hum.Health > 0 then
		hum:TakeDamage(DAMAGE)
	end
end)
```

## Code (stepped projectile, no tunnelling)
```lua
local RunService = game:GetService("RunService")
local Workspace = game:GetService("Workspace")

local GRAVITY = Vector3.new(0, -Workspace.Gravity, 0)

local function launch(origin: Vector3, velocity: Vector3, params: RaycastParams, onHit)
	local pos, vel, alive = origin, velocity, 0
	local conn
	conn = RunService.Heartbeat:Connect(function(dt)
		alive += dt
		local nextVel = vel + GRAVITY * dt
		local step = (vel + nextVel) * 0.5 * dt -- average velocity this frame
		local result = Workspace:Raycast(pos, step, params)
		if result or alive > 5 then
			conn:Disconnect()
			if result then onHit(result) end
			return
		end
		pos, vel = pos + step, nextVel
	end)
end
```
Move a visual part to `pos` on the client (or a Beam/Trail, see [[Guide - Beam and Trail VFX]]); keep the hit logic on the server.

## Gotchas
- `nil` result means **no hit**. Always check before reading `.Instance`.
- Forgot to exclude the shooter: the ray hits your own arm or tool. Add the character (and the tool) to `FilterDescendantsInstances`.
- Parts with `CanQuery = false` are invisible to raycasts (good for invisible walls and hitbox helpers). `CanCollide = false` alone does **not** stop a ray.
- With StreamingEnabled, a client ray can miss parts that haven't streamed in; low-detail streaming "imposter" models are never hit. Do authoritative raycasts on the server.
- `Spherecast` / `Blockcast` don't detect parts the shape **starts inside**. Use `GetPartsInPart` / `GetPartBoundsInRadius` for that.
- Don't trust a hit position the client sends. Accept an aim **direction**, then cast on the server.

## Official / source docs
- https://create.roblox.com/docs/workspace/raycasting
- https://create.roblox.com/docs/reference/engine/classes/WorldRoot
- https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams

## Related notes
- [[Guide - Tools and Combat Hitboxes]]
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - Beam and Trail VFX]]
- [[Guide - NPC Pathfinding Patrol and Chase]]
- [[Reference - Common Bugs and Fixes]]

## Skills
- Skill - Scripting (Luau)
- Skill - Networking and Client-Server
- Skill - Security and Anti-Exploit

## In my existing vault
- Raycasting with WorldRoot Raycast
- RaycastParams
- Spatial Queries GetPartBoundsInBox and Radius
- Cooldown Checks

Back to Second Brain Home
