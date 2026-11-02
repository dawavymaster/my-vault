> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Pet Follow System

**Two approaches:**
- **A. Physics (AlignPosition + AlignOrientation)**: simplest. The pet is a physical part that smoothly chases a point behind the player. Good for 1 to 3 pets.
- **B. Client-side CFrame**: the server only stores which pets are equipped; each client moves pet models with `PivotTo` every frame. Best for pet sims with many pets (no physics, no replication cost).

## A. Physics follow (server)
```lua
local function attachPet(player: Player, petTemplate: BasePart, slot: number)
	local char = player.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root then return end

	local pet = petTemplate:Clone()
	pet.CanCollide = false
	pet.Massless = true
	pet.Anchored = false
	pet.CFrame = root.CFrame
	pet.Parent = char -- cleans up when the character is removed

	-- target point behind and to the side of the player
	local charAttach = Instance.new("Attachment")
	charAttach.Position = Vector3.new(slot * 3 - 3, 1, 4)
	charAttach.Parent = root
	local petAttach = Instance.new("Attachment")
	petAttach.Parent = pet

	local alignPos = Instance.new("AlignPosition")
	alignPos.Attachment0 = petAttach
	alignPos.Attachment1 = charAttach
	alignPos.Responsiveness = 25
	alignPos.MaxForce = math.huge
	alignPos.Parent = pet

	local alignOri = Instance.new("AlignOrientation")
	alignOri.Attachment0 = petAttach
	alignOri.Attachment1 = charAttach
	alignOri.Responsiveness = 20
	alignOri.Parent = pet

	pet:SetNetworkOwner(player) -- smooth on the owner's screen
end
```

## B. Client-side follow (LocalScript, many pets)
```lua
local RunService = game:GetService("RunService")
local player = game.Players.LocalPlayer
local petsFolder = workspace:WaitForChild("Pets"):WaitForChild(player.Name) -- server puts anchored pet models here

RunService.RenderStepped:Connect(function(dt)
	local root = player.Character and player.Character:FindFirstChild("HumanoidRootPart")
	if not root then return end
	for i, pet in petsFolder:GetChildren() do
		local offset = CFrame.new((i - 2) * 3, 1 + math.sin(os.clock() * 3 + i) * 0.3, 4) -- bob up and down
		local goal = root.CFrame * offset
		pet:PivotTo(pet:GetPivot():Lerp(goal, 1 - 0.0001 ^ dt)) -- frame-rate independent smoothing
	end
end)
```
(Each client can run this for every player's pets so everyone sees them. The models stay anchored on the server.)

## Gotchas
- **Massless** and **CanCollide off** stop the pet from pushing or tripping the player.
- Physics pets with server network ownership look laggy for the owner. Give ownership to the player (A) or go client-side (B).
- Store equipped pets as data (IDs in the profile), not as Instances. Rebuild the models on `CharacterAdded`.
- Pet hatching/eggs: the server rolls the random result with weights; the client only plays the animation.

## Official / source docs
- https://create.roblox.com/docs/physics/constraints/align-position
- https://create.roblox.com/docs/physics/constraints/align-orientation
- https://create.roblox.com/docs/physics/network-ownership

## Related notes
- [[Guide - ProfileStore Save System]]
- [[Guide - ProximityPrompts]]

## Skills
- Skill - Game Design
- Skill - Player Movement and Character Controllers
- Skill - Performance

## In my existing vault
- AlignPosition and AlignOrientation
- Network Ownership of Parts
- Pet Collection Genre
- Pet Equip and Fuse Systems
- CollectionService

Back to Second Brain Home
