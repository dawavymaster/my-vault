--!strict
--[[
	Entitlements (ServerScriptService, NOT a Service)
	In-memory set of gamepasses each player owns this session. Written only by ShopService
	(UserOwnsGamePassAsync on join, PromptGamePassPurchaseFinished, Studio DevGrant); read by
	CloneService (2× spawn, auto-tap) and PetService (luck, slots). A plain shared-state module
	with no requires, so readers and the writer never form a require cycle.
	Standards: System/Luau-Architecture §1.4, System/Memory-Management §3 (cleared on leave).
]]

local Entitlements = {}

local owned: { [Player]: { [string]: boolean } } = {}

function Entitlements.has(player: Player, key: string): boolean
	local set = owned[player]
	return set ~= nil and set[key] == true
end

function Entitlements.grant(player: Player, key: string)
	local set = owned[player]
	if not set then
		set = {}
		owned[player] = set
	end
	set[key] = true
end

function Entitlements.clear(player: Player)
	owned[player] = nil
end

return Entitlements
