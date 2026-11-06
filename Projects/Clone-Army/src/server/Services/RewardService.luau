--!strict
--[[
	RewardService (ServerScriptService.Services)
	Daily login streak (ClaimDaily) and codes (RedeemCode). Coins scale with the player's current
	zone (eggs of that zone); some rewards add a free vault egg (PetService.GrantFreeEgg).
	Display copies as player attributes: DailyReady (bool), DailyDay (streak day the next claim
	gives, or the one already claimed today).

	Standards: System/Luau-Architecture, System/Security-Standards §1–§3 (code string normalized
	and length-capped; code list server-only; streak/day computed from server os.time; rate-
	limited; check + grant in one non-yielding block), System/Memory-Management.
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local R = require(ReplicatedStorage:WaitForChild("RetentionConfig"))
local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local CodeList = require(ServerScriptService:WaitForChild("CodeList"))
local services = ServerScriptService:WaitForChild("Services")
local DataService = require(services:WaitForChild("DataService"))
local LaneService = require(services:WaitForChild("LaneService"))
local PetService = require(services:WaitForChild("PetService"))
local TelemetryService = require(services:WaitForChild("TelemetryService"))

local log = Logger.new("RewardService")

local COOLDOWN = 1
local DAY_CHECK_INTERVAL = 60 -- refresh DailyReady across midnight UTC

type Fields = {
	_maid: Maid.Maid,
	_claim: RemoteFunction?,
	_redeem: RemoteFunction?,
	_last: { [Player]: number },
}

local RewardService = {}
RewardService.__index = RewardService

export type RewardService = typeof(setmetatable({} :: Fields, RewardService))

function RewardService.new(): RewardService
	local self: Fields = { _maid = Maid.new(), _claim = nil, _redeem = nil, _last = {} }
	return setmetatable(self, RewardService)
end

function RewardService.Init(self: RewardService)
	self._claim = Remotes.createFunction("ClaimDaily")
	self._redeem = Remotes.createFunction("RedeemCode")
	DataService:OnProfileLoaded(function(player: Player)
		self:_publish(player)
	end)
end

function RewardService.Start(self: RewardService)
	local claim, redeem = self._claim, self._redeem
	if claim then
		claim.OnServerInvoke = function(player: Player): (boolean, string)
			return self:_onClaim(player)
		end
		self._maid:Give(function()
			(claim :: any).OnServerInvoke = nil
		end)
	end
	if redeem then
		redeem.OnServerInvoke = function(player: Player, code: unknown): (boolean, string)
			return self:_onRedeem(player, code)
		end
		self._maid:Give(function()
			(redeem :: any).OnServerInvoke = nil
		end)
	end
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self._last[player] = nil
	end))
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(DAY_CHECK_INTERVAL)
			for _, player in Players:GetPlayers() do
				self:_publish(player)
			end
		end
	end))
end

function RewardService.Destroy(self: RewardService)
	self._maid:Clean()
end

local function cooled(map: { [Player]: number }, player: Player): boolean
	local now = os.clock()
	if now - (map[player] or -math.huge) < COOLDOWN then
		return false
	end
	map[player] = now
	return true
end

-- Display copies for the reward UI.
function RewardService._publish(_self: RewardService, player: Player)
	local profile = DataService:GetProfile(player)
	if not profile then
		return
	end
	local ready, day = R.claimState(profile.dailyDay, profile.dailyStreak, R.dayNumber(os.time()))
	player:SetAttribute("DailyReady", ready)
	player:SetAttribute("DailyDay", day)
end

-- Coins worth `eggs` eggs of the player's current zone, plus an optional vault egg.
function RewardService._grant(_self: RewardService, player: Player, profile: DataService.Profile, eggs: number, egg: boolean, kind: "TimedReward" | "Onboarding", sku: string): string
	local zone = math.clamp(profile.zone, 1, Lane.ZONE_COUNT)
	local coins = math.floor(eggs * Pet.eggCost(zone))
	profile.coins += coins
	TelemetryService:CoinSource(player, coins, kind, sku)
	LaneService:Refresh(player)
	if egg then
		PetService:GrantFreeEgg(player, zone)
	end
	return `💰 {Config.format(coins)}` .. (if egg then ` + 🥚 {Lane.ZONES[zone].name} Egg` else "")
end

function RewardService._onClaim(self: RewardService, player: Player): (boolean, string)
	if not cooled(self._last, player) then
		return false, "Slow down"
	end
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Not loaded"
	end
	-- Check + grant in one non-yielding block (Security-Standards §3.4).
	local today = R.dayNumber(os.time())
	local ready, day = R.claimState(profile.dailyDay, profile.dailyStreak, today)
	if not ready then
		return false, "Already claimed today. Come back tomorrow!"
	end
	profile.dailyDay, profile.dailyStreak = today, day
	local zone = math.clamp(profile.zone, 1, Lane.ZONE_COUNT)
	local eggs = R.DAILY_EGGS[day]
	local what = self:_grant(player, profile, eggs, R.dailyEgg(day), "TimedReward", "Daily")
	log:Info("daily", "Daily claimed", nil, { userId = player.UserId, day = day, zone = zone })
	self:_publish(player)
	DataService:SaveSoon(player)
	return true, `Day {day} reward: {what}`
end

function RewardService._onRedeem(self: RewardService, player: Player, raw: unknown): (boolean, string)
	if not cooled(self._last, player) then
		return false, "Slow down"
	end
	local code = R.normalizeCode(raw)
	if not code then
		return false, "Invalid code"
	end
	local profile = DataService:GetProfile(player)
	if not profile then
		return false, "Not loaded"
	end
	local entry = CodeList[code]
	if not entry or (entry.expires and os.time() > entry.expires) then
		return false, "Invalid or expired code"
	end
	if table.find(profile.codes, code) then
		return false, "Already redeemed"
	end
	table.insert(profile.codes, code)
	while #profile.codes > R.MAX_REDEEMED do
		table.remove(profile.codes, 1)
	end
	local what = self:_grant(player, profile, entry.eggs, entry.egg == true, "Onboarding", "Code")
	log:Info("code", "Code redeemed", nil, { userId = player.UserId, code = code })
	DataService:SaveSoon(player)
	return true, `Code {code}: {what}`
end

return RewardService.new()
