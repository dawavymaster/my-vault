--!strict
--[[
	ZoneAtmosphereController (StarterPlayerScripts.Controllers)
	Tints Lighting (ambient, fog, time of day) to the zone the local character stands in, easing
	between moods so crossing a zone arch feels like entering a new world. Display only.
	Moods: MapConfig.MOODS. Standards: System/Memory-Management (maid owns the loop and Atmosphere).
]]

local Lighting = game:GetService("Lighting")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local TweenService = game:GetService("TweenService")

local Map = require(ReplicatedStorage:WaitForChild("MapConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

local CHECK_INTERVAL = 0.5
local EASE = TweenInfo.new(3, Enum.EasingStyle.Sine, Enum.EasingDirection.InOut)

type Fields = {
	_maid: Maid.Maid,
	_zone: number,
	_atmosphere: Atmosphere?,
	_running: boolean,
}

local ZoneAtmosphereController = {}
ZoneAtmosphereController.__index = ZoneAtmosphereController

export type ZoneAtmosphereController = typeof(setmetatable({} :: Fields, ZoneAtmosphereController))

function ZoneAtmosphereController.new(): ZoneAtmosphereController
	local self: Fields = { _maid = Maid.new(), _zone = 0, _atmosphere = nil, _running = false }
	return setmetatable(self, ZoneAtmosphereController)
end

function ZoneAtmosphereController.Init(self: ZoneAtmosphereController)
	local atmosphere = Lighting:FindFirstChildOfClass("Atmosphere")
	if atmosphere == nil then
		atmosphere = Instance.new("Atmosphere")
		atmosphere.Density = 0.25
		atmosphere.Offset = 0.1
		atmosphere.Parent = Lighting
		self._maid:Give(atmosphere)
	end
	self._atmosphere = atmosphere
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
end

function ZoneAtmosphereController.Start(self: ZoneAtmosphereController)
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
