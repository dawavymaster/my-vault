--!strict
-- Spec: src/shared/Logger.luau (Testing/TDD-Standards §4–§5: injected sink + clock, no real waits)
local HttpService = game:GetService("HttpService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect, beforeEach, afterAll =
	JestGlobals.describe, JestGlobals.it, JestGlobals.expect, JestGlobals.beforeEach, JestGlobals.afterAll

local Logger = require(ReplicatedStorage:WaitForChild("Logger"))

local captured: { { entry: Logger.Entry, line: string } } = {}
local analyticsHits = 0
local now = 0

local function setup(isStudio: boolean)
	Logger.reset()
	table.clear(captured)
	analyticsHits = 0
	now = 0
	Logger.configure({
		sink = function(entry, line)
			table.insert(captured, { entry = entry, line = line })
		end,
		analytics = function()
			analyticsHits += 1
		end,
		clock = function()
			return now
		end,
		isStudio = isStudio,
	})
end

describe("Logger", function()
	beforeEach(function()
		setup(true)
	end)
	afterAll(function()
		Logger.reset()
	end)

	describe("new", function()
		it("requires a module name", function()
			expect(function()
				Logger.new("")
			end).toThrow()
		end)
	end)

	describe("entry format", function()
		it("emits one decodable JSON line with required fields", function()
			Logger.new("SpecModule"):Info("fnName", "hello", nil, { userId = 1 })
			expect(#captured).toBe(1)
			local decoded = HttpService:JSONDecode(captured[1].line)
			expect(decoded.level).toBe("INFO")
			expect(decoded.module).toBe("SpecModule")
			expect(decoded.fn).toBe("fnName")
			expect(decoded.msg).toBe("hello")
			expect(decoded.context.userId).toBe(1)
			expect(typeof(decoded.ts)).toBe("string")
		end)

		it("adds a trace only for ERROR and CRITICAL", function()
			local log = Logger.new("SpecModule")
			log:Warn("f", "w", "NET_101")
			log:Error("f", "e", "DATA_201")
			expect(captured[1].entry.trace).toBeNil()
			expect(typeof(captured[2].entry.trace)).toBe("string")
		end)

		it("drops non-primitive context values", function()
			Logger.new("SpecModule"):Info("f", "m", nil, { ok = 1, bad = ({} :: any) })
			expect(captured[1].entry.context and captured[1].entry.context.bad).toBeNil()
		end)

		it("defaults a missing WARN+ code to GEN_000", function()
			Logger.new("SpecModule"):Warn("f", "m", nil :: any)
			expect(captured[1].entry.code).toBe("GEN_000")
		end)
	end)

	describe("DEBUG", function()
		it("is emitted in Studio only", function()
			Logger.new("SpecModule"):Debug("f", "studio")
			expect(#captured).toBe(1)
			setup(false)
			Logger.new("SpecModule"):Debug("f", "live")
			expect(#captured).toBe(0)
		end)
	end)

	describe("throttle", function()
		it("allows one code+userId per 10 s", function()
			local log = Logger.new("SpecModule")
			log:Warn("f", "m", "NET_102", { userId = 7 })
			now = 5
			log:Warn("f", "m", "NET_102", { userId = 7 })
			log:Warn("f", "m", "NET_102", { userId = 8 })
			now = 10
			log:Warn("f", "m", "NET_102", { userId = 7 })
			expect(#captured).toBe(3)
		end)
	end)

	describe("analytics", function()
		it("fires for ERROR and CRITICAL only", function()
			local log = Logger.new("SpecModule")
			log:Info("f", "m")
			log:Warn("f", "m", "NET_101")
			log:Error("f", "m", "DATA_201")
			log:Critical("f", "m", "DATA_202")
			expect(analyticsHits).toBe(2)
		end)

		it("survives a failing hook", function()
			Logger.configure({
				analytics = function()
					error("boom")
				end,
			})
			expect(function()
				Logger.new("SpecModule"):Error("f", "m", "DATA_201")
			end).never.toThrow()
		end)
	end)
end)
