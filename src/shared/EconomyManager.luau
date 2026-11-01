--!strict
--[[
	EconomyManager (ReplicatedStorage)
	Core currency types and transaction rules, shared by server and client.

	Sources: GDD/Core-Loop/Currencies-and-Resources, Faucets-and-Sinks, Player-Market,
	NPC-Vendors, Monetization-Guardrails.

	Every function here is pure: it validates or calculates and never changes state.
	Only the server may apply results to a player's balances. The client may use these
	functions for UI previews but must never be trusted.
]]

local EconomyManager = {}

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

export type CurrencyId = "Scrap" | "Aether" | "CrewTokens" | "BlueprintFragments" | "Reputation"
export type CurrencyKind = "Soft" | "Hard" | "Social" | "Unlock" | "Progress"

export type CurrencyDef = {
	id: CurrencyId,
	kind: CurrencyKind,
	tradeable: boolean,
	spendable: boolean, -- Reputation is threshold-based and never spent
	weeklyEarnCap: number?, -- nil = uncapped
}

export type MaterialDef = {
	id: string,
	tier: number, -- 1 = Tier I
	baseValue: number, -- in Scrap
}

export type Wallet = { [CurrencyId]: number }

export type CheckResult = {
	ok: boolean,
	reason: string?,
}

export type SaleBreakdown = {
	gross: number,
	tax: number,
	net: number,
}

--------------------------------------------------------------------------------
-- Rules (tuning constants)
--------------------------------------------------------------------------------

EconomyManager.Rules = table.freeze({
	MarketListingFee = 0.01, -- non-refundable
	MarketSaleTax = 0.08, -- main transaction sink
	MarketPriceBand = 0.60, -- ±60% around the 7-day rolling average
	MarketDailyListingLimit = 20,
	MarketMinAccountAgeDays = 3,
	MarketMinPlayerLevel = 10,

	DirectTradeMinRelationshipDays = 7, -- same crew or friends for 7+ days
	DirectTradeDailyLimit = 10,

	NpcSellBackRate = 0.40, -- price floor
	NpcBuyRate = 2.50, -- price ceiling
	NpcBuyMaxTier = 2, -- NPCs sell Tier I–II materials only

	SinkRatioMin = 0.85, -- healthy Scrap sunk ÷ created, rolling 2 weeks
	SinkRatioMax = 0.95,
})

local CURRENCIES: { [CurrencyId]: CurrencyDef } = {
	Scrap = { id = "Scrap", kind = "Soft", tradeable = false, spendable = true },
	Aether = { id = "Aether", kind = "Hard", tradeable = false, spendable = true },
	CrewTokens = { id = "CrewTokens", kind = "Social", tradeable = false, spendable = true, weeklyEarnCap = 2000 },
	BlueprintFragments = { id = "BlueprintFragments", kind = "Unlock", tradeable = false, spendable = true },
	Reputation = { id = "Reputation", kind = "Progress", tradeable = false, spendable = false },
}
for _, def in CURRENCIES do
	table.freeze(def)
end
table.freeze(CURRENCIES)
EconomyManager.Currencies = CURRENCIES

-- Material values are not defined in the read GDD notes; register them from tuning data.
local materials: { [string]: MaterialDef } = {}

--------------------------------------------------------------------------------
-- Helpers
--------------------------------------------------------------------------------

local function isPositiveInteger(n: number): boolean
	return n > 0 and n < math.huge and n == math.floor(n)
end

local function fail(reason: string): CheckResult
	return { ok = false, reason = reason }
end

local OK: CheckResult = table.freeze({ ok = true })

--------------------------------------------------------------------------------
-- Wallet
--------------------------------------------------------------------------------

function EconomyManager.newWallet(): Wallet
	local wallet: Wallet = {}
	for id: CurrencyId in CURRENCIES do
		wallet[id] = 0
	end
	return wallet
end

function EconomyManager.getCurrency(id: CurrencyId): CurrencyDef
	return CURRENCIES[id]
end

function EconomyManager.canSpend(wallet: Wallet, currency: CurrencyId, amount: number): CheckResult
	local def = CURRENCIES[currency]
	if not def then
		return fail("UnknownCurrency")
	end
	if not def.spendable then
		return fail("NotSpendable")
	end
	if not isPositiveInteger(amount) then
		return fail("InvalidAmount")
	end
	if (wallet[currency] or 0) < amount then
		return fail("InsufficientFunds")
	end
	return OK
end

-- Returns how much of `amount` may actually be granted, given what was already earned this week.
function EconomyManager.grantableEarn(currency: CurrencyId, amount: number, earnedThisWeek: number): number
	local def = CURRENCIES[currency]
	if not def or not isPositiveInteger(amount) then
		return 0
	end
	local cap = def.weeklyEarnCap
	if cap == nil then
		return amount
	end
	return math.clamp(cap - earnedThisWeek, 0, amount)
