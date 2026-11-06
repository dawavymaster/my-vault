--!strict
--[[
	ResearchService (ServerScriptService.Services)
	Research Tech Tree: one-time nodes bought with Research Data, each with an optional prerequisite
	(DropperConfig.ResearchTree). The server owns everything; the client only asks and displays.

	Profile:  profile.unlockedResearch  set { [nodeId] = true }  (O(1) lookups, saved by DataService)
	Effects:  derived by DropperConfig.researchStats(unlocked) = base config + owned nodes, then
	          pushed as ABSOLUTE values (HeatService:SetResearch, ForgeService:SetMaxTier), so
	          re-applying on load or after every purchase can never stack a bonus twice.
	          ThermalVents -> Max Heat · AutomatedCooling -> heat decay · AlloyBlueprints -> tier-5
	          merges · SupernovaProtocol -> Rebirth (HasResearch / CanRebirth for other services).

	Remotes (DropperNet, same folder as BuyUpgrade):
	  PurchaseResearchNode (nodeId) -> (success, message)
	  GetResearchTree ()            -> ResearchTreeState? (per-node Owned/Purchasable/Unaffordable/Locked)

	Race safety: check and apply happen in ONE block with no yield, and Luau runs one thread at a
	time, so two rapid requests cannot both pass the "enough Research Data" check. A per-player
	cooldown also drops request spam before any work, and a busy flag guards the block in case a
	yield is ever added to it. The DataStore save is spawned AFTER the profile change.

	Standards: System/Security-Standards (remote args typed unknown, type + existence checked first,
	per-player cooldown, check + apply without yields), System/DataStore-Protocol (only DataService
	saves; this service mutates the live profile), System/Memory-Management (per-player tables
	cleared on PlayerRemoving), System/Luau-Architecture (Init creates remotes, Start connects).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local DataService = require(script.Parent:WaitForChild("DataService"))
local DropperService = require(script.Parent:WaitForChild("DropperService"))
local ForgeService = require(script.Parent:WaitForChild("ForgeService"))
local HeatService = require(script.Parent:WaitForChild("HeatService"))

local log = Logger.new("ResearchService")

local PURCHASE_COOLDOWN = 0.25 -- seconds between purchase requests per player
local STATE_COOLDOWN = 0.25 -- seconds between tree-state requests per player
local MAX_ID_LENGTH = 64

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Fields = {
	_maid: Maid.Maid,
	_lastPurchase: { [Player]: number },
	_lastState: { [Player]: number },
	_busy: { [Player]: boolean },
	_purchaseRemote: RemoteFunction?,
	_stateRemote: RemoteFunction?,
}

local ResearchService = {}
ResearchService.__index = ResearchService

export type ResearchService = typeof(setmetatable({} :: Fields, ResearchService))

function ResearchService.new(): ResearchService
	local self: Fields = {
		_maid = Maid.new(),
		_lastPurchase = {},
		_lastState = {},
		_busy = {},
		_purchaseRemote = nil,
		_stateRemote = nil,
	}
	return setmetatable(self, ResearchService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function ResearchService.Init(self: ResearchService)
	self._purchaseRemote = Remotes.createFunction("PurchaseResearchNode")
	self._stateRemote = Remotes.createFunction("GetResearchTree")

	-- Apply owned nodes as soon as the profile exists (HeatService/ForgeService keep the values
	-- until the plot is set up, so callback order does not matter).
	DataService:OnProfileLoaded(function(player: Player, profile: DataService.Profile)
		self:_apply(player, profile)
	end)
end

function ResearchService.Start(self: ResearchService)
	local purchaseRemote = self._purchaseRemote :: RemoteFunction
	local stateRemote = self._stateRemote :: RemoteFunction

	purchaseRemote.OnServerInvoke = function(player: Player, nodeId: unknown): (boolean, string)
		return self:_onPurchaseRequest(player, nodeId)
	end
	stateRemote.OnServerInvoke = function(player: Player): Remotes.ResearchTreeState?
		local clock = os.clock()
		if clock - (self._lastState[player] or 0) < STATE_COOLDOWN then
			return nil -- spam: the client keeps its last copy
		end
		self._lastState[player] = clock
		return self:GetTreeState(player)
	end
	self._maid:Give(function()
		purchaseRemote.OnServerInvoke = function(): (boolean, string)
			return false, "Research closed"
		end
		stateRemote.OnServerInvoke = function(): nil
			return nil
		end
	end)

	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._lastPurchase[player] = nil
		self._lastState[player] = nil
		self._busy[player] = nil
	end))
end

function ResearchService.Destroy(self: ResearchService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Owned node ids, root first. A fresh array: callers may keep or change it.
function ResearchService.GetUnlockedNodes(_self: ResearchService, player: Player): { Config.ResearchNodeId }
	local profile = DataService:GetProfile(player)
	local out: { Config.ResearchNodeId } = {}
	if profile then
		for _, id in Config.researchOrder() do
			if profile.unlockedResearch[id] then
				table.insert(out, id)
			end
		end
	end
	return out
end

-- For other services (e.g. a future RebirthService: `if ResearchService:HasResearch(p, "SupernovaProtocol")`).
function ResearchService.HasResearch(_self: ResearchService, player: Player, nodeId: Config.ResearchNodeId): boolean
	local profile = DataService:GetProfile(player)
	return profile ~= nil and profile.unlockedResearch[nodeId] == true
end

-- True when any owned node grants Rebirth (Supernova Protocol by default).
function ResearchService.CanRebirth(_self: ResearchService, player: Player): boolean
	local profile = DataService:GetProfile(player)
	return profile ~= nil and Config.researchStats(profile.unlockedResearch).rebirth
end

-- All purchase rules, in order: exists, loaded, not owned, prerequisite owned, affordable.
function ResearchService.CanPurchase(_self: ResearchService, player: Player, nodeId: Config.ResearchNodeId): (boolean, string)
	if not Config.isResearchNode(nodeId) then
		return false, "Unknown research"
	end
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Still loading"
	end
	local node = Config.getResearchNode(nodeId)
	if profile.unlockedResearch[nodeId] then
		return false, "Already researched"
	end
	local required = node.RequiredNode
	if required and not profile.unlockedResearch[required] then
		return false, `Requires {Config.getResearchNode(required).Name}`
	end
	if profile.research < node.Cost then
		return false, "Not enough Research Data"
	end
	return true, "OK"
end

-- Validates, then deducts and unlocks in one non-yielding block, then runs the side effects.
function ResearchService.PurchaseNode(self: ResearchService, player: Player, nodeId: Config.ResearchNodeId): (boolean, string)
	if self._busy[player] then
		return false, "Purchase in progress"
	end
	self._busy[player] = true

	-- BEGIN atomic block: no yields between the check and the write.
	local ok, message = self:CanPurchase(player, nodeId)
	local profile = DataService:GetProfile(player)
	if not ok or not profile then
		self._busy[player] = nil
		return false, message
	end
	local node = Config.getResearchNode(nodeId)
	profile.research -= node.Cost
	profile.unlockedResearch[nodeId] = true
	-- END atomic block.
	self._busy[player] = nil

	-- Side effects (safe to run after: the profile already holds the truth).
	self:_apply(player, profile)
	DropperService:MarkDirty(player) -- refresh the Research Data leaderstat
	DataService:SaveSoon(player) -- persist a rare, valuable change now instead of waiting for autosave
	log:Info("PurchaseNode", `Unlocked {nodeId}`, nil, { userId = player.UserId, cost = node.Cost })
	return true, `{node.Name} researched`
end

-- Per-node state for the client UI. The client renders this; it never decides.
function ResearchService.GetTreeState(_self: ResearchService, player: Player): Remotes.ResearchTreeState?
	local profile = DataService:GetProfile(player)
	if not profile then
		return nil
	end
	local nodes: { [string]: Remotes.ResearchNodeState } = {}
	for _, id in Config.researchOrder() do
		local node = Config.getResearchNode(id)
		local required = node.RequiredNode
		if profile.unlockedResearch[id] then
			nodes[id] = "Owned"
		elseif required and not profile.unlockedResearch[required] then
			nodes[id] = "Locked"
		elseif profile.research >= node.Cost then
			nodes[id] = "Purchasable"
		else
			nodes[id] = "Unaffordable"
		end
	end
	return { research = profile.research, nodes = nodes }
end

--------------------------------------------------------------------------------
-- Internals
--------------------------------------------------------------------------------

-- Remote entry point: rate limit, then type + existence, then the real purchase.
function ResearchService._onPurchaseRequest(self: ResearchService, player: Player, nodeId: unknown): (boolean, string)
	local clock = os.clock()
	if clock - (self._lastPurchase[player] or 0) < PURCHASE_COOLDOWN then
		return false, "Slow down"
	end
	self._lastPurchase[player] = clock

	if typeof(nodeId) ~= "string" or #nodeId > MAX_ID_LENGTH or not Config.isResearchNode(nodeId) then
		log:Warn("_onPurchaseRequest", "Rejected invalid research node id", "NET_101", { userId = player.UserId })
		return false, "Unknown research"
	end
	return self:PurchaseNode(player, nodeId :: string)
end

-- Pushes the effects of every owned node. Idempotent: values are absolute, derived from config.
function ResearchService._apply(_self: ResearchService, player: Player, profile: DataService.Profile)
	local stats = Config.researchStats(profile.unlockedResearch)
	HeatService:SetResearch(player, stats.maxHeat, stats.heatDecay)
	ForgeService:SetMaxTier(player, stats.maxForgeTier)
	player:SetAttribute("CanRebirth", stats.rebirth) -- display only; servers ask HasResearch/CanRebirth
end

return ResearchService.new()
