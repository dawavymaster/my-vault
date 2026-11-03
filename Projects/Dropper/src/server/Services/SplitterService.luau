--!strict
--[[
	SplitterService (ServerScriptService.Services)
	The Splitter Node at the end of every plot's line. Each ore leaving the belt (or the forge) is
	routed by tier, on the server:
	  tier <  SPLITTER_RESEARCH_MIN_TIER  -> Path A -> Cargo Pod          pays Credits (= ore value)
	  tier >= SPLITTER_RESEARCH_MIN_TIER  -> Path B -> Research Terminal  pays Research Data INSTEAD
	The reward lands PATH_TRAVEL_TIME later, when the ore reaches the pod/terminal, through the
	reward sink DropperService registers (it owns profiles and leaderstats).

	Clients get one batched OreRouted event (max 10/s) so they can draw the ore on its path.
	The route records are pooled: FireAllClients serializes the batch immediately, so the same
	tables are reused for the next batch (no per-ore allocation in steady state).

	Standards: System/Luau-Architecture (Service; Init creates the remote), System/Security-Standards
	(server decides path and amount; the remote is server -> client only), System/Memory-Management
	(transit lists and their ores released on PlayerRemoving; no per-ore threads).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))
local OrePool = require(script.Parent.Parent:WaitForChild("OrePool"))

local log = Logger.new("SplitterService")

local BROADCAST_INTERVAL = 0.1 -- same cadence as BallsSpawned

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type Ore = OrePool.Ore

-- Pays a delivered ore. path "A" = Credits, "B" = Research Data.
export type RewardSink = (player: Player, path: Config.Path, amount: number) -> ()

type Fields = {
	_maid: Maid.Maid,
	_transit: { [Player]: { Ore } },
	_outbox: { Remotes.OreRoute },
	_freeRoutes: { Remotes.OreRoute },
	_lastBroadcast: number,
	_remote: RemoteEvent?,
	_sink: RewardSink?,
}

local SplitterService = {}
SplitterService.__index = SplitterService

export type SplitterService = typeof(setmetatable({} :: Fields, SplitterService))

function SplitterService.new(): SplitterService
	local self: Fields = {
		_maid = Maid.new(),
		_transit = {},
		_outbox = {},
		_freeRoutes = {},
		_lastBroadcast = 0,
		_remote = nil,
		_sink = nil,
	}
	return setmetatable(self, SplitterService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function SplitterService.Init(self: SplitterService)
	self._remote = Remotes.createEvent("OreRouted")
end

function SplitterService.Start(self: SplitterService)
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:Remove(player)
	end))
end

function SplitterService.Destroy(self: SplitterService)
	for player in self._transit do
		self:Remove(player)
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Public API
--------------------------------------------------------------------------------

-- Called once by DropperService.Init.
function SplitterService.SetRewardSink(self: SplitterService, sink: RewardSink)
	self._sink = sink
end

-- Sends an ore down Path A or B. Accepts only loose ores ("belt" straight from the conveyor,
-- "out" from the forge); anything else is a duplicate hand-off and is refused.
-- `creditMult` scales Path A Credits (Cargo Contracts research); Path B ignores it.
function SplitterService.Route(
	self: SplitterService,
	player: Player,
	plotName: string,
	ore: Ore,
	now: number,
	creditMult: number
): boolean
	if (ore.state ~= "belt" and ore.state ~= "out") or not Config.isOreTier(ore.tier) then
		log:Warn("Route", `Rejected ore in state '{ore.state}'`, "GEN_001", { oreId = ore.id })
		return false
	end

	local path: Config.Path = if Config.splitPath(ore.tier) == "B" then "B" else "A" -- keeps the singleton type
	ore.state = "transit"
	ore.path = path
	ore.amount = if path == "A" then ore.value * creditMult else Config.researchFor(ore.value)
	ore.arriveAt = now + Config.PATH_TRAVEL_TIME

	local list = self._transit[player]
	if not list then
		list = {}
		self._transit[player] = list
	end
	table.insert(list, ore)

	local route: Remotes.OreRoute = table.remove(self._freeRoutes)
		or { plot = "", tier = 1, path = "A" :: Config.Path, amount = 0, startAt = 0, deliverAt = 0 }
	route.plot = plotName
	route.tier = ore.tier
	route.path = path
	route.amount = ore.amount
	route.startAt = now
	route.deliverAt = ore.arriveAt
	table.insert(self._outbox, route)
	return true
end

-- Pays every ore that reached its pod/terminal, then flushes the client batch.
-- Driven by DropperService's Heartbeat, so the whole factory runs on one loop.
function SplitterService.Step(self: SplitterService, now: number)
	local sink = self._sink
	for player, list in self._transit do
		local i = 1
		while i <= #list do
			local ore = list[i]
			if now >= ore.arriveAt then
				if sink then
					sink(player, ore.path, ore.amount)
				end
				OrePool.release(ore)
				list[i] = list[#list] -- swap-remove: O(1), no shifting
				list[#list] = nil
			else
				i += 1
			end
		end
	end

	local outbox = self._outbox
	if #outbox > 0 and now - self._lastBroadcast >= BROADCAST_INTERVAL then
		self._lastBroadcast = now
		local remote = self._remote
		if remote then
			remote:FireAllClients(outbox) -- serialized now, so the records can be reused below
		end
		for i = #outbox, 1, -1 do
			table.insert(self._freeRoutes, outbox[i])
			outbox[i] = nil
		end
	end
end

-- Drops the player's in-flight ores without paying (they left; the profile is already saving).
function SplitterService.Remove(self: SplitterService, player: Player)
	local list = self._transit[player]
	self._transit[player] = nil
	if list then
		for _, ore in list do
			OrePool.release(ore)
		end
	end
end

return SplitterService.new()
