--!strict
--[[
	TelemetryService (ServerScriptService.Services)
	Thin wrapper over Roblox AnalyticsService (Creator Dashboard → Analytics):
	- Onboarding funnel: Joined → First Wall → First Pet → First Rebirth → First Raid. Each step is
	  logged once per player (highest step stored in profile.onboardStep, DATA_VERSION 7).
	- Economy: coin sources (walls, raid loot, daily, codes, coin packs) and sinks (eggs) with the
	  ending balance, so the dashboard can chart the coin economy against tools/balance-sim.js.
	- Custom events: "Raid" (1 = won, 0 = lost) and "Rebirth" (the new rebirth count).

	Every AnalyticsService call is pcall-wrapped and fire-and-forget: analytics can never break or
	slow gameplay. In Studio the calls usually no-op; each event is also logged at DEBUG.
	Standards: System/Luau-Architecture, System/Error-Handling (pcall external calls, never throw),
	System/Memory-Management (no per-player state outside the profile).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local AnalyticsService = game:GetService("AnalyticsService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local DataService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("DataService"))

local log = Logger.new("TelemetryService")

local CURRENCY = "Coins"

-- Onboarding funnel steps (index = step number; names appear on the dashboard).
local STEPS = table.freeze({ "Joined", "First Wall", "First Pet", "First Rebirth", "First Raid" })
export type Step = number
local STEP = table.freeze({ Joined = 1, FirstWall = 2, FirstPet = 3, FirstRebirth = 4, FirstRaid = 5 })

export type SourceKind = "Gameplay" | "TimedReward" | "IAP" | "Onboarding"

type Fields = {
	_maid: Maid.Maid,
}

local TelemetryService = {}
TelemetryService.__index = TelemetryService
TelemetryService.STEP = STEP
TelemetryService.STEP_COUNT = #STEPS

export type TelemetryService = typeof(setmetatable({} :: Fields, TelemetryService))

function TelemetryService.new(): TelemetryService
	local self: Fields = { _maid = Maid.new() }
	return setmetatable(self, TelemetryService)
end

function TelemetryService.Init(self: TelemetryService)
	DataService:OnProfileLoaded(function(player: Player)
		self:Onboard(player, STEP.Joined)
	end)
end

function TelemetryService.Start(_self: TelemetryService) end

function TelemetryService.Destroy(self: TelemetryService)
	self._maid:Clean()
end

-- Runs an AnalyticsService call off the gameplay thread; failures are logged, never raised.
local function send(label: string, fn: () -> ...any)
	task.spawn(function()
		local ok, err = pcall(fn)
		if not ok then
			log:Debug(label, `AnalyticsService call failed: {tostring(err)}`)
		end
	end)
end

local function transactionType(kind: SourceKind): Enum.AnalyticsEconomyTransactionType
	if kind == "TimedReward" then
		return Enum.AnalyticsEconomyTransactionType.TimedReward
	elseif kind == "IAP" then
		return Enum.AnalyticsEconomyTransactionType.IAP
	elseif kind == "Onboarding" then
		return Enum.AnalyticsEconomyTransactionType.Onboarding
	end
	return Enum.AnalyticsEconomyTransactionType.Gameplay
end

--------------------------------------------------------------------------------
-- Public API (call from any service; never yields)
--------------------------------------------------------------------------------

-- Logs onboarding step `step` the first time this player reaches it (steps can be skipped,
-- e.g. a raid before any rebirth logs "First Raid" and later "First Rebirth" still logs).
function TelemetryService.Onboard(_self: TelemetryService, player: Player, step: Step)
	local profile = DataService:GetProfile(player)
	if not profile or step < 1 or step > #STEPS then
		return
	end
	local bit = 2 ^ (step - 1)
	if math.floor(profile.onboardSteps / bit) % 2 == 1 then
		return -- already logged for this player
	end
	profile.onboardSteps += bit
	log:Debug("onboard", `step {step} {STEPS[step]}`, { userId = player.UserId })
	send("onboard", function()
		AnalyticsService:LogOnboardingFunnelStepEvent(player, step, STEPS[step])
	end)
end

-- Coins earned. `sku` names the specific source (e.g. "Wall", "RaidLoot", "Daily", "CoinChest").
function TelemetryService.CoinSource(_self: TelemetryService, player: Player, amount: number, kind: SourceKind, sku: string)
	local profile = DataService:GetProfile(player)
	if not profile or amount <= 0 then
		return
	end
	local balance = profile.coins
	log:Debug("source", `+{amount} {sku}`, { userId = player.UserId })
	send("source", function()
		AnalyticsService:LogEconomyEvent(
			player,
			Enum.AnalyticsEconomyFlowType.Source,
			CURRENCY,
			amount,
			balance,
			transactionType(kind).Name,
			sku
		)
	end)
end

-- Coins spent (eggs).
function TelemetryService.CoinSink(_self: TelemetryService, player: Player, amount: number, sku: string)
	local profile = DataService:GetProfile(player)
	if not profile or amount <= 0 then
		return
	end
	local balance = profile.coins
	log:Debug("sink", `-{amount} {sku}`, { userId = player.UserId })
	send("sink", function()
		AnalyticsService:LogEconomyEvent(
			player,
			Enum.AnalyticsEconomyFlowType.Sink,
			CURRENCY,
			amount,
			balance,
			Enum.AnalyticsEconomyTransactionType.Shop.Name,
			sku
		)
	end)
end

-- Named custom event with a numeric value (dashboard → Custom events).
function TelemetryService.Custom(_self: TelemetryService, player: Player, name: string, value: number)
	log:Debug("custom", `{name}={value}`, { userId = player.UserId })
	send("custom", function()
		AnalyticsService:LogCustomEvent(player, name, value)
	end)
end

return TelemetryService.new()
