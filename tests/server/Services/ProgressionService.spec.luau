--!strict
-- Spec: src/server/Services/ProgressionService.luau
-- Testing/TDD-Standards §4 (progression + DataStore: 100% public methods, every error branch; remote rejections)
-- and §5 (FakeDataStore, FakePlayer, injected wait/clock; no live services, no real waits).
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")
local ServerStorage = game:GetService("ServerStorage")

local JestGlobals = require(ServerStorage:WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect, beforeEach, afterEach, afterAll =
	JestGlobals.describe,
	JestGlobals.it,
	JestGlobals.expect,
	JestGlobals.beforeEach,
	JestGlobals.afterEach,
	JestGlobals.afterAll

local mocks = ServerStorage:WaitForChild("Tests"):WaitForChild("mocks")
local FakeDataStore = require(mocks:WaitForChild("FakeDataStore")) :: any
local FakePlayer = require(mocks:WaitForChild("FakePlayer")) :: any
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Module = require(ServerScriptService:WaitForChild("Services"):WaitForChild("ProgressionService")) :: any

local store: any
local players: any
local remoteRoot: Folder
local waits: { number }
local now: number
local svc: any
local logs: { Logger.Entry }

local function richProfile(): any
	local profile = Module.sanitize({})
	profile.playerLevel = 8
	profile.wallet.Scrap = 6000
	profile.materials.Stormglass = 250
	return profile
end

local function newPlayer(userId: number): any
	local p = FakePlayer.new(userId)
	p.Parent = players
	return p
end

describe("ProgressionService", function()
	beforeEach(function()
		Logger.reset()
		logs = {}
		Logger.configure({
			sink = function(entry)
				table.insert(logs, entry)
			end,
		})
		store = FakeDataStore.new()
		players = { Name = "FakePlayers" }
		remoteRoot = Instance.new("Folder")
		waits = {}
		now = 100
		svc = Module.new({
			store = store,
			players = players,
			remoteParent = remoteRoot,
			wait = function(seconds: number)
				table.insert(waits, seconds)
			end,
			clock = function()
				return now
			end,
		})
		svc:Init()
	end)

	afterEach(function()
		svc:Destroy()
		remoteRoot:Destroy()
	end)

	afterAll(function()
		Logger.reset()
	end)

	describe("validateIslandTier", function()
		it("keeps valid tiers and resets invalid ones to 1", function()
			expect(Module.validateIslandTier(3)).toBe(3)
			expect(Module.validateIslandTier(3.9)).toBe(3)
			for _, bad in { 0, -1, Module.MaxTier + 1, 0 / 0, math.huge, "2", nil } :: { any } do
				expect(Module.validateIslandTier(bad)).toBe(1)
			end
		end)
	end)

	describe("sanitize", function()
		it("builds defaults from garbage", function()
			local p = Module.sanitize("not a table")
			expect(p.version).toBe(1)
			expect(p.islandTier).toBe(1)
			expect(p.playerLevel).toBe(1)
			expect(p.reputation).toBe(0)
			expect(p.wallet.Scrap).toBe(0)
		end)
		it("clamps bad numbers and drops non-string material keys", function()
			local p = Module.sanitize({
				islandTier = 2,
				playerLevel = -4,
				reputation = 0 / 0,
				wallet = { Scrap = 12.7, Aether = -3, Unknown = 99 },
				materials = { Stormglass = 5, [1] = 10 },
			})
			expect(p.islandTier).toBe(2)
			expect(p.playerLevel).toBe(1)
			expect(p.reputation).toBe(0)
			expect(p.wallet.Scrap).toBe(12)
			expect(p.wallet.Aether).toBe(0)
			expect((p.wallet :: any).Unknown).toBeNil()
			expect(p.materials.Stormglass).toBe(5)
			expect(p.materials[1 :: any]).toBeNil()
		end)
	end)

	describe("checkRequirements", function()
		local req = Module.Tiers[2]
		it("passes when every requirement is met", function()
			expect(Module.checkRequirements(richProfile(), req).ok).toBe(true)
		end)
		it("rejects each unmet requirement", function()
			local p = richProfile()
			p.playerLevel = 7
			expect(Module.checkRequirements(p, req).reason).toBe("PlayerLevelTooLow")

			p = richProfile()
			p.wallet.Scrap = 4999
			expect(Module.checkRequirements(p, req).reason).toBe("InsufficientFunds")

			p = richProfile()
			p.materials.Stormglass = 199
			expect(Module.checkRequirements(p, req).reason).toBe("InsufficientMaterials")

			p = richProfile()
			expect(Module.checkRequirements(p, Module.Tiers[3]).reason).toBe("ReputationTooLow")
		end)
	end)

	describe("Init", function()
		it("creates the unlock RemoteFunction", function()
			local remote = remoteRoot:FindFirstChild("Remotes")
				and (remoteRoot :: any).Remotes:FindFirstChild("RequestIslandTierUnlock")
			expect(remote).never.toBeNil()
			expect(remote.ClassName).toBe("RemoteFunction")
		end)
	end)

	describe("LoadProfile", function()
		it("returns a sanitized profile", function()
			store.data["player_1"] = { islandTier = 2 }
			local p = svc:LoadProfile(newPlayer(1))
			expect(p.islandTier).toBe(2)
		end)
		it("retries transient failures with increasing waits", function()
			store:failNext(2)
			local p = svc:LoadProfile(newPlayer(1))
			expect(p).never.toBeNil()
			expect(store.calls.get).toBe(3)
			expect(waits).toEqual({ 1, 2 })
			expect(#logs).toBe(2)
			expect(logs[1].code).toBe("DATA_201")
		end)
		it("returns nil after 3 failures", function()
			store:failNext(3)
			expect(svc:LoadProfile(newPlayer(1))).toBeNil()
		end)
	end)

	describe("player join / leave", function()
		it("loads and publishes attributes", function()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			expect(svc:GetProfile(player)).never.toBeNil()
			expect(player:GetAttribute("IslandTier")).toBe(1)
			expect(player:GetAttribute("IslandTierName")).toBe("Outpost")
		end)
		it("kicks when the profile cannot load", function()
			store:failNext(3)
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			expect(player.kickedWith).never.toBeNil()
			expect(svc:GetProfile(player)).toBeNil()
		end)
		it("discards the profile if the player left while loading", function()
			local player = FakePlayer.new(2) -- Parent ~= players
			svc:_onPlayerAdded(player)
			expect(svc:GetProfile(player)).toBeNil()
		end)
		it("saves and clears every player table on leave", function()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			svc:_onPlayerRemoving(player)
			expect(store.calls.update).toBe(1)
			expect(svc:GetProfile(player)).toBeNil()
			expect(svc._dirty[player]).toBeNil()
			expect(svc._lastRequest[player]).toBeNil()
		end)
	end)

	describe("SaveProfile", function()
		it("returns false with no profile", function()
			expect(svc:SaveProfile(newPlayer(1))).toBe(false)
		end)
		it("keeps the dirty flag when the save fails", function()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			svc._dirty[player] = true
			store:failNext(1)
			expect(svc:SaveProfile(player)).toBe(false)
			expect(svc._dirty[player]).toBe(true)
			expect(logs[#logs].code).toBe("DATA_201")
		end)
	end)

	describe("UnlockNextTier", function()
		it("rejects when data is not loaded", function()
			expect(svc:UnlockNextTier(newPlayer(1)).reason).toBe("DataNotLoaded")
		end)
		it("rejects at max tier", function()
			store.data["player_1"] = { islandTier = Module.MaxTier }
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			expect(svc:UnlockNextTier(player).reason).toBe("MaxTierReached")
		end)
		it("leaves state unchanged when requirements fail", function()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			local before = table.clone(svc:GetProfile(player).wallet)
			expect(svc:UnlockNextTier(player).ok).toBe(false)
			expect(svc:GetProfile(player).wallet).toEqual(before)
			expect(svc:GetProfile(player).islandTier).toBe(1)
		end)
		it("deducts costs, advances the tier, publishes and saves", function()
			store.data["player_1"] = richProfile()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			local result = svc:UnlockNextTier(player)
			expect(result.ok).toBe(true)
			expect(result.newTier).toBe(2)
			local p = svc:GetProfile(player)
			expect(p.wallet.Scrap).toBe(1000)
			expect(p.materials.Stormglass).toBe(50)
			expect(player:GetAttribute("IslandTierName")).toBe("Homestead")
			expect(store.calls.update).toBe(1)
			expect(store.data["player_1"].islandTier).toBe(2)
		end)
	end)

	describe("unlock remote handler", function()
		it("rate-limits requests inside the cooldown", function()
			local player = newPlayer(1)
			svc:_onPlayerAdded(player)
			expect(svc:_onUnlockRequest(player).reason).never.toBe("RateLimited")
			now += 0.5
			expect(svc:_onUnlockRequest(player).reason).toBe("RateLimited")
			now += 1
			expect(svc:_onUnlockRequest(player).reason).never.toBe("RateLimited")
		end)
	end)
end)
