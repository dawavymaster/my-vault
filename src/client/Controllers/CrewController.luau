--!strict
--[[
	CrewController (StarterPlayerScripts.Controllers)
	Client-side input for inviting players to a crew and a panel showing the current crew state.

	Sources: GDD/Core-Loop/Crew-Roles, Crew-Formation-and-Matchmaking.
	Standards: Luau-Architecture (Init/Start), Security-Standards (send intent only, validate server
	payloads), Memory-Management (controller Maid + UI Maid), Error-Handling-Protocols (Logger).
	Built from Templates/Luau-Controller-Boilerplate.luau. Refactor of the old CrewController.client.luau (T-017).

	RemoteEvents (registered in src/shared/Remotes.luau; no CrewService handler exists yet):
	  CrewSendInvite     client → server  (target: Player)
	  CrewInviteResponse client → server  (inviterUserId: number, accepted: boolean)
	  CrewLeave          client → server  ()
	  CrewInviteReceived server → client  (inviterUserId: number, inviterName: string)
	  CrewStateChanged   server → client  (state: CrewState)
	The server must validate every request; the client only sends intent.

	Pure logic (parseRole, parseState, findPlayer) is exposed as static functions for unit tests
	(Testing/TDD-Standards §4: Controllers).
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("Remotes"))

local log = Logger.new("CrewController")

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local TOGGLE_ACTION = "ToggleCrewPanel"
local TOGGLE_KEY = Enum.KeyCode.C
local TOGGLE_GAMEPAD = Enum.KeyCode.ButtonSelect
local REMOTE_TIMEOUT = 10

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

export type CrewRole = "Cutter" | "WardenBreaker" | "Rigger" | "MedicMechanic" | "Navigator" | "None"

export type CrewMember = {
	userId: number,
	displayName: string,
	role: CrewRole,
}

-- Display copy of server state. Never sent back to the server as truth.
export type CrewState = {
	crewId: string?,
	leaderUserId: number?,
	members: { CrewMember },
	openSlot: boolean, -- backfill allowed (Shallows phase only)
}

-- Minimal player shape findPlayer reads (real Player or a test double).
export type PlayerLike = { Name: string, DisplayName: string }

type Ui = {
	gui: ScreenGui,
	panel: Frame,
	header: TextLabel,
	status: TextLabel,
	memberList: Frame,
	inviteBox: TextBox,
	inviteButton: TextButton,
	leaveButton: TextButton,
	prompt: Frame,
	promptLabel: TextLabel,
	acceptButton: TextButton,
	declineButton: TextButton,
}

type RemoteSet = {
	SendInvite: RemoteEvent?,
	InviteResponse: RemoteEvent?,
	Leave: RemoteEvent?,
	InviteReceived: RemoteEvent?,
	StateChanged: RemoteEvent?,
}

type Fields = {
	_maid: Maid.Maid, -- lifetime of the controller
	_uiMaid: Maid.Maid, -- lifetime of the current screen
	_player: Player,
	_state: CrewState,
	_pendingInviterId: number?,
	_remotes: RemoteSet,
	_ui: Ui?,
}

local ROLE_LABELS: { [CrewRole]: string } = {
	Cutter = "Cutter",
	WardenBreaker = "Warden-breaker",
	Rigger = "Rigger",
	MedicMechanic = "Medic-Mechanic",
	Navigator = "Navigator",
	None = "No role",
}

local CrewController = {}
CrewController.__index = CrewController
CrewController.RoleLabels = table.freeze(ROLE_LABELS)

export type CrewController = typeof(setmetatable({} :: Fields, CrewController))

--------------------------------------------------------------------------------
-- Pure logic (unit tested)
--------------------------------------------------------------------------------

function CrewController.emptyState(): CrewState
	return { crewId = nil, leaderUserId = nil, members = {}, openSlot = false }
end

function CrewController.parseRole(value: unknown): CrewRole
	if typeof(value) == "string" and ROLE_LABELS[value :: CrewRole] then
		return value :: CrewRole
	end
	return "None"
end

-- Server payloads arrive untyped; rebuild them into a known shape.
function CrewController.parseState(raw: unknown): CrewState?
	if typeof(raw) ~= "table" then
		return nil
	end
	local data = raw :: { [string]: unknown }
	local members: { CrewMember } = {}
	local rawMembers = data.members
	if typeof(rawMembers) == "table" then
		for _, entry in rawMembers :: { unknown } do
			if typeof(entry) == "table" then
				local m = entry :: { [string]: unknown }
				if typeof(m.userId) == "number" and typeof(m.displayName) == "string" then
					table.insert(members, {
						userId = m.userId :: number,
						displayName = m.displayName :: string,
						role = CrewController.parseRole(m.role),
					})
				end
			end
		end
	end
	return {
		crewId = if typeof(data.crewId) == "string" then data.crewId :: string else nil,
		leaderUserId = if typeof(data.leaderUserId) == "number" then data.leaderUserId :: number else nil,
		members = members,
		openSlot = data.openSlot == true,
	}
end

-- Case-insensitive match on Name or DisplayName, excluding `exclude` (the local player).
function CrewController.findPlayer(query: string, candidates: { PlayerLike }, exclude: PlayerLike?): PlayerLike?
	local needle = string.lower(query)
	if needle == "" then
		return nil
	end
	for _, player in candidates do
		if player ~= exclude
			and (string.lower(player.Name) == needle or string.lower(player.DisplayName) == needle)
		then
			return player
		end
	end
	return nil
end

--------------------------------------------------------------------------------
-- Construction
--------------------------------------------------------------------------------

function CrewController.new(): CrewController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_state = CrewController.emptyState(),
		_pendingInviterId = nil,
		_remotes = {},
		_ui = nil,
	}
	return setmetatable(self, CrewController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

-- Runs before any Start(). Must not yield. Build UI and bind input here.
function CrewController.Init(self: CrewController)
	self:_buildUi()

	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState): Enum.ContextActionResult
		local ui = self._ui
		if inputState == Enum.UserInputState.Begin and ui then
			ui.panel.Visible = not ui.panel.Visible
		end
		return Enum.ContextActionResult.Pass
	end, true, TOGGLE_KEY, TOGGLE_GAMEPAD) -- true = touch button (Tech-Stack §4 platforms)
	ContextActionService:SetTitle(TOGGLE_ACTION, "Crew")
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

