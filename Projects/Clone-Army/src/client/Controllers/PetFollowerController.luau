--!strict
--[[
	PetFollowerController (StarterPlayerScripts.Controllers)
	Draws the local player's equipped pets as floating rarity-coloured blobs with eyes, in an arc
	beside the player. Visual only; driven by the server's PetsChanged (display copy).
	Standards: System/Luau-Architecture, System/Memory-Management (pets + Heartbeat in _petMaid,
	rebuilt on every change; cleaned on character removal), Engineering-Rules §21 (≤ 8 pets × 3 parts).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local RADIUS = 6
local HEIGHT = 3
local BOB = 0.5
local LERP_SPEED = 10

type Follower = { body: Part, eyes: { Part }, cf: CFrame }

type Fields = {
	_maid: Maid.Maid,
	_petMaid: Maid.Maid,
	_player: Player,
	_rarities: { Pet.Rarity }, -- equipped pets' rarities, in slot order
}

local PetFollowerController = {}
PetFollowerController.__index = PetFollowerController

export type PetFollowerController = typeof(setmetatable({} :: Fields, PetFollowerController))

function PetFollowerController.new(): PetFollowerController
	local self: Fields = { _maid = Maid.new(), _petMaid = Maid.new(), _player = Players.LocalPlayer, _rarities = {} }
	return setmetatable(self, PetFollowerController)
end

function PetFollowerController.Init(_self: PetFollowerController) end

function PetFollowerController.Start(self: PetFollowerController)
	local changed = Remotes.waitFor("PetsChanged")
	if changed then
		self._maid:Give(changed.OnClientEvent:Connect(function(payload: unknown)
			self:_onInventory(payload)
		end))
	end
	-- Initial pull: the first PetsChanged push may predate this connection.
	local getPets = Remotes.waitForFunction("GetPets")
	if getPets then
		local ok, inventory = pcall(getPets.InvokeServer, getPets)
		if ok then
			self:_onInventory(inventory)
		end
	end
	self._maid:Give(self._player.CharacterAdded:Connect(function()
		self:_rebuild()
	end))
	self._maid:Give(self._player.CharacterRemoving:Connect(function()
		self._petMaid:Clean()
	end))
	self._maid:Give(function()
		self._petMaid:Clean()
	end)
end

function PetFollowerController.Destroy(self: PetFollowerController)
	self._maid:Clean()
end

function PetFollowerController._onInventory(self: PetFollowerController, payload: unknown)
	if typeof(payload) ~= "table" then
		return
	end
	local p = payload :: any
	if typeof(p.pets) ~= "table" or typeof(p.equipped) ~= "table" then
		return
	end
	local byId: { [string]: Pet.Rarity } = {}
	for _, e in p.pets do
		if typeof(e) == "table" and typeof(e.id) == "string" and Pet.isRarity(e.rarity) then
			byId[e.id] = e.rarity
		end
	end
	local rarities: { Pet.Rarity } = {}
	for _, id in p.equipped do
		local r = if typeof(id) == "string" then byId[id] else nil
		if r and #rarities < Pet.ABS_MAX_SLOTS then
			table.insert(rarities, r)
		end
	end
	self._rarities = rarities
	self:_rebuild()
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

function PetFollowerController._rebuild(self: PetFollowerController)
	self._petMaid:Clean()
	local character = self._player.Character
	if not character or #self._rarities == 0 then
		return
	end
	local folder = Instance.new("Folder")
	folder.Name = `Pets_{self._player.UserId}`
	local followers: { Follower } = {}
	for _, rarity in self._rarities do
		local info = Pet.get(rarity)
		local body = makePart(Vector3.new(2.4, 2.4, 2.4), info.color, Enum.PartType.Ball)
		if rarity == "Legendary" or rarity == "Epic" then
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
			return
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

return PetFollowerController.new()
