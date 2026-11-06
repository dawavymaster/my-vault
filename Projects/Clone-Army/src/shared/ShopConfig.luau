--!strict
--[[
	ShopConfig (ReplicatedStorage)
	Catalog of gamepasses and developer products, plus the pure math for their effects.
	IDs are 0 until the items are created on the Roblox Creator Dashboard (Monetization →
	Passes / Developer Products); paste each ID here. An ID of 0 means "not configured":
	live servers refuse it, Studio can grant it through the dev-only DevGrant remote.

	Policy (Projects/Clone-Army/README §5): paid stat boosts are allowed; raid outcomes can never
	be bought (no shield bypass, cooldown skip or raid power item); every paid random effect shows
	its odds (Lucky Eggs: egg signs list both normal and lucky odds).
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/ShopConfig.spec.luau
]]

local ShopConfig = {}

export type PassKey = string -- one of PASS_ORDER
export type ProductKey = string -- one of PRODUCT_ORDER

export type Item = {
	id: number, -- Roblox asset / product id; 0 = not configured yet
	name: string,
	description: string,
	robux: number, -- display price (the real price is set on the dashboard)
}

ShopConfig.PASS_ORDER = table.freeze({ "Spawn2x", "Lucky", "AutoTap", "PetSlot", "BigVault" })
ShopConfig.PRODUCT_ORDER = table.freeze({ "CoinsSmall", "CoinsLarge", "ExclusivePet" })

ShopConfig.PASSES = table.freeze({
	Spawn2x = { id = 0, name = "2× Spawn", description = "Double clone spawn rate, forever", robux = 199 },
	Lucky = { id = 0, name = "Lucky Eggs", description = "3× chance for Rare, Epic and Legendary", robux = 149 },
	AutoTap = { id = 0, name = "Auto-Tap", description = "Taps for you 3× a second", robux = 99 },
	PetSlot = { id = 0, name = "+1 Pet Slot", description = "Equip one more pet", robux = 249 },
	BigVault = { id = 0, name = "Big Vault", description = "+3 vault slots for incubating eggs", robux = 79 },
} :: { [string]: Item })

ShopConfig.PRODUCTS = table.freeze({
	CoinsSmall = { id = 0, name = "Coin Pouch", description = "Coins worth 3 eggs in your zone", robux = 25 },
	CoinsLarge = { id = 0, name = "Coin Chest", description = "Coins worth 20 eggs in your zone", robux = 149 },
	ExclusivePet = { id = 0, name = "Exclusive Clone Cat", description = "+600% spawn (zone-scaled), shop only", robux = 399 },
} :: { [string]: Item })

ShopConfig.SPAWN_PASS_MULT = 2
ShopConfig.AUTO_TAPS_PER_SEC = 3
ShopConfig.EXTRA_PET_SLOTS = 1
ShopConfig.EXTRA_VAULT_SLOTS = 3
ShopConfig.COIN_PACK_EGGS = table.freeze({ CoinsSmall = 3, CoinsLarge = 20 } :: { [string]: number })
ShopConfig.MAX_RECEIPTS = 50 -- receipt ids remembered per profile (purchase idempotency)

function ShopConfig.isPass(key: unknown): boolean
	return typeof(key) == "string" and ShopConfig.PASSES[key] ~= nil
end

function ShopConfig.isProduct(key: unknown): boolean
	return typeof(key) == "string" and ShopConfig.PRODUCTS[key] ~= nil
end

-- Product key for a dashboard product id (nil if unknown or 0).
function ShopConfig.productForId(id: number): ProductKey?
	if id == 0 then
		return nil
	end
	for key, item in ShopConfig.PRODUCTS do
		if item.id == id then
			return key
		end
	end
	return nil
end

-- Pass key for a dashboard pass id (nil if unknown or 0).
function ShopConfig.passForId(id: number): PassKey?
	if id == 0 then
		return nil
	end
	for key, item in ShopConfig.PASSES do
		if item.id == id then
			return key
		end
	end
	return nil
end

-- Coins granted by a coin pack: `eggs` × the egg cost of the buyer's zone.
function ShopConfig.coinPackAmount(key: ProductKey, eggCost: number): number
	local eggs = ShopConfig.COIN_PACK_EGGS[key]
	return if eggs then math.floor(eggs * math.max(0, eggCost)) else 0
end

return table.freeze(ShopConfig)