-- Runs after every Init(). May yield. Wait for remotes and connect server events here.
function CrewController.Start(self: CrewController)
	local function get(name: Remotes.RemoteName): RemoteEvent?
		local remote = Remotes.waitForEvent(name, REMOTE_TIMEOUT)
		if not remote then
			log:Warn("Start", `RemoteEvent '{name}' missing (no server handler yet)`, "NET_101")
		end
		return remote
	end
	self._remotes = {
		SendInvite = get("CrewSendInvite"),
		InviteResponse = get("CrewInviteResponse"),
		Leave = get("CrewLeave"),
		InviteReceived = get("CrewInviteReceived"),
		StateChanged = get("CrewStateChanged"),
	}

	local inviteReceived = self._remotes.InviteReceived
	if inviteReceived then
		self._maid:Give(inviteReceived.OnClientEvent:Connect(function(inviterUserId: unknown, inviterName: unknown)
			if typeof(inviterUserId) ~= "number" or typeof(inviterName) ~= "string" then
				return
			end
			self:_showInvite(inviterUserId, inviterName)
		end))
	end

	local stateChanged = self._remotes.StateChanged
	if stateChanged then
		self._maid:Give(stateChanged.OnClientEvent:Connect(function(raw: unknown)
			local state = CrewController.parseState(raw)
			if state then
				self._state = state
				self:_render()
			end
		end))
	end
