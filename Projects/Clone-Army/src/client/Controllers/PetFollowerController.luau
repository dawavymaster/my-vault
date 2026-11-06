--!strict
--[[
	PetFollowerController (StarterPlayerScripts.Controllers)
	Owns one PetView per player so everyone's equipped pets are visible. Other players' pets are
	hidden beyond OTHER_VIEW_DISTANCE studs from the camera (checked once a second).
	Views read only the replicated "PetRarities" player attribute (set by PetService).
	Standards: System/Luau-Architecture, System/Memory-Management (views destroyed on
	PlayerRemoving and in Destroy; cull loop in _maid).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local PetView = require(script.Parent.Parent:WaitForChild("Views"):WaitForChild("PetView"))

local OTHER_VIEW_DISTANCE = 250
local CULL_INTERVAL = 1

type Fields = {
	_maid: Maid.Maid,
	_views: { [Player]: PetView.Handle },
}

local PetFollowerController = {}
PetFollowerController.__index = PetFollowerController

export type PetFollowerController = typeof(setmetatable({} :: Fields, PetFollowerController))

function PetFollowerController.new(): PetFollowerController
	local self: Fields = { _maid = Maid.new(), _views = {} }
	return setmetatable(self, PetFollowerController)
end

function PetFollowerController.Init(_self: PetFollowerController) end

function PetFollowerController.Start(self: PetFollowerController)
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_add(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		local view = self._views[player]
		self._views[player] = nil
		if view then
			view:Destroy()
		end
	end))
	for _, player in Players:GetPlayers() do
		self:_add(player)
	end
	self._maid:Give(function()
		for _, view in self._views do
			view:Destroy()
		end
		table.clear(self._views)
	end)
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(CULL_INTERVAL)
			self:_cull()
		end
	end))
end

function PetFollowerController.Destroy(self: PetFollowerController)
	self._maid:Clean()
end

function PetFollowerController._add(self: PetFollowerController, player: Player)
	if not self._views[player] then
		self._views[player] = PetView.new(player)
	end
end

function PetFollowerController._cull(self: PetFollowerController)
	local camera = workspace.CurrentCamera
	if not camera then
		return
	end
	for player, view in self._views do
		if player ~= Players.LocalPlayer then
			local pos = view:GetRootPosition()
			view:SetVisible(pos ~= nil and (pos - camera.CFrame.Position).Magnitude <= OTHER_VIEW_DISTANCE)
		end
	end
end

return PetFollowerController.new()
