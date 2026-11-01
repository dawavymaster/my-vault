--!strict
--[[
	TemplateController (StarterPlayerScripts.Controllers)

	HOW TO USE: copy to src/client/Controllers/<Name>Controller.luau, then replace every
	"Template" with <Name>. Delete sections you don't need.

	Standards: Luau-Architecture (Init/Start lifecycle), Security-Standards (send intent only,
	validate server payloads), Memory-Management (Maid per lifetime).
	Loaded by src/client/Runtime.client.luau, which calls :Init() on every Controller, then :Start().
]]

local ContextActionService = game:GetService("ContextActionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Maid = require(ReplicatedStorage:WaitForChild("Maid"))

--------------------------------------------------------------------------------
-- Config
--------------------------------------------------------------------------------

local REMOTE_NAME = "TemplateRequest"
local REMOTE_TIMEOUT = 10
local TOGGLE_ACTION = "ToggleTemplate"
local TOGGLE_KEY = Enum.KeyCode.T

--------------------------------------------------------------------------------
-- Types
--------------------------------------------------------------------------------

-- Display copy of server state. Never sent back to the server as truth.
type ViewState = {
	visible: boolean,
	message: string,
}

type Fields = {
	_maid: Maid.Maid, -- lifetime of the controller
	_uiMaid: Maid.Maid, -- lifetime of the current screen
	_player: Player,
	_state: ViewState,
	_remote: RemoteEvent?,
	_gui: ScreenGui?,
	_label: TextLabel?,
}

local TemplateController = {}
TemplateController.__index = TemplateController

export type TemplateController = typeof(setmetatable({} :: Fields, TemplateController))

--------------------------------------------------------------------------------
-- Construction
--------------------------------------------------------------------------------

function TemplateController.new(): TemplateController
	local self: Fields = {
		_maid = Maid.new(),
		_uiMaid = Maid.new(),
		_player = Players.LocalPlayer,
		_state = { visible = false, message = "" },
		_remote = nil,
		_gui = nil,
		_label = nil,
	}
	return setmetatable(self, TemplateController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

-- Runs before any Start(). Must not yield. Build UI and bind input here.
function TemplateController.Init(self: TemplateController)
	self:_buildUi()

	ContextActionService:BindAction(TOGGLE_ACTION, function(_: string, inputState: Enum.UserInputState)
		if inputState == Enum.UserInputState.Begin then
			self:_setState({ visible = not self._state.visible, message = self._state.message })
		end
		return Enum.ContextActionResult.Pass
	end, false, TOGGLE_KEY)
	self._maid:Give(function()
		ContextActionService:UnbindAction(TOGGLE_ACTION)
	end)
end

-- Runs after every Init(). May yield. Wait for remotes and connect server events here.
function TemplateController.Start(self: TemplateController)
	local remotes = ReplicatedStorage:WaitForChild("Remotes", REMOTE_TIMEOUT)
	local remote = remotes and remotes:WaitForChild(REMOTE_NAME, REMOTE_TIMEOUT)
	if not (remote and remote:IsA("RemoteEvent")) then
		warn(`[TemplateController] RemoteEvent '{REMOTE_NAME}' not found`)
		return
	end
	self._remote = remote

	self._maid:Give(remote.OnClientEvent:Connect(function(payload: unknown)
		if typeof(payload) ~= "string" then
			return -- validate server payload shape
		end
		self:_setState({ visible = self._state.visible, message = payload })
	end))
end

function TemplateController.Destroy(self: TemplateController)
	self._uiMaid:Clean()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- State & rendering
--------------------------------------------------------------------------------

function TemplateController._setState(self: TemplateController, nextState: ViewState)
	self._state = nextState
	self:_render()
end

function TemplateController._render(self: TemplateController)
	local gui, label = self._gui, self._label
	if not (gui and label) then
		return
	end
	gui.Enabled = self._state.visible
	label.Text = self._state.message
end

function TemplateController._buildUi(self: TemplateController)
	self._uiMaid:Clean()
	local playerGui = self._player:FindFirstChildOfClass("PlayerGui")
	if not playerGui then
		return
	end

	local gui = Instance.new("ScreenGui")
	gui.Name = "TemplateUI"
	gui.ResetOnSpawn = false
	gui.Enabled = false

	local label = Instance.new("TextLabel")
	label.Name = "Message"
	label.AnchorPoint = Vector2.new(0.5, 0)
	label.Position = UDim2.new(0.5, 0, 0, 16)
	label.Size = UDim2.fromOffset(300, 40)
	label.Parent = gui

	gui.Parent = playerGui
	self._gui = self._uiMaid:Give(gui) -- destroying the gui also disconnects its children's events
	self._label = label
	self:_render()
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function TemplateController.Request(self: TemplateController, intent: string)
	local remote = self._remote
	if remote then
		remote:FireServer(intent)
	end
end

return TemplateController.new()