end

function CrewController.Destroy(self: CrewController)
	self._uiMaid:Clean()
	self._maid:Clean()
	self._ui = nil
end

--------------------------------------------------------------------------------
-- Public API (for other Controllers)
--------------------------------------------------------------------------------

function CrewController.GetState(self: CrewController): CrewState
	return self._state
end

--------------------------------------------------------------------------------
-- UI
--------------------------------------------------------------------------------

local function make<T>(className: string, props: { [string]: any }, parent: Instance?): T
	local inst = Instance.new(className :: any)
	for key, value in props do
		(inst :: any)[key] = value
	end
	inst.Parent = parent
	return (inst :: any) :: T
end

local function label(text: string, order: number, parent: Instance): TextLabel
	return make("TextLabel", {
		Text = text,
		LayoutOrder = order,
		Size = UDim2.new(1, 0, 0, 22),
		BackgroundTransparency = 1,
		TextColor3 = Color3.new(1, 1, 1),
		TextXAlignment = Enum.TextXAlignment.Left,
		Font = Enum.Font.GothamMedium,
		TextSize = 14,
	}, parent) :: TextLabel
end

local function button(text: string, order: number, parent: Instance): TextButton
	return make("TextButton", {
		Text = text,
		LayoutOrder = order,
		Size = UDim2.new(1, 0, 0, 28),
		BackgroundColor3 = Color3.fromRGB(52, 96, 160),
		TextColor3 = Color3.new(1, 1, 1),
		Font = Enum.Font.GothamBold,
		TextSize = 14,
	}, parent) :: TextButton
end

