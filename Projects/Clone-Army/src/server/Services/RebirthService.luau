--!strict
--[[
	RebirthService (ServerScriptService.Services)
	Rebirth RemoteFunction: if the player is past the required boss gate (LaneConfig.canRebirth),
	reset clones, coins and lane progress, add one rebirth (x1.5 spawn, compounding; +1 pet slot
	every 5) and send the player back to the lane start. Pets are kept.

	Standards: System/Luau-Architecture, System/Security-Standards §1–§3 (no client data; gate
	checked on the server; rate-limited; check + reset in one non-yielding block),
	System/Memory-Management (cooldown table cleared on PlayerRemoving).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local services = ServerScriptService:WaitForChild("Services")
local DataService = require(services:WaitForChild("DataService"))
local CloneService = require(services:WaitForChild("CloneService"))
local LaneService = require(services:WaitForChild("LaneService"))
local PetService = require(services:WaitForChild("PetService"))
local LeaderboardService = require(services:WaitForChild("LeaderboardService"))
local TelemetryService = require(services:WaitForChild("TelemetryService"))

local log = Logger.new("RebirthService")

local COOLDOWN = 1
local MAX_REBIRTHS = 10_000 -- matches DataService.sanitize clamp
local RESPAWN_OFFSET = Vector3.new(0, 4, 12) -- from the lane origin, just before wall 1

type Fields = {
	_maid: Maid.Maid,
	_remote: RemoteFunction?,
	_last: { [Player]: number },
}

local RebirthService = {}
RebirthService.__index = RebirthService

export type RebirthService = typeof(setmetatable({} :: Fields, RebirthService))

function RebirthService.new(): RebirthService
	local self: Fields = { _maid = Maid.new(), _remote = nil, _last = {} }
	return setmetatable(self, RebirthService)
end

function RebirthService.Init(self: RebirthService)
	self._remote = Remotes.createFunction("Rebirth")
end

function RebirthService.Start(self: RebirthService)
	local remote = self._remote
	if remote then
		remote.OnServerInvoke = function(player: Player): (boolean, string)
			return self:Rebirth(player)
		end
		self._maid:Give(function()
			(remote :: any).OnServerInvoke = nil
		end)
	end
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._last[player] = nil
	end))
end

function RebirthService.Destroy(self: RebirthService)
	self._maid:Clean()
end

function RebirthService.Rebirth(self: RebirthService, player: Player): (boolean, string)
	local now = os.clock()
	if now - (self._last[player] or -math.huge) < COOLDOWN then
		return false, "Slow down"
	end
	self._last[player] = now

	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Not loaded"
	end
	-- Check + reset in one non-yielding block (Security-Standards §3.4).
	if profile.rebirths >= MAX_REBIRTHS then
		return false, "Max rebirths reached"
	end
	if profile.zone <= Lane.rebirthZone(profile.rebirths) then
		local need = Lane.ZONES[Lane.rebirthZone(profile.rebirths)].name
		return false, `Beat the {need} boss first`
	end
	if not Lane.canRebirth(profile.zone, profile.rebirths, profile.clones) then
		return false, `Ascend: need {Config.format(Lane.rebirthCloneCost(profile.rebirths))} clones`
	end
	profile.rebirths += 1
	profile.clones = 0
	profile.coins = 0
	profile.zone = 1
	profile.wallsBroken = 0
	log:Info("rebirth", "Rebirth", nil, { userId = player.UserId, rebirths = profile.rebirths })

	-- Back to the lane start: walls are solid again for this player.
	local character = player.Character
	if character then
		character:PivotTo(CFrame.new(Lane.ORIGIN + RESPAWN_OFFSET)) -- default facing is -Z: down the lane
	end

	CloneService:Refresh(player)
	LaneService:Refresh(player)
	PetService:Refresh(player)
	LeaderboardService:Submit(player)
	TelemetryService:Onboard(player, TelemetryService.STEP.FirstRebirth)
	TelemetryService:Custom(player, "Rebirth", profile.rebirths)
	DataService:SaveSoon(player)
	return true, `Rebirth {profile.rebirths}! Spawn x{Config.formatRate(Config.rebirthMultiplier(profile.rebirths))}`
end

return RebirthService.new()
