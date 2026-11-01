--!strict
-- Spec: src/client/Controllers/CrewController.luau — pure logic only (Testing/TDD-Standards §4: Controllers).
-- UI wiring is covered by QA/Playtest-Checklist. Runs server-side: LocalPlayer is nil, Init/Start are never called.
local ServerStorage = game:GetService("ServerStorage")
local StarterPlayer = game:GetService("StarterPlayer")

local JestGlobals = require(ServerStorage:WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local CrewController = require(
	StarterPlayer:WaitForChild("StarterPlayerScripts"):WaitForChild("Controllers"):WaitForChild("CrewController")
) :: any

describe("CrewController", function()
	describe("parseRole", function()
		it("accepts known roles", function()
			expect(CrewController.parseRole("Rigger")).toBe("Rigger")
		end)
		it("maps anything else to None", function()
			for _, bad in { "Admin", 5, nil, {} } :: { any } do
				expect(CrewController.parseRole(bad)).toBe("None")
			end
		end)
	end)

	describe("parseState", function()
		it("rejects non-tables", function()
			expect(CrewController.parseState("x")).toBeNil()
			expect(CrewController.parseState(nil)).toBeNil()
		end)
		it("rebuilds a valid payload", function()
			local s = CrewController.parseState({
				crewId = "c1",
				leaderUserId = 10,
				openSlot = true,
				members = { { userId = 10, displayName = "Ana", role = "Navigator" } },
			})
			expect(s.crewId).toBe("c1")
			expect(s.leaderUserId).toBe(10)
			expect(s.openSlot).toBe(true)
			expect(s.members).toEqual({ { userId = 10, displayName = "Ana", role = "Navigator" } })
		end)
		it("drops malformed members and wrong-typed fields", function()
			local s = CrewController.parseState({
				crewId = 5,
				leaderUserId = "10",
				openSlot = "yes",
				members = { { userId = "x", displayName = "Bad" }, "junk", { userId = 2, displayName = "Bo", role = "Hacker" } } :: { any },
			})
			expect(s.crewId).toBeNil()
			expect(s.leaderUserId).toBeNil()
			expect(s.openSlot).toBe(false)
			expect(#s.members).toBe(1)
			expect(s.members[1].role).toBe("None")
		end)
	end)

	describe("findPlayer", function()
		local me = { Name = "Me", DisplayName = "Me" }
		local ana = { Name = "ana_99", DisplayName = "Ana" }
		local list = { me, ana }
		it("matches Name or DisplayName case-insensitively", function()
			expect(CrewController.findPlayer("ANA_99", list, me)).toBe(ana)
			expect(CrewController.findPlayer("ana", list, me)).toBe(ana)
		end)
		it("never returns the excluded (local) player", function()
			expect(CrewController.findPlayer("me", list, me)).toBeNil()
		end)
		it("returns nil for empty or unknown queries", function()
			expect(CrewController.findPlayer("", list, me)).toBeNil()
			expect(CrewController.findPlayer("zed", list, me)).toBeNil()
		end)
	end)

	describe("emptyState", function()
		it("returns a fresh solo state each call", function()
			local a, b = CrewController.emptyState(), CrewController.emptyState()
			expect(a).never.toBe(b)
			expect(#a.members).toBe(0)
		end)
	end)
end)
