--!strict
--[[
	HudLayout (ReplicatedStorage)
	Main HUD layout settings and colours. No UI objects, no yields. Laid out on the UiConfig
	1000 x 560 reference canvas; Responsive shrinks it for phones.
	SAFE_ZONE is the middle of the screen, kept clear for the army: no HUD element may overlap it
	(checked by tests/HudLayout.spec.luau and tools/layout-check.js).
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/HudLayout.spec.luau
]]

export type Rect = { anchor: Vector2, pos: UDim2, size: UDim2 }
export type PixelRect = { x: number, y: number, w: number, h: number }

local HudLayout = {}

HudLayout.FONT = Enum.Font.FredokaOne
HudLayout.STROKE_PX = 3

HudLayout.COLORS = table.freeze({
	text = Color3.new(1, 1, 1),
	textStroke = Color3.fromRGB(15, 15, 30),
	panel = Color3.fromRGB(25, 30, 55),
	power = Color3.fromRGB(255, 90, 90),
	clones = Color3.fromRGB(80, 170, 255),
	coins = Color3.fromRGB(255, 215, 60),
	rate = Color3.fromRGB(150, 255, 170),
	button = Color3.fromRGB(80, 170, 255),
	buttonStroke = Color3.fromRGB(20, 60, 120),
	pop = Color3.fromRGB(255, 220, 80),
})

-- Top-centre row of three pills: Army Power, Clones (+ rate sub-line), Coins.
HudLayout.TOP_BAR = table.freeze({
	anchor = Vector2.new(0.5, 0),
	pos = UDim2.new(0.5, 0, 0, 8),
	size = UDim2.new(0, 600, 0, 56),
	gap = 12,
	pills = table.freeze({ "Power", "Clones", "Coins" }),
})

-- Glossy HUD icons rendered in Blender (Projects/Clone-Army/assets/icons, HudIcons.blend) to the
-- References/ShahClan/21 LihFolk UI Design System/Glossy Icon Style spec; uploaded 2026-11-06.
local ICONS: { [string]: string } = {
	Power = "rbxassetid://129958713202845",
	Clones = "rbxassetid://86662449343301",
	Coins = "rbxassetid://134536862583977",
	Pets = "rbxassetid://72353289157608",
	Raid = "rbxassetid://91342106112082",
	Vault = "rbxassetid://130905937211062",
	Rebirth = "rbxassetid://128902003950938",
}
HudLayout.ICONS = table.freeze(ICONS)

export type PillStyle = { image: string, color: Color3 }
local PILLS: { [string]: PillStyle } = {
	Power = table.freeze({ image = ICONS.Power, color = HudLayout.COLORS.power }),
	Clones = table.freeze({ image = ICONS.Clones, color = HudLayout.COLORS.clones }),
	Coins = table.freeze({ image = ICONS.Coins, color = HudLayout.COLORS.coins }),
}
HudLayout.PILLS = table.freeze(PILLS)
HudLayout.PILL_ICON_PX = 58 -- a touch taller than the pill so it pops over the edge

-- Left-edge vertical rail of square toggles, centred on Y. Rebirth keeps its left-side home here.
HudLayout.SIDE_RAIL = table.freeze({
	anchor = Vector2.new(0, 0.5),
	pos = UDim2.new(0, 12, 0.5, 0),
	buttonPx = 72,
	gap = 10,
	toggles = table.freeze({ "Pets", "Raid", "Vault", "Rebirth" }),
})

HudLayout.CLONE_BUTTON = table.freeze({
	anchor = Vector2.new(0.5, 1),
	pos = UDim2.new(0.5, 0, 1, -16),
	sizePx = 120,
	strokePx = 5,
})

-- Middle 60% x 50% of the canvas: nothing above may overlap it.
HudLayout.SAFE_ZONE = table.freeze({
	anchor = Vector2.new(0.5, 0.5),
	pos = UDim2.fromScale(0.5, 0.45),
	size = UDim2.fromScale(0.6, 0.5),
})

-- Resolves a Rect to pixels on a W x H canvas (same maths as the engine's anchor/pos/size).
function HudLayout.toPixels(r: Rect, w: number, h: number): PixelRect
	local pw = r.size.X.Scale * w + r.size.X.Offset
	local ph = r.size.Y.Scale * h + r.size.Y.Offset
	local px = r.pos.X.Scale * w + r.pos.X.Offset - r.anchor.X * pw
	local py = r.pos.Y.Scale * h + r.pos.Y.Offset - r.anchor.Y * ph
	return { x = px, y = py, w = pw, h = ph }
end

-- Side rail size follows its toggle count.
function HudLayout.railRect(): Rect
	local rail = HudLayout.SIDE_RAIL
	local n = #rail.toggles
	return {
		anchor = rail.anchor,
		pos = rail.pos,
		size = UDim2.fromOffset(rail.buttonPx, n * rail.buttonPx + (n - 1) * rail.gap),
	}
end

-- One square toggle in the rail, by name (Pets / Raid / Vault / Rebirth). Unknown names get slot 1.
function HudLayout.railSlot(name: string): Rect
	local rail = HudLayout.SIDE_RAIL
	local n = #rail.toggles
	local index = table.find(rail.toggles, name) or 1
	local step = rail.buttonPx + rail.gap
	local centre = -(n * rail.buttonPx + (n - 1) * rail.gap) / 2 + (index - 1) * step + rail.buttonPx / 2
	return {
		anchor = rail.anchor,
		pos = UDim2.new(rail.pos.X.Scale, rail.pos.X.Offset, rail.pos.Y.Scale, rail.pos.Y.Offset + centre),
		size = UDim2.fromOffset(rail.buttonPx, rail.buttonPx),
	}
end

-- Popover that opens beside a rail slot (e.g. the vault egg list). User-opened, so it may cover the
-- safe zone like any panel.
function HudLayout.railPopover(name: string, width: number, height: number): Rect
	local slot = HudLayout.railSlot(name)
	local rail = HudLayout.SIDE_RAIL
	return {
		anchor = Vector2.new(0, 0.5),
		pos = slot.pos + UDim2.fromOffset(rail.buttonPx + rail.gap, 0),
		size = UDim2.fromOffset(width, height),
	}
end

function HudLayout.cloneButtonRect(): Rect
	local b = HudLayout.CLONE_BUTTON
	return { anchor = b.anchor, pos = b.pos, size = UDim2.fromOffset(b.sizePx, b.sizePx) }
end

function HudLayout.overlaps(a: PixelRect, b: PixelRect): boolean
	return a.x < b.x + b.w and b.x < a.x + a.w and a.y < b.y + b.h and b.y < a.y + a.h
end

return table.freeze(HudLayout)
