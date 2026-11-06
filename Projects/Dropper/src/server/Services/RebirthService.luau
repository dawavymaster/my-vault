--!strict
--[[
	RebirthService (ServerScriptService.Services)
	Rebirth: trade the current run for a permanent ore value bonus.
	  Requires  the Supernova Protocol tech-tree node (ResearchService:CanRebirth)
	            and Config.rebirthCost(rebirths) Currency on hand
	  Resets    Currency to 0, every Currency-paid upgrade to level 0 (Combiner Forge included),
	            drill slots back to the defaults ({ 1 }: Slot 1 is re-granted by Config.defaultDrillSlots)
	  Keeps     Research Data, Research-paid upgrades, the tech tree, lifetime earnings (totalEarned),
	            Mining Drones (profile.drones + equippedDrones, levels included) and Scrap
	            (profile.scrap): never touched below, on purpose
	  Reward    rebirths += 1; every ore is worth x Config.rebirthMultiplier(rebirths)

	Remote: Rebirth () -> (success, message). The client sends no values at all: the server reads
	everything from the profile. The check and the reset run in ONE block with no yield, guarded by
	a per-player cooldown, so a double click cannot rebirth twice or spend the same Currency twice.
	After the block: DropperService:RefreshStats (new stats, leaderstats, shop attributes) and
	DataService:SaveSoon (a rebirth is too valuable to wait for the autosave).
	Ores already on the belt keep the value they spawned with (fixed at spawn, as always).

	Standards: System/Security-Standards (no client values trusted, cooldown, check + apply without
	yields), System/DataStore-Protocol (only DataService saves), System/Memory-Management
	(per-player table cleared on PlayerRemoving), System/Luau-Architecture (Init creates the remote).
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
local ResearchService = require(script.Parent:WaitForChild("ResearchService"))

local log = Logger.new("RebirthService")

local REBIRTH_COOLDOWN = 1 -- seconds between rebirth requests per player

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Fields = {
	_maid: Maid.Maid,
	_lastRequest: { [Player]: number },
	_remote: RemoteFunction?,
}

local RebirthService = {}
RebirthService.__index = RebirthService

export type RebirthService = typeof(setmetatable({} :: Fields, RebirthService))

function RebirthService.new(): RebirthService
	local self: Fields = {
		_maid = Maid.new(),
		_lastRequest = {},
		_remote = nil,
	}
	return setmetatable(self, RebirthService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function RebirthService.Init(self: RebirthService)
	self._remote = Remotes.createFunction("Rebirth")
end

function RebirthService.Start(self: RebirthService)
	local remote = self._remote :: RemoteFunction
	remote.OnServerInvoke = function(player: Player): (boolean, string)
		-- Extra arguments from the client are ignored on purpose: nothing about a rebirth is client-chosen.
		local clock = os.clock()
		if clock - (self._lastRequest[player] or 0) < REBIRTH_COOLDOWN then
			return false, "Slow down"
		end
		self._lastRequest[player] = clock
		return self:Rebirth(player)
	end
	self._maid:Give(function()
		remote.OnServerInvoke = function(): (boolean, string)
			return false, "Rebirth closed"
		end
	end)

	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._lastRequest[player] = nil
	end))
end

function RebirthService.Destroy(self: RebirthService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Every rule, in order: loaded, research unlocked, cap, Currency on hand.
function RebirthService.CanRebirth(_self: RebirthService, player: Player): (boolean, string)
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Still loading"
	end
	if not ResearchService:CanRebirth(player) then
		return false, "Requires Supernova Protocol research"
	end
	if profile.rebirths >= Config.MAX_REBIRTHS then
		return false, "Max rebirths reached"
	end
	local cost = Config.rebirthCost(profile.rebirths)
	if profile.currency < cost then
		return false, `Need {Config.formatNumber(cost)} Currency`
	end
	return true, "OK"
end

-- Checks and resets in one non-yielding block, then refreshes stats and saves.
function RebirthService.Rebirth(self: RebirthService, player: Player): (boolean, string)
	-- BEGIN atomic block: no yields between the check and the reset.
	local ok, message = self:CanRebirth(player)
	local profile = DataService:GetProfile(player)
	if not ok or not profile then
		return false, message
	end
	profile.currency = 0
	for _, id in Config.order() do
		if Config.costCurrency(id) == "Currency" then
			profile.upgrades[id] = 0
		end
	end
	-- Drill slot reset hook: back to the default slots (Slot 1 re-granted). DropperService:RefreshStats
	-- below rebuilds the per-slot drop timers and the pad visuals from this list.
	profile.drillSlots = Config.defaultDrillSlots()
	profile.rebirths += 1
	-- profile.drones / profile.equippedDrones / profile.scrap are deliberately NOT reset:
	-- drones, their levels and Scrap persist through rebirth.
	-- END atomic block.

	DropperService:RefreshStats(player)
	DataService:SaveSoon(player)
	log:Info("Rebirth", `Rebirth {profile.rebirths}`, nil, { userId = player.UserId })
	return true, `Rebirth {profile.rebirths}! Ores now worth x{Config.rebirthMultiplier(profile.rebirths)}`
end

return RebirthService.new()
