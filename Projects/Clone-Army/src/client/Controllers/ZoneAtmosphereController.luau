--!strict
--[[
	ZoneAtmosphereController (StarterPlayerScripts.Controllers)
	When the local character enters a zone:
	- eases Lighting (ambient, fog, time of day) to the zone's mood (MapConfig.MOODS)
	- pops a big pink entry banner "ZONE n: NAME / RECOMMENDED POWER x" (reference: +1 Anime Eyes
	  "STAGE 1 / RECOMMENDED CHAKRA 10", References/Games/Plus1-Anime-Eyes).
	Display only. Standards: System/Memory-Management (maid owns the loop, Atmosphere and banner GUI).
]]

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))
local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local CHECK_INTERVAL = 0.5
local EASE = TweenInfo.new(3, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)
local BANNER_HOLD = 2.2
local BANNER_PINK = Color3.fromRGB(255, 40, 140)
local BANNER_CYAN = Color3.fromRGB(110, 240, 255)

type Fields = {
	_maid: Maid.Maid,
	_zone: number,
	_atmosphere: Atmosphere?,
	_running: boolean,
	_banner: Frame?,
	_title: TextLabel?,
	_sub: TextLabel?,
	_scale: UIScale?,
	_bannerToken: number,
}

local ZoneAtmosphereController = {}
ZoneAtmosphereController.__index = ZoneAtmosphereController

export type ZoneAtmosphereController = typeof(setmetatable({} :: Fields, ZoneAtmosphereController))

function ZoneAtmosphereController.new(): ZoneAtmosphereController
	local self: Fields = {
		_maid = Maid.new(),
		_zone = 0,
		_atmosphere = nil,
		_running = false,
		_banner = nil,
		_title = nil,
		_sub = nil,
		_scale = nil,
		_bannerToken = 0,
	}
	return setmetatable(self, ZoneAtmosphereController)
end

local function stroke(parent: Instance, thickness: number)
	local s = Instance.new("UIStroke")
	s.Thickness = thickness
	s.Color = Color3.new(0, 0, 0)
	s.Parent = parent
end

function ZoneAtmosphereController.Init(self: ZoneAtmosphereController)
	local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")
	if atmosphere == nil then
		atmosphere = Instance.new("Atmosphere")
		-- Light haze only: the reference look is crisp, saturated colour.
		atmosphere.Density = 0.1
		atmosphere.Offset = 0
		atmosphere.Haze = 0
		atmosphere.Parent = Lighting
		self._maid:Give(atmosphere)
	end
	self._atmosphere = atmosphere
end

-- Built in Start: waiting for PlayerGui may yield, and Init must not.
function ZoneAtmosphereController._buildBanner(self: ZoneAtmosphereController)
	local gui = Instance.new("ScreenGui")
	gui.Name = "ZoneBanner"
	gui.ResetOnSpawn = false
	gui.IgnoreGuiInset = true
	gui.DisplayOrder = 5
	local banner = Instance.new("Frame")
	banner.AnchorPoint = Vector2.new(0.5, 0.5)
	banner.Position = UDim2.fromScale(0.5, 0.26)
	banner.Size = UDim2.fromScale(0.5, 0.17)
	banner.BackgroundColor3 = BANNER_PINK
	banner.BackgroundTransparency = 1
	banner.BorderSizePixel = 0
	banner.Visible = false
	local scale = Instance.new("UIScale")
	scale.Parent = banner
	local ratio = Instance.new("UISizeConstraint")
	ratio.MinSize = Vector2.new(280, 80)
	ratio.Parent = banner
	local title = Instance.new("TextLabel")
	title.BackgroundTransparency = 1
	title.Position = UDim2.fromScale(0.05, 0.08)
	title.Size = UDim2.fromScale(0.9, 0.52)
	title.Font = Enum.Font.FredokaOne
	title.TextScaled = true
	title.TextColor3 = Color3.new(1, 1, 1)
	stroke(title, 4)
	title.Parent = banner
	local sub = Instance.new("TextLabel")
	sub.BackgroundTransparency = 1
	sub.Position = UDim2.fromScale(0.1, 0.62)
	sub.Size = UDim2.fromScale(0.8, 0.3)
	sub.Font = Enum.Font.FredokaOne
	sub.TextScaled = true
	sub.TextColor3 = BANNER_CYAN
	stroke(sub, 3)
	sub.Parent = banner
	banner.Parent = gui
	gui.Parent = Players.LocalPlayer:WaitForChild("PlayerGui")
	self._maid:Give(gui)
	self._banner, self._title, self._sub, self._scale = banner, title, sub, scale
end

function ZoneAtmosphereController._showBanner(self: ZoneAtmosphereController, zone: number)
	local banner, title, sub, scale = self._banner, self._title, self._sub, self._scale
	if not (banner and title and sub and scale) then
		return
	end
	local text, hp = Map.bannerFor(zone)
	if text == "" then
		return
	end
	self._bannerToken += 1
	local token = self._bannerToken
	title.Text = text
	sub.Text = `RECOMMENDED POWER {Config.format(hp)}`
	banner.Visible = true
	banner.BackgroundTransparency = 0.15
	title.TextTransparency, sub.TextTransparency = 0, 0
	scale.Scale = 0.6
	TweenService:Create(scale, TweenInfo.new(0.35, Enum.EasingStyle.Back, Enum.EasingDirection.Out), { Scale = 1 }):Play()
	task.delay(BANNER_HOLD, function()
		if token ~= self._bannerToken then
			return -- a newer banner took over
		end
		local fade = TweenInfo.new(0.5)
		TweenService:Create(banner, fade, { BackgroundTransparency = 1 }):Play()
		TweenService:Create(title, fade, { TextTransparency = 1 }):Play()
		TweenService:Create(sub, fade, { TextTransparency = 1 }):Play()
		task.delay(0.55, function()
			if token == self._bannerToken then
				banner.Visible = false
			end
		end)
	end)
end

function ZoneAtmosphereController._apply(self: ZoneAtmosphereController, zone: number)
	local mood = Map.MOODS[zone]
	if mood == nil then
		return
	end
	self._zone = zone
	TweenService:Create(Lighting, EASE, { OutdoorAmbient = mood.ambient, ClockTime = mood.clock }):Play()
	local atmosphere = self._atmosphere
	if atmosphere then
		TweenService:Create(atmosphere, EASE, { Color = mood.fog, Decay = mood.fog }):Play()
	end
	Lighting.FogColor = mood.fog
	Lighting.FogEnd = mood.fogEnd
	self:_showBanner(zone)
end

function ZoneAtmosphereController.Start(self: ZoneAtmosphereController)
	self:_buildBanner()
	self._running = true
	self._maid:Give(function()
		self._running = false
	end)
	self._maid:Give(task.spawn(function()
		while self._running do
			local character = Players.LocalPlayer.Character
			local root = character and character:FindFirstChild("HumanoidRootPart") :: BasePart?
			if root then
				local zone = Map.zoneAtZ(root.Position.Z)
				if zone ~= self._zone then
					self:_apply(zone)
				end
			end
			task.wait(CHECK_INTERVAL)
		end
	end))
end

function ZoneAtmosphereController.Destroy(self: ZoneAtmosphereController)
	self._maid:Clean()
end

return ZoneAtmosphereController.new()
