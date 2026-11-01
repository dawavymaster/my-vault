--!strict
-- Spec: src/shared/ErrorCodes.luau (Testing/TDD-Standards §4; System/Error-Handling-Protocols §2)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local ErrorCodes = require(ReplicatedStorage:WaitForChild("ErrorCodes"))

describe("ErrorCodes", function()
	describe("get", function()
		it("returns the definition for a known code", function()
			local def = ErrorCodes.get("DATA_202")
			expect(def.severity).toBe("CRITICAL")
			expect(def.retryable).toBe(false)
		end)
		it("falls back to GEN_000 for unknown codes", function()
			expect(ErrorCodes.get("NOPE_999")).toBe(ErrorCodes.get("GEN_000"))
		end)
	end)

	describe("isValid", function()
		it("distinguishes known and unknown codes", function()
			expect(ErrorCodes.isValid("NET_101")).toBe(true)
			expect(ErrorCodes.isValid("NET_999")).toBe(false)
		end)
	end)

	describe("isRetryable", function()
		it("matches the protocol table", function()
			expect(ErrorCodes.isRetryable("DATA_201")).toBe(true)
			expect(ErrorCodes.isRetryable("HTTP_501")).toBe(true)
			expect(ErrorCodes.isRetryable("NET_101")).toBe(false)
		end)
	end)

	describe("ok / fail", function()
		it("builds a success Result", function()
			local r = ErrorCodes.ok(42)
			expect(r.ok).toBe(true)
			expect((r :: any).value).toBe(42)
		end)
		it("builds a failure Result with the generic message by default", function()
			local r = ErrorCodes.fail("ECO_301") :: any
			expect(r.ok).toBe(false)
			expect(r.code).toBe("ECO_301")
			expect(r.message).toBe("Insufficient funds")
		end)
		it("keeps a custom message", function()
			local r = ErrorCodes.fail("ECO_301", "need 5 more") :: any
			expect(r.message).toBe("need 5 more")
		end)
	end)

	describe("publicMessage", function()
		it("returns only the generic message", function()
			expect(ErrorCodes.publicMessage("AUTH_601")).toBe("Permission denied")
		end)
	end)

	it("is frozen", function()
		expect(table.isfrozen(ErrorCodes)).toBe(true)
	end)
end)
