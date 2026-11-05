--!strict
--[[
	UiConfig (ReplicatedStorage)
	Responsive UI rule: every ScreenGui gets a UIScale of
	  clamp(min(W / REF_WIDTH, H / REF_HEIGHT), MIN_SCALE, 1)
	so the HUD is always laid out on a canvas of at least REF_WIDTH x REF_HEIGHT (every panel and
	button column fits 1000 x 560 below the top bar; checked by tools/layout-check.js) and then
	shrunk to the real screen. Desktop stays at 1; a landscape phone (667 x 375) gets ~0.67, which
	keeps buttons around 87 x 32 px.
	Standards: System/Luau-Architecture §1.4 (shared = pure rules).
	Spec: Projects/Clone-Army/tests/UiConfig.spec.luau
]]

local UiConfig = {}

UiConfig.REF_WIDTH = 1000
UiConfig.REF_HEIGHT = 560
UiConfig.MIN_SCALE = 0.5 -- below this text gets unreadable; very narrow portrait screens clamp here

function UiConfig.scaleFor(width: number, height: number): number
	if width <= 0 or height <= 0 or width ~= width or height ~= height then
		return 1
	end
	return math.clamp(math.min(width / UiConfig.REF_WIDTH, height / UiConfig.REF_HEIGHT), UiConfig.MIN_SCALE, 1)
end

return table.freeze(UiConfig)
