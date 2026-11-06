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
	    DrillSlots (Folder) -> DrillSlot_1..4 (Model, attribute SlotIndex)
	                           each: Pad (Part), Drill (Model with Attachment DropPoint),
	                           Rail (Part with Attachments RailStart / RailEnd; slots 2-4 feed BeltStart)
	    Dropper (Model)    -> LEGACY fallback for slot 1 when DrillSlots is missing (hand-built maps)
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

-- One drill pad. feedLength = studs of side rail from the drop landing point to BeltStart (0 for slot 1).
export type SlotInfo = {
	index: number,
	model: Instance, -- DrillSlot_<i> (or the legacy Dropper)
	feedLength: number,
}

-- Geometry the server needs for ball timing. Read once; plots never move.
export type PlotInfo = {
	model: Model,
	slots: { [number]: SlotInfo }, -- by slot index; slot 1 always present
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
	local conveyor = model:FindFirstChild("Conveyor")
	local beltStart = conveyor and conveyor:FindFirstChild("BeltStart")
	local beltEnd = conveyor and conveyor:FindFirstChild("BeltEnd")
	local collect = model:FindFirstChild("CollectZone")
	-- Drill slots: DrillSlots > DrillSlot_<i>, each with a DropPoint; slots with a Rail feed BeltStart.
	local slots: { [number]: SlotInfo } = {}
	local folder = model:FindFirstChild("DrillSlots")
	for i = 1, Config.MAX_DRILL_SLOTS do
		local slot = folder and folder:FindFirstChild(`DrillSlot_{i}`)
		local drop = slot and slot:FindFirstChild("DropPoint", true)
		if slot and drop and drop:IsA("Attachment") then
			local rail = slot:FindFirstChild("Rail")
			local railStart = rail and rail:FindFirstChild("RailStart")
			local railEnd = rail and rail:FindFirstChild("RailEnd")
			local feed = if railStart and railStart:IsA("Attachment") and railEnd and railEnd:IsA("Attachment")
				then (railEnd.WorldPosition - railStart.WorldPosition).Magnitude
				else 0
			slots[i] = { index = i, model = slot, feedLength = feed }
		end
	end
	if not slots[1] then -- legacy single-dropper plot
		local dropper = model:FindFirstChild("Dropper")
		local drop = dropper and dropper:FindFirstChild("DropPoint", true)
		if dropper and drop and drop:IsA("Attachment") then
			slots[1] = { index = 1, model = dropper, feedLength = 0 }
		end
	end

	if
		not slots[1]
		or not (beltStart and beltStart:IsA("Attachment"))
		or not (beltEnd and beltEnd:IsA("Attachment"))
		or not (collect and collect:IsA("BasePart"))
	then
		log:Warn("readPlot", `Plot '{model:GetFullName()}' is missing DrillSlot_1/BeltStart/BeltEnd/CollectZone`, "GEN_001")
		return nil
	end

	local spawnPart = model:FindFirstChild("Spawn")
	local sign = model:FindFirstChild("Sign")
	local label = sign and sign:FindFirstChild("Owner", true)
	return {
		model = model,
		slots = slots,
		beltLength = (beltEnd.WorldPosition - beltStart.WorldPosition).Magnitude,
		spawnPart = if spawnPart and spawnPart:IsA("BasePart") then spawnPart else nil,
		ownerLabel = if label and label:IsA("TextLabel") then label else nil,
	}
end

-- Pad visuals + the replicated "OwnedSlots" attribute ("1,2") the owner's client builds prompts from.
-- Display only: the server decides ownership from the profile, never from this attribute.
local function applySlotVisuals(info: PlotInfo, owned: { number })
	local isOwned: { [number]: boolean } = {}
	for _, i in owned do
		isOwned[i] = true
	end
	info.model:SetAttribute("OwnedSlots", table.concat(owned, ","))
	for index, slot in info.slots do
		slot.model:SetAttribute("Owned", isOwned[index] == true)
		local drill = slot.model:FindFirstChild("Drill")
		if drill then
			for _, part in drill:GetDescendants() do
				if part:IsA("BasePart") then
					part.Transparency = if isOwned[index] then 0 else 0.8
				end
			end
		end
	end
end

local function setOwnerVisuals(info: PlotInfo, player: Player?)
	info.model:SetAttribute("OwnerUserId", if player then player.UserId else nil)
	if info.ownerLabel then
		info.ownerLabel.Text = if player then `{player.DisplayName}'s Dropper` else FREE_SIGN_TEXT
	end
	if not player then
		applySlotVisuals(info, Config.defaultDrillSlots()) -- a freed plot shows only the free drill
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

-- Shows which drill pads the owner has bought (DropperService calls this after every change).
function PlotService.SetOwnedSlots(_self: PlotService, info: PlotInfo, owned: { number })
	applySlotVisuals(info, owned)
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
