--!strict
-- Spec: src/shared/Remotes.luau (Testing/TDD-Standards §4; uses a throwaway parent, never ReplicatedStorage.Remotes)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect, beforeEach, afterEach =
	JestGlobals.describe, JestGlobals.it, JestGlobals.expect, JestGlobals.beforeEach, JestGlobals.afterEach

local Remotes = require(ReplicatedStorage:WaitForChild("Remotes"))

local root: Folder

describe("Remotes", function()
	beforeEach(function()
		root = Instance.new("Folder")
		root.Name = "RemotesSpecRoot"
	end)
	afterEach(function()
		root:Destroy()
	end)

	describe("registry", function()
		it("knows registered names only", function()
			expect(Remotes.isKnown("CrewLeave")).toBe(true)
			expect(Remotes.isKnown("GiveMeScrap")).toBe(false)
		end)
		it("lists names sorted", function()
			local names = Remotes.names()
			for i = 2, #names do
				expect(names[i - 1] < names[i]).toBe(true)
			end
		end)
		it("throws on unknown definition lookup", function()
			expect(function()
				Remotes.getDefinition("Nope" :: any)
			end).toThrow()
		end)
	end)

	describe("create", function()
		it("creates the Remotes folder and correct class", function()
			local fn = Remotes.createFunction("RequestIslandTierUnlock", root)
			local ev = Remotes.createEvent("CrewLeave", root)
			expect(fn.ClassName).toBe("RemoteFunction")
			expect(ev.ClassName).toBe("RemoteEvent")
			expect(fn.Parent and fn.Parent.Name).toBe("Remotes")
		end)
		it("is idempotent", function()
			local a = Remotes.createEvent("CrewLeave", root)
			local b = Remotes.createEvent("CrewLeave", root)
			expect(a).toBe(b)
		end)
		it("rejects kind mismatches", function()
			expect(function()
				Remotes.createEvent("RequestIslandTierUnlock", root)
			end).toThrow()
			expect(function()
				Remotes.createFunction("CrewLeave", root)
			end).toThrow()
		end)
	end)

	describe("waitFor", function()
		it("returns an existing remote", function()
			local ev = Remotes.createEvent("CrewStateChanged", root)
			expect(Remotes.waitForEvent("CrewStateChanged", 0.1, root)).toBe(ev)
		end)
		it("returns nil when the folder or remote is missing", function()
			expect(Remotes.waitForEvent("CrewStateChanged", 0.1, root)).toBeNil()
			Remotes.createEvent("CrewLeave", root)
			expect(Remotes.waitForEvent("CrewStateChanged", 0.1, root)).toBeNil()
		end)
		it("returns nil for the wrong class", function()
			Remotes.createFunction("RequestIslandTierUnlock", root)
			expect(Remotes.waitForEvent("RequestIslandTierUnlock", 0.1, root)).toBeNil()
		end)
	end)
end)
