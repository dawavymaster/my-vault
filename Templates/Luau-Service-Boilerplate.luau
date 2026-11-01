--!strict
--[[
	TemplateService (ServerScriptService.Services)

	HOW TO USE: copy to src/server/Services/<Name>Service.luau, then replace every
	"Template" with <Name>. Delete sections you don't need.

	Standards: Luau-Architecture (Init/Start lifecycle), Security-Standards (remote checks),
	Memory-Management (Maid per lifetime), DataStore-Protocol (if this service saves data).
	Loaded by src/server/Runtime.server.luau, which calls :Init() on every Service, then :Start().
]]

local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local REMOTE_NAME = "TemplateRequest"
local REQUEST_COOLDOWN = 0.5 -- seconds between requests per player
local MAX_PAYLOAD_LENGTH = 32

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

export type PlayerState = {
	joinedAt: number,
}

type Fields = {
	_maid: Maid.Maid, -- lifetime of the service
	_playerMaids: { [Player]: Maid.Maid }, -- lifetime of each player
	_states: { [Player]: PlayerState },
	_lastRequest: { [Player]: number },
	_remote: RemoteEvent?,
}

local TemplateService = {}
TemplateService.__index = TemplateService

export type TemplateService = typeof(setmetatable({} :: Fields, TemplateService))

--------------------------------------------------------------------------------
-- Construction
--------------------------------------------------------------------------------

function TemplateService.new(): TemplateService
	local self: Fields = {
		_maid = Maid.new(),
		_playerMaids = {},
		_states = {},
		_lastRequest = {},
		_remote = nil,
	}
	return setmetatable(self, TemplateService)
end

local function getRemotesFolder(): Folder
	local existing = ReplicatedStorage:FindFirstChild("Remotes")
	if existing and existing:IsA("Folder") then
		return existing
	end
	local folder = Instance.new("Folder")
	folder.Name = "Remotes"
	folder.Parent = ReplicatedStorage
	return folder
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

-- Runs before any Start(). Must not yield. Create instances and remotes here.
function TemplateService.Init(self: TemplateService)
	local remote = Instance.new("RemoteEvent")
	remote.Name = REMOTE_NAME
	remote.Parent = getRemotesFolder()
	self._remote = self._maid:Give(remote)
end

-- Runs after every Init(). May yield. Connect events and call other services here.
function TemplateService.Start(self: TemplateService)
	self._maid:Give(Players.PlayerAdded:Connect(function(player: Player)
		self:_onPlayerAdded(player)
	end))
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:_onPlayerRemoving(player)
	end))
	for _, player in Players:GetPlayers() do
		task.spawn(self._onPlayerAdded, self, player)
	end

	local remote = self._remote
	if remote then
		self._maid:Give(remote.OnServerEvent:Connect(function(player: Player, payload: unknown)
			self:_onRequest(player, payload)
		end))
	end
end

function TemplateService.Destroy(self: TemplateService)
	for player in self._playerMaids do
		self:_onPlayerRemoving(player)
	end
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Players
--------------------------------------------------------------------------------

function TemplateService._onPlayerAdded(self: TemplateService, player: Player)
	if self._playerMaids[player] then
		return -- already set up (PlayerAdded raced the initial loop)
	end
	local maid = Maid.new()
	self._playerMaids[player] = maid
	self._states[player] = { joinedAt = os.time() }

	maid:Give(player.CharacterAdded:Connect(function(_character: Model)
		-- Per-character setup. Use a separate maid cleaned on CharacterRemoving if needed.
	end))
end

function TemplateService._onPlayerRemoving(self: TemplateService, player: Player)
	local maid = self._playerMaids[player]
	self._playerMaids[player] = nil
	self._states[player] = nil
	self._lastRequest[player] = nil
	if maid then
		maid:Clean()
	end
end

--------------------------------------------------------------------------------
-- Remote handling (never trust the client)
--------------------------------------------------------------------------------

function TemplateService._allow(self: TemplateService, player: Player): boolean
	local now = os.clock()
	if now - (self._lastRequest[player] or 0) < REQUEST_COOLDOWN then
		return false
	end
	self._lastRequest[player] = now
	return true
end

function TemplateService._onRequest(self: TemplateService, player: Player, payload: unknown)
	if not self:_allow(player) then
		return
	end
	if typeof(payload) ~= "string" or #payload == 0 or #payload > MAX_PAYLOAD_LENGTH then
		return -- reject silently
	end
	local state = self._states[player]
	if not state then
		return -- player not set up yet
	end
	-- Check and apply in one synchronous block (no yields between them).
end

--------------------------------------------------------------------------------
-- Public API (for other Services)
--------------------------------------------------------------------------------

function TemplateService.GetState(self: TemplateService, player: Player): PlayerState?
	return self._states[player]
end

return TemplateService.new()
