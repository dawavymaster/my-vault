--!strict
--[[
	LeaderboardService (ServerScriptService.Services)
	Global "Top Rebirths" board beside spawn, backed by an OrderedDataStore (key = UserId,
	value = rebirths). Scores are written when a player rebirths (Submit), every SUBMIT_INTERVAL
	for online players and when they leave, and only if the value changed. The board refreshes
	every REFRESH_INTERVAL. Without DataStore access (unpublished Studio place) it shows "offline".

	Standards: System/Luau-Architecture, System/DataStore-Protocol §2 (pcall every call, never
	block gameplay; this store is display-only, the profile stays the source of truth),
	System/Memory-Management (board in the service maid; per-player cache cleared on leave).
	Copied from Templates/Luau-Service-Boilerplate.luau.
]]

local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local ServerScriptService = game:GetService("ServerScriptService")

local Config = require(ReplicatedStorage:WaitForChild("CloneConfig"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local DataService = require(ServerScriptService:WaitForChild("Services"):WaitForChild("DataService"))

local log = Logger.new("LeaderboardService")

local STORE_NAME = "CloneArmyRebirths_v1"
local ROWS = 10
local REFRESH_INTERVAL = 60
local SUBMIT_INTERVAL = 300
local BOARD_CFRAME = CFrame.new(-34, 10, -6) -- left of spawn, unrotated: Right face (+X) faces the lane
local BOARD_SIZE = Vector3.new(1, 18, 22)

type Fields = {
	_maid: Maid.Maid,
	_store: OrderedDataStore?,
	_submitted: { [Player]: number }, -- last value written per player
	_names: { [number]: string }, -- userId -> name cache
	_rows: { TextLabel },
	_status: TextLabel?,
}

local LeaderboardService = {}
LeaderboardService.__index = LeaderboardService

export type LeaderboardService = typeof(setmetatable({} :: Fields, LeaderboardService))

function LeaderboardService.new(): LeaderboardService
	local self: Fields = { _maid = Maid.new(), _store = nil, _submitted = {}, _names = {}, _rows = {}, _status = nil }
	return setmetatable(self, LeaderboardService)
end

--------------------------------------------------------------------------------
-- Board
--------------------------------------------------------------------------------

function LeaderboardService._build(self: LeaderboardService): Part
	local board = Instance.new("Part")
	board.Name = "Leaderboard"
	board.Anchored = true
	board.Size = BOARD_SIZE
	board.CFrame = BOARD_CFRAME
	board.Color = Color3.fromRGB(30, 30, 45)
	board.Material = Enum.Material.SmoothPlastic

	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Right
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 25
	gui.LightInfluence = 0
	gui.Parent = board

	local function label(name: string, y: number, h: number, text: string, color: Color3): TextLabel
		local l = Instance.new("TextLabel")
		l.Name = name
		l.BackgroundTransparency = 1
		l.Position = UDim2.fromScale(0.05, y)
		l.Size = UDim2.fromScale(0.9, h)
		l.Font = Enum.Font.FredokaOne
		l.TextScaled = true
		l.TextColor3 = color
		l.TextStrokeTransparency = 0.3
		l.TextXAlignment = Enum.TextXAlignment.Left
		l.Text = text
		l.Parent = gui
		return l
	end
	local title = label("Title", 0.02, 0.1, "🏆 Top Rebirths", Color3.fromRGB(255, 215, 60))
	title.TextXAlignment = Enum.TextXAlignment.Center
	for i = 1, ROWS do
		table.insert(self._rows, label(`Row{i}`, 0.14 + (i - 1) * 0.078, 0.07, "", Color3.new(1, 1, 1)))
	end
	self._status = label("Status", 0.93, 0.05, "Loading…", Color3.fromRGB(180, 180, 190))
	return board
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function LeaderboardService.Init(self: LeaderboardService)
	local ok, store = pcall(DataStoreService.GetOrderedDataStore, DataStoreService, STORE_NAME)
	if ok then
		self._store = store
	end
	local board = self:_build()
	board.Parent = workspace
	self._maid:Give(board)
end

function LeaderboardService.Start(self: LeaderboardService)
	self._maid:Give(Players.PlayerRemoving:Connect(function(player: Player)
		self:Submit(player)
		self._submitted[player] = nil
	end))
	self._maid:Give(task.spawn(function()
		while true do
			self:_refresh()
			task.wait(REFRESH_INTERVAL)
		end
	end))
	self._maid:Give(task.spawn(function()
		while true do
			task.wait(SUBMIT_INTERVAL)
			for _, player in Players:GetPlayers() do
				self:Submit(player)
			end
		end
	end))
end

function LeaderboardService.Destroy(self: LeaderboardService)
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Store I/O (yields; never called inside gameplay checks)
--------------------------------------------------------------------------------

-- Writes the player's rebirth count if it changed. Safe to call any time (spawns its own thread).
function LeaderboardService.Submit(self: LeaderboardService, player: Player)
	local store = self._store
	local profile = DataService:GetProfile(player)
	if not (store and profile) or profile.rebirths <= 0 or self._submitted[player] == profile.rebirths then
		return
	end
	local value, userId = profile.rebirths, player.UserId
	self._submitted[player] = value
	task.spawn(function()
		local ok, err = pcall(store.SetAsync, store, tostring(userId), value)
		if not ok then
			if self._submitted[player] == value then
				self._submitted[player] = nil -- retry on the next submit
			end
			log:Warn("submit", `SetAsync failed: {tostring(err)}`, "DATA_201", { userId = userId })
		end
	end)
end

function LeaderboardService._name(self: LeaderboardService, userId: number): string
	local cached = self._names[userId]
	if cached then
		return cached
	end
	local ok, name = pcall(Players.GetNameFromUserIdAsync, Players, userId)
	local resolved = if ok and typeof(name) == "string" then name else `#{userId}`
	self._names[userId] = resolved
	return resolved
end

function LeaderboardService._refresh(self: LeaderboardService)
	local store, status = self._store, self._status
	if not status then
		return
	end
	if not store then
		status.Text = "Leaderboard offline (publish the place to enable)"
		return
	end
	local ok, pages = pcall(store.GetSortedAsync, store, false, ROWS)
	if not ok then
		status.Text = "Leaderboard offline (publish the place to enable)"
		log:Warn("refresh", `GetSortedAsync failed: {tostring(pages)}`, "DATA_201")
		return
	end
	local entries = (pages :: DataStorePages):GetCurrentPage()
	for i, row in self._rows do
		local entry = entries[i]
		if entry then
			local userId = tonumber(entry.key) or 0
			row.Text = `{i}. {self:_name(userId)}  ♻ {Config.format(entry.value)}`
		else
			row.Text = ""
		end
	end
	status.Text = if #entries == 0 then "No rebirths yet. Be the first!" else "Updates every minute"
end

return LeaderboardService.new()
