--!strict
--[[
	CloneArmyController (StarterPlayerScripts.Controllers)
	Owns one ArmyView per player in the server, so every player sees every army:
	- local player: Config.MAX_RENDERED units, fade when near the camera;
	- other players: Config.OTHER_RENDERED units, hidden beyond OTHER_VIEW_DISTANCE studs
	  (checked once a second) and capped to the MAX_OTHER_ARMIES nearest.
	Views read only replicated player attributes (Clones, Rebirths), so no extra remotes.

	Standards: System/Luau-Architecture, System/Memory-Management (views destroyed on
	PlayerRemoving and in Destroy; cull loop in _maid), Engineering-Rules §21 (render caps).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local ArmyView = require(script.Parent.Parent:WaitForChild("Views"):WaitForChild("ArmyView"))

local OTHER_VIEW_DISTANCE = 250 -- studs from the camera
local MAX_OTHER_ARMIES = 8 -- nearest other armies drawn at once
local CULL_INTERVAL = 1

type Fields = {
	_maid: Maid.Maid,
	_views: { [Player]: ArmyView.Handle },
}

local CloneArmyController = {}
CloneArmyController.__index = CloneArmyController

export type CloneArmyController = typeof(setmetatable({} :: Fields, CloneArmyController))

function CloneArmyController.new(): CloneArmyController
	local self: Fields = { _maid = Maid.new(), _views = {} }
	return setmetatable(self, CloneArmyController)
end

function CloneArmyController.Init(_self: CloneArmyController) end

function CloneArmyController.Start(self: CloneArmyController)
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_add(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_remove(player)
	end))
	for _, player in Players:GetPlayers() do
		self:_add(player)
	end
	self._maid:Give(function()
		for player in self._views do
			self:_remove(player)
		end
	end)
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(CULL_INTERVAL)
			self:_cull()
		end
	end))
end

function CloneArmyController.Destroy(self: CloneArmyController)
	self._maid:Clean()
end

function CloneArmyController._add(self: CloneArmyController, player: Player)
	if self._views[player] then
		return
	end
	local isLocal = player == Players.LocalPlayer
	self._views[player] = ArmyView.new(player, {
		maxUnits = if isLocal then Config.MAX_RENDERED else Config.OTHER_RENDERED,
		fadeNearCamera = isLocal,
	})
	if not isLocal then
		self:_cull()
	end
end

function CloneArmyController._remove(self: CloneArmyController, player: Player)
	local view = self._views[player]
	self._views[player] = nil
	if view then
		view:Destroy()
	end
end

-- Shows the nearest MAX_OTHER_ARMIES other armies within OTHER_VIEW_DISTANCE; hides the rest.
function CloneArmyController._cull(self: CloneArmyController)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	local camPos = camera.CFrame.Position
	local near: { { view: ArmyView.Handle, dist: number } } = {}
	for player, view in self._views do
		if player ~= Players.LocalPlayer then
			local pos = view:GetRootPosition()
			local dist = if pos then (pos - camPos).Magnitude else math.huge
			if dist <= OTHER_VIEW_DISTANCE then
				table.insert(near, { view = view, dist = dist })
			else
				view:SetVisible(false)
			end
		end
	end
	table.sort(near, function(a, b)
		return a.dist < b.dist
	end)
	for i, entry in near do
		entry.view:SetVisible(i <= MAX_OTHER_ARMIES)
	end
end

return CloneArmyController.new()