function CrewController._buildUi(self: CrewController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		log:Warn("_buildUi", "PlayerGui missing", "GEN_000")
		return
	end

	local gui = make("ScreenGui", { Name = "CrewUI", ResetOnSpawn = false }) :: ScreenGui

	local panel = make("Frame", {
		Name = "CrewPanel",
		AnchorPoint = Vector2.new(1, 0.5),
		Position = UDim2.new(1, -16, 0.5, 0),
		Size = UDim2.fromOffset(260, 320),
		BackgroundColor3 = Color3.fromRGB(24, 28, 36),
		Visible = false,
	}, gui) :: Frame
	make("UIPadding", {
		PaddingTop = UDim.new(0, 8),
		PaddingBottom = UDim.new(0, 8),
		PaddingLeft = UDim.new(0, 8),
		PaddingRight = UDim.new(0, 8),
	}, panel)
	make("UIListLayout", { Padding = UDim.new(0, 6), SortOrder = Enum.SortOrder.LayoutOrder }, panel)

	local header = label("Crew", 1, panel)
	local status = label("", 2, panel)
	local memberList = make("Frame", {
		Name = "Members",
		LayoutOrder = 3,
		Size = UDim2.new(1, 0, 0, 140),
		BackgroundTransparency = 1,
	}, panel) :: Frame
	make("UIListLayout", { Padding = UDim.new(0, 2), SortOrder = Enum.SortOrder.LayoutOrder }, memberList)

	local inviteBox = make("TextBox", {
		LayoutOrder = 4,
		PlaceholderText = "Player name",
		Text = "",
		ClearTextOnFocus = false,
		Size = UDim2.new(1, 0, 0, 28),
		BackgroundColor3 = Color3.fromRGB(40, 44, 54),
		TextColor3 = Color3.new(1, 1, 1),
		Font = Enum.Font.Gotham,
		TextSize = 14,
	}, panel) :: TextBox
	local inviteButton = button("Invite", 5, panel)
	local leaveButton = button("Leave crew", 6, panel)

	local prompt = make("Frame", {
		Name = "InvitePrompt",
		AnchorPoint = Vector2.new(0.5, 0),
		Position = UDim2.new(0.5, 0, 0, 16),
		Size = UDim2.fromOffset(300, 96),
		BackgroundColor3 = Color3.fromRGB(24, 28, 36),
		Visible = false,
	}, gui) :: Frame
	make("UIListLayout", { Padding = UDim.new(0, 6), SortOrder = Enum.SortOrder.LayoutOrder }, prompt)
	local promptLabel = label("", 1, prompt)
	local acceptButton = button("Accept", 2, prompt)
	local declineButton = button("Decline", 3, prompt)

	-- Destroying the gui disconnects its children's events; connections are also given to the UI maid.
	self._uiMaid:Give(gui)
	self._uiMaid:Give(inviteButton.Activated:Connect(function()
		self:_sendInvite()
	end))
	self._uiMaid:Give(inviteBox.FocusLost:Connect(function(enterPressed: boolean)
		if enterPressed then
			self:_sendInvite()
		end
	end))
	self._uiMaid:Give(leaveButton.Activated:Connect(function()
		local remote = self._remotes.Leave
		if remote then
			remote:FireServer()
		end
	end))
	self._uiMaid:Give(acceptButton.Activated:Connect(function()
		self:_respondToInvite(true)
	end))
	self._uiMaid:Give(declineButton.Activated:Connect(function()
		self:_respondToInvite(false)
	end))

	gui.Parent = playerGui
	self._ui = {
		gui = gui,
		panel = panel,
		header = header,
		status = status,
		memberList = memberList,
		inviteBox = inviteBox,
		inviteButton = inviteButton,
		leaveButton = leaveButton,
		prompt = prompt,
		promptLabel = promptLabel,
		acceptButton = acceptButton,
		declineButton = declineButton,
	}
	self:_render()
end

function CrewController._render(self: CrewController)
	local ui = self._ui
	if not ui then
		return
	end
	local state = self._state

	for _, child in ui.memberList:GetChildren() do
		if child:IsA("TextLabel") then
			child:Destroy()
		end
	end

	local inCrew = #state.members > 0
	ui.header.Text = if inCrew then `Crew ({#state.members})` else "Crew (solo)"
	ui.status.Text = if state.openSlot then "Open slot: on" else "Open slot: off"
	ui.leaveButton.Visible = inCrew

	local isLeader = state.leaderUserId == self._player.UserId
	ui.inviteButton.Active = not inCrew or isLeader
	ui.inviteButton.AutoButtonColor = ui.inviteButton.Active

	for i, member in state.members do
		local crown = if member.userId == state.leaderUserId then "★ " else ""
		label(`{crown}{member.displayName} — {ROLE_LABELS[member.role]}`, i, ui.memberList)
	end
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function CrewController._sendInvite(self: CrewController)
	local ui = self._ui
	if not (ui and ui.inviteButton.Active) then
		return
	end
	local found = CrewController.findPlayer(ui.inviteBox.Text, Players:GetPlayers() :: any, self._player :: any)
	local target = found :: any :: Player? -- candidates were real Players
	if not target then
		ui.status.Text = "Player not found in this server"
		return
	end
	local remote = self._remotes.SendInvite
	if remote then
		remote:FireServer(target)
		ui.status.Text = `Invite sent to {target.DisplayName}`
		ui.inviteBox.Text = ""
	end
end

function CrewController._showInvite(self: CrewController, inviterUserId: number, inviterName: string)
	local ui = self._ui
	if not ui then
		return
	end
	self._pendingInviterId = inviterUserId
	ui.promptLabel.Text = `{inviterName} invited you to their crew`
	ui.prompt.Visible = true
end

function CrewController._respondToInvite(self: CrewController, accepted: boolean)
	local inviterId = self._pendingInviterId
	self._pendingInviterId = nil
	local ui = self._ui
	if ui then
		ui.prompt.Visible = false
	end
	local remote = self._remotes.InviteResponse
	if inviterId and remote then
		remote:FireServer(inviterId, accepted)
	end
end

return CrewController.new()
