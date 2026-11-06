--!strict
-- Spec: Projects/Clone-Army/src/shared/HudLayout.luau (Testing/TDD-Standards §4: every public function)
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local JestGlobals = require(game:GetService("ServerStorage"):WaitForChild("DevPackages"):WaitForChild("JestGlobals")) :: any
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

local L = require(ReplicatedStorage:WaitForChild("HudLayout"))

-- Canvases the HUD really gets (viewport / UiConfig scale, minus the 58 px Roblox top bar).
local CANVASES = { { 1000, 502 }, { 1000, 475 }, { 1000, 504 }, { 780, 1572 }, { 1920, 1022 } }

describe("HudLayout.toPixels", function()
	it("applies anchor, scale and offset", function()
		local r = L.toPixels({ anchor = Vector2.new(0.5, 1), pos = UDim2.new(0.5, 0, 1, -16), size = UDim2.fromOffset(120, 120) }, 1000, 500)
		expect(r.x).toBe(440)
		expect(r.y).toBe(364)
		expect(r.w).toBe(120)
		expect(r.h).toBe(120)
	end)
end)

describe("HudLayout.railRect", function()
	it("is tall enough for every toggle plus gaps", function()
		local n = #L.SIDE_RAIL.toggles
		local r = L.toPixels(L.railRect(), 1000, 500)
		expect(r.h).toBe(n * L.SIDE_RAIL.buttonPx + (n - 1) * L.SIDE_RAIL.gap)
		expect(r.w).toBe(L.SIDE_RAIL.buttonPx)
	end)
end)

describe("HudLayout.railSlot", function()
	it("stacks every toggle inside the rail, top to bottom, without overlap", function()
		local rail = L.toPixels(L.railRect(), 1000, 500)
		local prevBottom = -math.huge
		for _, name in L.SIDE_RAIL.toggles do
			local s = L.toPixels(L.railSlot(name), 1000, 500)
			expect(s.w).toBe(L.SIDE_RAIL.buttonPx)
			expect(s.y >= rail.y - 1e-6 and s.y + s.h <= rail.y + rail.h + 1e-6).toBe(true)
			expect(s.y >= prevBottom).toBe(true)
			prevBottom = s.y + s.h
		end
	end)
	it("falls back to slot 1 for unknown names", function()
		local first = L.toPixels(L.railSlot(L.SIDE_RAIL.toggles[1]), 1000, 500)
		expect(L.toPixels(L.railSlot("Nope"), 1000, 500).y).toBe(first.y)
	end)
end)

describe("HudLayout.railPopover", function()
	it("opens just right of its slot, centred on it", function()
		local s = L.toPixels(L.railSlot("Vault"), 1000, 500)
		local p = L.toPixels(L.railPopover("Vault", 300, 40), 1000, 500)
		expect(p.x).toBe(s.x + s.w + L.SIDE_RAIL.gap)
		expect(p.y + p.h / 2).toBe(s.y + s.h / 2)
	end)
end)

describe("HudLayout.cloneButtonRect", function()
	it("is a square of sizePx", function()
		local r = L.toPixels(L.cloneButtonRect(), 1000, 500)
		expect(r.w).toBe(L.CLONE_BUTTON.sizePx)
		expect(r.h).toBe(L.CLONE_BUTTON.sizePx)
	end)
end)

describe("HudLayout.overlaps", function()
	it("detects overlap and treats touching edges as clear", function()
		expect(L.overlaps({ x = 0, y = 0, w = 10, h = 10 }, { x = 5, y = 5, w = 10, h = 10 })).toBe(true)
		expect(L.overlaps({ x = 0, y = 0, w = 10, h = 10 }, { x = 10, y = 0, w = 10, h = 10 })).toBe(false)
	end)
end)

describe("HudLayout safe zone", function()
	it("stays clear of the top bar, side rail and CLONE! button on every canvas", function()
		for _, c in CANVASES do
			local w, h = c[1], c[2]
			local zone = L.toPixels(L.SAFE_ZONE, w, h)
			for _, rect in { L.TOP_BAR :: any, L.railRect(), L.cloneButtonRect() } do
				expect(L.overlaps(zone, L.toPixels(rect, w, h))).toBe(false)
			end
		end
	end)
end)
