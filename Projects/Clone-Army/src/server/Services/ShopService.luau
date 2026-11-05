--!strict
--[[
	ShopService (ServerScriptService.Services)
	Gamepasses and developer products (catalog: ShopConfig).
	- Passes: ownership checked on join (UserOwnsGamePassAsync) and on
	  PromptGamePassPurchaseFinished; stored in Entitlements and mirrored to a "Pass_<key>"
	  player attribute for the shop UI.
	- Products: MarketplaceService.ProcessReceipt. Idempotent: each receipt id is remembered in
	  the profile (last ShopConfig.MAX_RECEIPTS); a grant is saved (SaveNow) before returning
	  PurchaseGranted. Unknown product, missing profile or failed save -> NotProcessedYet
	  (Roblox retries later, and the receipt id makes the retry a no-op).
	- Studio only: DevGrant RemoteFunction(key) grants a pass or product without Robux so the
	  shop can be playtested before the dashboard IDs exist. Never created on live servers.

	Standards: System/Luau-Architecture, System/Security-Standards §1–§3 (client never sends
	prices or amounts; only MarketplaceService callbacks or the Studio dev remote grant),
	System/Error-Handling (pcall around every Marketplace call), System/Memory-Management.
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local MarketplaceService = game:GetService("MarketplaceService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local ServerScriptService = game:GetService("ServerScriptService")

local Shop = require(ReplicatedStorage:WaitForChild("ShopConfig"))
local Pet = require(ReplicatedStorage:WaitForChild("PetConfig"))
local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("CloneRemotes"))
local Entitlements = require(ServerScriptService:WaitForChild("Entitlements"))
local services = ServerScriptService:WaitForChild("Services")
local DataService = require(services:WaitForChild("DataService"))
local LaneService = require(services:WaitForChild("LaneService"))
local PetService = require(services:WaitForChild("PetService"))
local TelemetryService = require(services:WaitForChild("TelemetryService"))

local log = Logger.new("ShopService")

local DEV_COOLDOWN = 0.5

type Fields = {
	_maid: Maid.Maid,
	_dev: RemoteFunction?,
	_lastDev: { [Player]: number },
}

local ShopService = {}
ShopService.__index = ShopService

export type ShopService = typeof(setmetatable({} :: Fields, ShopService))

function ShopService.new(): ShopService
	local self: Fields = { _maid = Maid.new(), _dev = nil, _lastDev = {} }
	return setmetatable(self, ShopService)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function ShopService.Init(self: ShopService)
	if RunService:IsStudio() then
		self._dev = Remotes.createFunction("DevGrant")
	end
	DataService:OnProfileLoaded(function(player: Player)
		self:_checkPasses(player)
	end)
end

function ShopService.Start(self: ShopService)
	MarketplaceService.ProcessReceipt = function(info: { [string]: any }): Enum.ProductPurchaseDecision
		return self:_processReceipt(info)
	end
	self._maid:Give(function()
		(MarketplaceService :: any).ProcessReceipt = nil
	end)
	self._maid:Give(MarketplaceService.PromptGamePassPurchaseFinished:Connect(function(player: Player, passId: number, purchased: boolean)
		local key = Shop.passForId(passId)
		if purchased and key then
			self:_grantPass(player, key)
		end
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		Entitlements.clear(player)
		self._lastDev[player] = nil
	end))

	local dev = self._dev
	if dev then
		dev.OnServerInvoke = function(player: Player, key: unknown): (boolean, string)
			return self:_onDevGrant(player, key)
		end
		self._maid:Give(function()
			(dev :: any).OnServerInvoke = nil
		end)
	end
end

function ShopService.Destroy(self: ShopService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Passes
--------------------------------------------------------------------------------

function ShopService._checkPasses(self: ShopService, player: Player)
	for _, key in Shop.PASS_ORDER do
		local id = Shop.PASSES[key].id
		if id ~= 0 then
			local ok, owns = pcall(MarketplaceService.UserOwnsGamePassAsync, MarketplaceService, player.UserId, id)
			if not ok then
				log:Warn("passes", `UserOwnsGamePassAsync failed: {tostring(owns)}`, "HTTP_501", { userId = player.UserId, pass = key })
			elseif owns and player.Parent == Players then
				self:_grantPass(player, key)
			end
		end
	end
end

function ShopService._grantPass(_self: ShopService, player: Player, key: Shop.PassKey)
	if Entitlements.has(player, key) then
		return
	end
	Entitlements.grant(player, key)
	player:SetAttribute(`Pass_{key}`, true)
	log:Info("pass", "Gamepass active", nil, { userId = player.UserId, pass = key })
	PetService:Refresh(player) -- slots / vault size may have changed
end

--------------------------------------------------------------------------------
-- Products
--------------------------------------------------------------------------------

-- Applies a product to a loaded profile. Returns false if it cannot be delivered right now.
function ShopService._grantProduct(_self: ShopService, player: Player, key: Shop.ProductKey): boolean
	local profile = DataService:GetProfile(player)
	if not profile then
		return false
	end
	local zone = math.clamp(profile.zone, 1, Lane.ZONE_COUNT)
	if key == "CoinsSmall" or key == "CoinsLarge" then
		local amount = Shop.coinPackAmount(key, Pet.eggCost(zone))
		profile.coins += amount
		TelemetryService:CoinSource(player, amount, "IAP", key)
		LaneService:Refresh(player)
		return true
	elseif key == "ExclusivePet" then
		return PetService:GrantPet(player, zone, "Exclusive")
	end
	return false
end

function ShopService._processReceipt(self: ShopService, info: { [string]: any }): Enum.ProductPurchaseDecision
	local receiptId, userId, productId = info.PurchaseId, info.PlayerId, info.ProductId
	if typeof(receiptId) ~= "string" or typeof(userId) ~= "number" or typeof(productId) ~= "number" then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	local player = Players:GetPlayerByUserId(userId)
	local profile = if player then DataService:GetProfile(player) else nil
	if not (player and profile) then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- retried when they are back
	end
	if table.find(profile.receipts, receiptId) then
		return Enum.ProductPurchaseDecision.PurchaseGranted -- already delivered
	end
	local key = Shop.productForId(productId)
	if not key then
		log:Error("receipt", "Unknown product id", "ECO_301", { userId = userId, product = productId })
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	if key == "ExclusivePet" and not PetService:HasRoom(player) then
		return Enum.ProductPurchaseDecision.NotProcessedYet -- deliver once they free storage
	end
	-- Grant + record in one non-yielding block, then persist.
	if not self:_grantProduct(player, key) then
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	table.insert(profile.receipts, receiptId)
	while #profile.receipts > Shop.MAX_RECEIPTS do
		table.remove(profile.receipts, 1)
	end
	log:Info("receipt", "Product granted", nil, { userId = userId, product = key })
	if DataService:CanSave(player) and not DataService:SaveNow(player) then
		-- Not persisted: let Roblox retry. The receipt id is already in memory, so a retry in
		-- this session returns PurchaseGranted without granting twice.
		return Enum.ProductPurchaseDecision.NotProcessedYet
	end
	return Enum.ProductPurchaseDecision.PurchaseGranted
end

--------------------------------------------------------------------------------
-- Studio-only dev grant
--------------------------------------------------------------------------------

function ShopService._onDevGrant(self: ShopService, player: Player, key: unknown): (boolean, string)
	if not RunService:IsStudio() then
		return false, "Unavailable"
	end
	local now = os.clock()
	if now - (self._lastDev[player] or -math.huge) < DEV_COOLDOWN then
		return false, "Slow down"
	end
	self._lastDev[player] = now
	if Shop.isPass(key) then
		self:_grantPass(player, key :: string)
		return true, `[Studio] {Shop.PASSES[key :: string].name} granted`
	elseif Shop.isProduct(key) then
		local ok = self:_grantProduct(player, key :: string)
		return ok, if ok then `[Studio] {Shop.PRODUCTS[key :: string].name} granted` else "Could not deliver (storage full?)"
	end
	return false, "Unknown item"
end

return ShopService.new()
