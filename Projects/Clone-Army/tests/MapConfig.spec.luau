--!strict
-- Spec: Projects/Clone-Army/src/shared/MapConfig.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local Lane = require(ReplicatedStorage:WaitForChild("LaneConfig"))
local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))

describe("MapConfig", function()
	describe("zoneStartZ / zoneLength", function()
		it("zone 1 starts at the lane origin and zones tile end to end", function()
			expect(Map.zoneStartZ(1)).toBe(Lane.ORIGIN.Z)
			expect(Map.zoneStartZ(2)).toBe(Lane.ORIGIN.Z - Map.zoneLength())
		end)
		it("the last wall of a zone sits inside that zone", function()
			for zone = 1, Lane.ZONE_COUNT do
				local z = Lane.wallZ(zone, Lane.WALLS_PER_ZONE)
				expect(z <= Map.zoneStartZ(zone)).toBe(true)
				expect(z >= Map.zoneStartZ(zone) - Map.zoneLength()).toBe(true)
			end
		end)
	end)

	describe("THEMES", function()
		it("has exactly one theme per zone", function()
			expect(#Map.THEMES).toBe(Lane.ZONE_COUNT)
		end)
	end)

	describe("propsFor", function()
		it("is deterministic", function()
			local a, b = Map.propsFor(3), Map.propsFor(3)
			expect(#a).toBe(#b)
			expect(a[5].x).toBe(b[5].x)
			expect(a[5].kind).toBe(b[5].kind)
		end)
		it("places the configured count on both sides", function()
			expect(#Map.propsFor(1)).toBe(Map.PROPS_PER_SIDE * 2)
		end)
		it("keeps every prop clear of the lane and inside its zone", function()
			for zone = 1, Lane.ZONE_COUNT do
				for _, prop in Map.propsFor(zone) do
					expect(prop.x >= Map.CLEARANCE).toBe(true)
					expect(prop.x <= Map.CLEARANCE + Map.SPREAD).toBe(true)
					expect(prop.t > 0 and prop.t < 1).toBe(true)
					expect(prop.side == 1 or prop.side == -1).toBe(true)
				end
			end
		end)
		it("only uses kinds from the zone's theme", function()
			for zone = 1, Lane.ZONE_COUNT do
				local allowed: { [string]: boolean } = {}
				for _, kind in Map.THEMES[zone].kinds do
					allowed[kind] = true
				end
				for _, prop in Map.propsFor(zone) do
					expect(allowed[prop.kind]).toBe(true)
				end
			end
		end)
		it("returns nothing for an invalid zone", function()
			expect(#Map.propsFor(0)).toBe(0)
			expect(#Map.propsFor(99)).toBe(0)
			expect(#Map.propsFor(1.5)).toBe(0)
		end)
	end)

	describe("MOODS / zoneAtZ", function()
		it("has one mood per zone", function()
			expect(#Map.MOODS).toBe(Lane.ZONE_COUNT)
		end)
		it("maps the hub to zone 1 and each zone's middle to itself", function()
			expect(Map.zoneAtZ(50)).toBe(1)
			expect(Map.zoneAtZ(Lane.ORIGIN.Z)).toBe(1)
			for zone = 1, Lane.ZONE_COUNT do
				expect(Map.zoneAtZ(Map.zoneStartZ(zone) - Map.zoneLength() / 2)).toBe(zone)
			end
		end)
		it("clamps past the lane end and ignores NaN", function()
			expect(Map.zoneAtZ(-1e9)).toBe(Lane.ZONE_COUNT)
			expect(Map.zoneAtZ(0 / 0)).toBe(1)
		end)
	end)
end)