end

function EconomyManager.isTradeable(currency: CurrencyId): boolean
	local def = CURRENCIES[currency]
	return def ~= nil and def.tradeable
end

--------------------------------------------------------------------------------
-- Materials & NPC vendors
--------------------------------------------------------------------------------

function EconomyManager.registerMaterial(def: MaterialDef)
	assert(def.id ~= "" and materials[def.id] == nil, "Material id empty or already registered")
	assert(isPositiveInteger(def.tier) and def.baseValue > 0, "Invalid material tier or value")
	materials[def.id] = table.freeze(table.clone(def))
end

function EconomyManager.getMaterial(id: string): MaterialDef?
	return materials[id]
end

-- Scrap paid to the player for selling `quantity` of a material to an NPC (price floor).
function EconomyManager.npcSellBackPrice(materialId: string, quantity: number): number?
	local def = materials[materialId]
	if not def or not isPositiveInteger(quantity) then
		return nil
	end
	return math.floor(def.baseValue * EconomyManager.Rules.NpcSellBackRate * quantity)
end

-- Scrap cost to buy from an NPC (price ceiling). nil if the NPC does not sell it.
function EconomyManager.npcBuyPrice(materialId: string, quantity: number): number?
	local def = materials[materialId]
	if not def or not isPositiveInteger(quantity) or def.tier > EconomyManager.Rules.NpcBuyMaxTier then
		return nil
	end
	return math.ceil(def.baseValue * EconomyManager.Rules.NpcBuyRate * quantity)
end

--------------------------------------------------------------------------------
-- Player market
--------------------------------------------------------------------------------

function EconomyManager.canUseMarket(accountAgeDays: number, playerLevel: number, listingsToday: number): CheckResult
	local rules = EconomyManager.Rules
	if accountAgeDays < rules.MarketMinAccountAgeDays then
		return fail("AccountTooNew")
	end
	if playerLevel < rules.MarketMinPlayerLevel then
		return fail("LevelTooLow")
	end
	if listingsToday >= rules.MarketDailyListingLimit then
		return fail("DailyListingLimit")
	end
	return OK
end

function EconomyManager.isPriceInBand(price: number, rollingAverage: number): boolean
	if rollingAverage <= 0 then
		return true -- no price history yet
	end
	local band = EconomyManager.Rules.MarketPriceBand
	return price >= rollingAverage * (1 - band) and price <= rollingAverage * (1 + band)
end

function EconomyManager.listingFee(price: number): number
	return math.max(1, math.ceil(price * EconomyManager.Rules.MarketListingFee))
end

function EconomyManager.validateListing(
	materialId: string,
	unitPrice: number,
	quantity: number,
	rollingAverage: number
): CheckResult
	if materials[materialId] == nil then
		return fail("NotTradeable") -- only registered materials (and tradeable cosmetics) may be listed
	end
	if not isPositiveInteger(unitPrice) or not isPositiveInteger(quantity) then
		return fail("InvalidAmount")
	end
	if not EconomyManager.isPriceInBand(unitPrice, rollingAverage) then
		return fail("PriceOutOfBand")
	end
	return OK
end

-- Tax is rounded up so the sink never loses a fraction to rounding.
function EconomyManager.saleBreakdown(gross: number): SaleBreakdown
	local tax = math.ceil(gross * EconomyManager.Rules.MarketSaleTax)
	return { gross = gross, tax = tax, net = gross - tax }
end

--------------------------------------------------------------------------------
-- Direct trade
--------------------------------------------------------------------------------

function EconomyManager.canDirectTrade(relationshipDays: number, tradesTodayA: number, tradesTodayB: number): CheckResult
	local rules = EconomyManager.Rules
	if relationshipDays < rules.DirectTradeMinRelationshipDays then
		return fail("RelationshipTooNew")
	end
	if tradesTodayA >= rules.DirectTradeDailyLimit or tradesTodayB >= rules.DirectTradeDailyLimit then
		return fail("DailyTradeLimit")
	end
	return OK
end

--------------------------------------------------------------------------------
-- Telemetry
--------------------------------------------------------------------------------

export type SinkHealth = "Inflation" | "Healthy" | "Tight" | "Deflation"

function EconomyManager.sinkHealth(scrapSunk: number, scrapCreated: number): SinkHealth
	if scrapCreated <= 0 then
		return "Healthy"
	end
	local ratio = scrapSunk / scrapCreated
	if ratio < EconomyManager.Rules.SinkRatioMin then
		return "Inflation"
	elseif ratio <= EconomyManager.Rules.SinkRatioMax then
		return "Healthy"
	elseif ratio <= 1 then
		return "Tight"
	end
	return "Deflation"
end

return EconomyManager
