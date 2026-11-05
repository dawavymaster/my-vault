--!strict
--[[
	PetView (StarterPlayerScripts.Views) - client view class, not a Controller.
	Draws ONE player's equipped pets as floating rarity-coloured blobs with eyes, in an arc beside
	them. Driven only by the player's replicated "PetRarities" attribute (comma-separated rarities,
	set by PetService), so it works for the local player and everyone else.
	Standards: System/Luau-Architecture §1.4, System/Memory-Management (view Maid + pets Maid;
	rebuilt on change, cleaned on character removal / Destroy), Engineering-Rules §21 (≤ 9 pets × 3 parts).
]]

local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local RADIUS = 6
local HEIGHT = 3
local BOB = 0.5
local LERP_SPEED = 10
local GLOWING: { [string]: boolean } = { Epic = true, Legendary = true, Exclusive = true }

type Follower = { body: Part, eyes: { Part }, cf: CFrame }

type Fields = {
	_maid: Maid.Maid,
	_petMaid: Maid.Maid,
	_player: Player,
	_rarities: { Pet.Rarity },
	_visible: boolean,
}

local PetView = {}
PetView.__index = PetView

export type PetView = typeof(setmetatable({} :: Fields, PetView))

-- Public interface for owners in other modules (class types do not unify across modules).
export type Handle = {
	Destroy: (self: Handle) -> (),
	SetVisible: (self: Handle, visible: boolean) -> (),
	GetRootPosition: (self: Handle) -> Vector3?,
}

-- "Rare,Common,Epic" -> { "Rare", "Common", "Epic" } (unknown names and extras dropped).
function PetView.parse(value: unknown): { Pet.Rarity }
	local out: { Pet.Rarity } = {}
	if typeof(value) ~= "string" then
		return out
	end
	for name in string.gmatch(value, "[^,]+") do
		if Pet.isRarity(name) and #out < Pet.ABS_MAX_SLOTS then
			table.insert(out, name)
		end
	end
	return out
end

function PetView.new(player: Player): Handle
	local self: Fields = { _maid = Maid.new(), _petMaid = Maid.new(), _player = player, _rarities = {}, _visible = true }
	local view = setmetatable(self, PetView)
	local function read()
		view._rarities = PetView.parse(player:GetAttribute("PetRarities"))
		view:_rebuild()
	end
	view._maid:Give(player:GetAttributeChangedSignal("PetRarities"):Connect(read))
	view._maid:Give(player.CharacterAdded:Connect(function()
		view:_rebuild()
	end))
	view._maid:Give(player.CharacterRemoving:Connect(function()
		view._petMaid:Clean()
	end))
	view._maid:Give(function()
		view._petMaid:Clean()
	end)
	read()
	return (view :: any) :: Handle
end

function PetView.Destroy(self: PetView)
	self._maid:Clean()
end

function PetView.SetVisible(self: PetView, visible: boolean)
	if visible ~= self._visible then
		self._visible = visible
		self:_rebuild()
	end
end

local function makePart(size: Vector3, color: Color3, shape: Enum.PartType): Part
	local p = Instance.new("Part")
	p.Shape = shape
	p.Size = size
	p.Color = color
	p.Anchored = true
	p.CanCollide = false
	p.CanQuery = false
	p.CanTouch = false
	p.CastShadow = false
	p.Material = Enum.Material.SmoothPlastic
	return p
end

function PetView._rebuild(self: PetView)
	self._petMaid:Clean()
	local character = self._player.Character
	if not character or not self._visible or #self._rarities == 0 then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = `Pets_{self._player.UserId}`
	local followers: { Follower } = {}
	for _, rarity in self._rarities do
		local body = makePart(Vector3.new(2.4, 2.4, 2.4), Pet.get(rarity).color, Enum.PartType.Ball)
		if GLOWING[rarity] then
			body.Material = Enum.Material.Neon
		end
		body.Parent = folder
		local eyes: { Part } = {}
		for _ = 1, 2 do
			local eye = makePart(Vector3.new(0.45, 0.45, 0.45), Color3.new(0, 0, 0), Enum.PartType.Ball)
			eye.Parent = folder
			table.insert(eyes, eye)
		end
		table.insert(followers, { body = body, eyes = eyes, cf = CFrame.new() })
	end
	folder.Parent = workspace
	self._petMaid:Give(folder)

	local t = 0
	self._petMaid:Give(RunService.Heartbeat:Connect(function(dt: number)
		t += dt
		local root = character:FindFirstChild("HumanoidRootPart")
		if not (root and root:IsA("BasePart")) then
			return -- streamed out or respawning
		end
		local rootCf = root.CFrame
		local n = #followers
		local alpha = 1 - math.exp(-LERP_SPEED * dt)
		for i, f in followers do
			-- Arc from the player's right, around the back, to the left.
			local angle = math.rad(-70 + (if n > 1 then (i - 1) / (n - 1) else 0.5) * 140)
			local offset = Vector3.new(math.sin(angle) * RADIUS, HEIGHT + math.sin(t * 3 + i) * BOB, math.cos(angle) * RADIUS)
			local pos = rootCf:PointToWorldSpace(offset)
			local target = CFrame.lookAlong(pos, rootCf.LookVector)
			f.cf = if f.cf.Position.Magnitude < 1e-3 then target else f.cf:Lerp(target, alpha)
			f.body.CFrame = f.cf
			f.eyes[1].CFrame = f.cf * CFrame.new(-0.45, 0.3, -1.05)
			f.eyes[2].CFrame = f.cf * CFrame.new(0.45, 0.3, -1.05)
		end
	end))
end

-- Character root position (for distance culling); nil when absent or streamed out.
function PetView.GetRootPosition(self: PetView): Vector3?
	local character = self._player.Character
	local root = character and character:FindFirstChild("HumanoidRootPart")
	return if root and root:IsA("BasePart") then root.Position else nil
end

return PetView
