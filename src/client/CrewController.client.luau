--!strict
--[[
	CrewController (StarterPlayerScripts)
	Client-side input for inviting players to a crew and a panel showing the current crew state.

	Sources: GDD/Core-Loop/Crew-Roles, Crew-Formation-and-Matchmaking.

	RemoteEvents (registered in src/shared/Remotes.luau; no server handler / CrewService exists yet):
	  CrewSendInvite     client → server  (target: Player)
	  CrewInviteResponse client → server  (inviterUserId: number, accepted: boolean)
	  CrewLeave          client → server  ()
	  CrewInviteReceived server → client  (inviterUserId: number, inviterName: string)
	  CrewStateChanged   server → client  (state: CrewState)
	The server must validate every request; the client only sends intent.
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local localPlayer = Players.LocalPlayer
local playerGui = localPlayer:WaitForChild("PlayerGui") :: PlayerGui

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

type CrewRole = "Cutter" | "WardenBreaker" | "Rigger" | "MedicMechanic" | "Navigator" | "None"

type CrewMember = {
	userId: number,
	displayName: string,
	role: CrewRole,
}

type CrewState = {
	crewId: string?,
	leaderUserId: number?,
	members: { CrewMember },
	openSlot: boolean, -- backfill allowed (Shallows phase only)
}

local ROLE_LABELS: { [CrewRole]: string } = {
	Cutter = "Cutter",
	WardenBreaker = "Warden-breaker",
	Rigger = "Rigger",
	MedicMechanic = "Medic-Mechanic",
	Navigator = "Navigator",
	None = "No role",
}

local TOGGLE_ACTION = "ToggleCrewPanel"
local TOGGLE_KEY = Enum.KeyCode.C
local REMOTE_TIMEOUT = 10

--------------------------------------------------------------------------------
-- Remotes
--------------------------------------------------------------------------------

local RemoteRegistry = require(ReplicatedStorage:WaitForChild("Remotes"))
local Logger = require(ReplicatedStorage:WaitForChild("Logger"))
local log = Logger.new("CrewController")

local function getRemote(name: RemoteRegistry.RemoteName): RemoteEvent?
	local remote = RemoteRegistry.waitForEvent(name, REMOTE_TIMEOUT)
	if not remote then
		log:Warn("getRemote", `RemoteEvent '{name}' missing (no server handler yet)`, "NET_101")
	end
	return remote
end

local Remotes = {
	SendInvite = getRemote("CrewSendInvite"),
	InviteResponse = getRemote("CrewInviteResponse"),
	Leave = getRemote("CrewLeave"),
	InviteReceived = getRemote("CrewInviteReceived"),
	StateChanged = getRemote("CrewStateChanged"),
}

--------------------------------------------------------------------------------
-- State
--------------------------------------------------------------------------------

local currentState: CrewState = { crewId = nil, leaderUserId = nil, members = {}, openSlot = false }

local function parseRole(value: unknown): CrewRole
	if typeof(value) == "string" and ROLE_LABELS[value :: CrewRole] then
		return value :: CrewRole
	end
	return "None"
end

-- Server payloads arrive untyped; rebuild them into a known shape.
local function parseState(raw: unknown): CrewState?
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
						role = parseRole(m.role),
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

local screenGui = make("ScreenGui", { Name = "CrewUI", ResetOnSpawn = false }, playerGui) :: ScreenGui

local panel = make("Frame", {
	Name = "CrewPanel",
	AnchorPoint = Vector2.new(1, 0.5),
	Position = UDim2.new(1, -16, 0.5, 0),
	Size = UDim2.fromOffset(260, 320),
	BackgroundColor3 = Color3.fromRGB(24, 28, 36),
	Visible = false,
}, screenGui) :: Frame
make("UIPadding", {
	PaddingTop = UDim.new(0, 8),
	PaddingBottom = UDim.new(0, 8),
	PaddingLeft = UDim.new(0, 8),
	PaddingRight = UDim.new(0, 8),
}, panel)
make("UIListLayout", { Padding = UDim.new(0, 6), SortOrder = Enum.SortOrder.LayoutOrder }, panel)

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

local headerLabel = label("Crew", 1, panel)
local statusLabel = label("", 2, panel)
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

local invitePrompt = make("Frame", {
	Name = "InvitePrompt",
	AnchorPoint = Vector2.new(0.5, 0),
	Position = UDim2.new(0.5, 0, 0, 16),
	Size = UDim2.fromOffset(300, 96),
	BackgroundColor3 = Color3.fromRGB(24, 28, 36),
	Visible = false,
}, screenGui) :: Frame
make("UIListLayout", { Padding = UDim.new(0, 6), SortOrder = Enum.SortOrder.LayoutOrder }, invitePrompt)
local promptLabel = label("", 1, invitePrompt)
local acceptButton = button("Accept", 2, invitePrompt)
local declineButton = button("Decline", 3, invitePrompt)

local function render()
	for _, child in memberList:GetChildren() do
		if child:IsA("TextLabel") then
			child:Destroy()
		end
	end

	local inCrew = #currentState.members > 0
	headerLabel.Text = if inCrew then `Crew ({#currentState.members})` else "Crew (solo)"
	statusLabel.Text = if currentState.openSlot then "Open slot: on" else "Open slot: off"
	leaveButton.Visible = inCrew

	local isLeader = currentState.leaderUserId == localPlayer.UserId
	inviteButton.Active = not inCrew or isLeader
	inviteButton.AutoButtonColor = inviteButton.Active

	for i, member in currentState.members do
		local crown = if member.userId == currentState.leaderUserId then "★ " else ""
		label(`{crown}{member.displayName} — {ROLE_LABELS[member.role]}`, i, memberList)
	end
end

--------------------------------------------------------------------------------
-- Input
--------------------------------------------------------------------------------

local function findPlayer(query: string): Player?
	local needle = string.lower(query)
	if needle == "" then
		return nil
	end
	for _, player in Players:GetPlayers() do
		if player ~= localPlayer
			and (string.lower(player.Name) == needle or string.lower(player.DisplayName) == needle)
		then
			return player
		end
	end
	return nil
end

local function sendInvite()
	if not inviteButton.Active then
		return
	end
	local target = findPlayer(inviteBox.Text)
	if not target then
		statusLabel.Text = "Player not found in this server"
		return
	end
	local remote = Remotes.SendInvite
	if remote then
		remote:FireServer(target)
		statusLabel.Text = `Invite sent to {target.DisplayName}`
		inviteBox.Text = ""
	end
end

local pendingInviterId: number? = nil

local function respondToInvite(accepted: boolean)
	local inviterId = pendingInviterId
	pendingInviterId = nil
	invitePrompt.Visible = false
	local remote = Remotes.InviteResponse
	if inviterId and remote then
		remote:FireServer(inviterId, accepted)
	end
end

inviteButton.Activated:Connect(sendInvite)
inviteBox.FocusLost:Connect(function(enterPressed: boolean)
	if enterPressed then
		sendInvite()
	end
end)
leaveButton.Activated:Connect(function()
	local remote = Remotes.Leave
	if remote then
		remote:FireServer()
	end
end)
acceptButton.Activated:Connect(function()
	respondToInvite(true)
end)
declineButton.Activated:Connect(function()
	respondToInvite(false)
end)

ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState): Enum.ContextActionResult
	if inputState == Enum.UserInputState.Begin then
		panel.Visible = not panel.Visible
	end
	return Enum.ContextActionResult.Pass
end, true, TOGGLE_KEY)
ContextActionService:SetTitle(TOGGLE_ACTION, "Crew")

--------------------------------------------------------------------------------
-- Server events
--------------------------------------------------------------------------------

local inviteReceived = Remotes.InviteReceived
if inviteReceived then
	inviteReceived.OnClientEvent:Connect(function(inviterUserId: unknown, inviterName: unknown)
		if typeof(inviterUserId) ~= "number" or typeof(inviterName) ~= "string" then
			return
		end
		pendingInviterId = inviterUserId
		promptLabel.Text = `{inviterName} invited you to their crew`
		invitePrompt.Visible = true
	end)
end

local stateChanged = Remotes.StateChanged
if stateChanged then
	stateChanged.OnClientEvent:Connect(function(raw: unknown)
		local state = parseState(raw)
		if state then
			currentState = state
			render()
		end
	end)
end

render()
