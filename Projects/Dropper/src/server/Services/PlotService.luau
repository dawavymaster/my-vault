--!strict
--[[
	PlotService (ServerScriptService.Services)
	Finds every plot tagged "DropperPlot" (CollectionService), gives each player a free one
	once their profile has loaded, moves their character there, and frees it on leave.

	Standards: System/Luau-Architecture (Service, Init/Start), System/Memory-Management
	(per-player Maid cleaned on PlayerRemoving; plot owner attributes reset).
	References: SmashBrain "Tycoon Plot Layout and Plot Assignment" (claim on join, free on leave),
	LihFolk "Tycoon Plots and Droppers End to End" §5.1–5.2 (assign only after load; no plot = visitor).
	Copied from Templates/Luau-Service-Boilerplate.luau.

	Required plot layout (see README "Map setup"):
	  Plot (Model, tag DropperPlot)
	    Dropper (Model)    -> contains an Attachment named DropPoint
	    Conveyor (Part)    -> Attachments BeltStart and BeltEnd
	    CollectZone (Part)
	    Spawn (Part)       -> optional, where the owner appears
	    Sign (Part)        -> optional, SurfaceGui > TextLabel "Owner"
]]

local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local log = Logger.new("PlotService")

local FREE_SIGN_TEXT = "Free plot"

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

-- Geometry the server needs for ball timing. Read once; plots never move.
export type PlotInfo = {
	model: Model,
	beltLength: number, -- studs from BeltStart to BeltEnd
	spawnPart: BasePart?,
	ownerLabel: TextLabel?,
}

type Fields = {
	_maid: Maid.Maid,
	_plots: { PlotInfo }, -- in name order, so Plot1 fills first
	_owners: { [Model]: Player },
	_byPlayer: { [Player]: PlotInfo },
	_playerMaids: { [Player]: Maid.Maid },
}

local PlotService = {}
PlotService.__index = PlotService

export type PlotService = typeof(setmetatable({} :: Fields, PlotService))

function PlotService.new(): PlotService
	local self: Fields = {
		_maid = Maid.new(),
		_plots = {},
		_owners = {},
		_byPlayer = {},
		_playerMaids = {},
	}
	return setmetatable(self, PlotService)
end

--------------------------------------------------------------------------------
-- Plot discovery
--------------------------------------------------------------------------------

-- Returns nil (and logs why) if the model is missing a required part.
local function readPlot(model: Instance): PlotInfo?
	if not model:IsA("Model") then
		return nil
	end
	local dropper = model:FindFirstChild("Dropper")
	local dropPoint = dropper and dropper:FindFirstChild("DropPoint", true)
	local conveyor = model:FindFirstChild("Conveyor")
	local beltStart = conveyor and conveyor:FindFirstChild("BeltStart")
	local beltEnd = conveyor and conveyor:FindFirstChild("BeltEnd")
	local collect = model:FindFirstChild("CollectZone")
	if
		not (dropPoint and dropPoint:IsA("Attachment"))
		or not (beltStart and beltStart:IsA("Attachment"))
		or not (beltEnd and beltEnd:IsA("Attachment"))
		or not (collect and collect:IsA("BasePart"))
	then
		log:Warn("readPlot", `Plot '{model:GetFullName()}' is missing DropPoint/BeltStart/BeltEnd/CollectZone`, "GEN_001")
		return nil
	end

	local spawnPart = model:FindFirstChild("Spawn")
	local sign = model:FindFirstChild("Sign")
	local label = sign and sign:FindFirstChild("Owner", true)
	return {
		model = model,
		beltLength = (beltEnd.WorldPosition - beltStart.WorldPosition).Magnitude,
		spawnPart = if spawnPart and spawnPart:IsA("BasePart") then spawnPart else nil,
		ownerLabel = if label and label:IsA("TextLabel") then label else nil,
	}
end

local function setOwnerVisuals(info: PlotInfo, player: Player?)
	info.model:SetAttribute("OwnerUserId", if player then player.UserId else nil)
	if info.ownerLabel then
		info.ownerLabel.Text = if player then `{player.DisplayName}'s Dropper` else FREE_SIGN_TEXT
	end
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function PlotService.Init(self: PlotService)
	for _, model in CollectionService:GetTagged(Config.PLOT_TAG) do
		local info = readPlot(model)
		if info then
			table.insert(self._plots, info)
			setOwnerVisuals(info, nil)
		end
	end
	table.sort(self._plots, function(a, b)
		return a.model.Name < b.model.Name
	end)
	if #self._plots == 0 then
		log:Warn("Init", `No valid plots tagged '{Config.PLOT_TAG}' found`, "GEN_001")
	end
end

function PlotService.Start(self: PlotService)
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:Release(player)
	end))
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Claims the first free plot. nil when all are taken (the player is a visitor).
function PlotService.Assign(self: PlotService, player: Player): PlotInfo?
	local existing = self._byPlayer[player]
	if existing then
		return existing
	end
	for _, info in self._plots do
		if not self._owners[info.model] then
			self._owners[info.model] = player
			self._byPlayer[player] = info
			setOwnerVisuals(info, player)
			self:_bindCharacter(player, info)
			return info
		end
	end
	player:SetAttribute("DropperStatus", "NoPlot")
	return nil
end

function PlotService.GetPlot(self: PlotService, player: Player): PlotInfo?
	return self._byPlayer[player]
end

-- Frees the plot and clears everything held for the player.
function PlotService.Release(self: PlotService, player: Player)
	local info = self._byPlayer[player]
	self._byPlayer[player] = nil
	if info then
		self._owners[info.model] = nil
		setOwnerVisuals(info, nil)
	end
	local maid = self._playerMaids[player]
	self._playerMaids[player] = nil
	if maid then
		maid:Clean()
	end
end

--------------------------------------------------------------------------------
-- Character placement
--------------------------------------------------------------------------------

function PlotService._bindCharacter(self: PlotService, player: Player, info: PlotInfo)
	local spawnPart = info.spawnPart
	if not spawnPart then
		return
	end
	local maid = Maid.new()
	self._playerMaids[player] = maid

	local function place(character: Model)
		-- Wait for the root so PivotTo moves the whole rig.
		character:WaitForChild("HumanoidRootPart", 5)
		if character.Parent then
			character:PivotTo(spawnPart.CFrame + Vector3.new(0, 4, 0))
		end
	end
	maid:Give(player.CharacterAdded:Connect(place))
	if player.Character then
		task.spawn(place, player.Character)
	end
end

return PlotService.new()
