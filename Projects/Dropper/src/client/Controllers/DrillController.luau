--!strict
--[[
	DrillController (StarterPlayerScripts.Controllers)
	Unlock prompts for the Multi-Drill pads on the LOCAL player's own plot.

	Why ProximityPrompts (not a shop row): a drill slot is a physical place on the plot, so buying it
	where it stands reads better and teaches the layout. Why created on the CLIENT: a server prompt
	replicates to everyone; a client-created prompt exists only for this player, so only the owner
	ever sees "Unlock Drill #2: $ 15,000" (visitors and neighbours see nothing). The prompt only SENDS
	INTENT (PurchaseDrillSlot(index)); DropperService checks ownership, order and Currency, and the
	server-set plot attribute "OwnedSlots" is what hides a prompt after a purchase.

	Prompt text comes from DropperConfig.drillSlotPromptText, so it always matches the server cost.

	Standards: System/Security-Standards (intent only; server result shown as-is),
	System/Memory-Management (Maid per plot binding; prompts destroyed when the plot changes hands),
	System/Tech-Stack §4 (prompts work for keyboard E, gamepad X and touch).
	Copied from Templates/Luau-Controller-Boilerplate.luau.
]]

local CollectionService = game:GetService("CollectionService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage:WaitForChild("DropperConfig"))
local Maid = require(ReplicatedStorage:WaitForChild("Maid"))
local Remotes = require(ReplicatedStorage:WaitForChild("DropperRemotes"))

local TOAST_TIME = 2.5

type Fields = {
	_maid: Maid.Maid,
	_player: Player,
	_remote: RemoteFunction?,
	_plotMaid: Maid.Maid?, -- prompts + listeners for the plot we currently own
	_plot: Model?,
	_prompts: { [number]: ProximityPrompt },
	_pending: boolean,
	_toast: TextLabel?,
	_toastToken: number,
}

local DrillController = {}
DrillController.__index = DrillController

export type DrillController = typeof(setmetatable({} :: Fields, DrillController))

function DrillController.new(): DrillController
	local self: Fields = {
		_maid = Maid.new(),
		_player = Players.LocalPlayer,
		_remote = nil,
		_plotMaid = nil,
		_plot = nil,
		_prompts = {},
		_pending = false,
		_toast = nil,
		_toastToken = 0,
	}
	return setmetatable(self, DrillController)
end

--------------------------------------------------------------------------------
-- Lifecycle
--------------------------------------------------------------------------------

function DrillController.Init(_self: DrillController) end

function DrillController.Start(self: DrillController)
	self:_buildToast()
	local remote = Remotes.waitFor("PurchaseDrillSlot")
	if remote and remote:IsA("RemoteFunction") then
		self._remote = remote
	else
		warn("[DrillController] PurchaseDrillSlot remote not found")
	end

	-- Watch every plot's owner: whichever one becomes ours gets prompts.
	local function watch(model: Instance)
		self._maid:Give(model:GetAttributeChangedSignal("OwnerUserId"):Connect(function()
			self:_findOwnPlot()
		end))
	end
	for _, model in CollectionService:GetTagged(Config.PLOT_TAG) do
		watch(model)
	end
	self._maid:Give(CollectionService:GetInstanceAddedSignal(Config.PLOT_TAG):Connect(function(model: Instance)
		watch(model) -- streamed in later
		self:_findOwnPlot()
	end))
	self:_findOwnPlot()
end

function DrillController.Destroy(self: DrillController)
	self:_unbind()
	self._maid:Clean()
end

--------------------------------------------------------------------------------
-- Plot binding
--------------------------------------------------------------------------------

function DrillController._findOwnPlot(self: DrillController)
	local mine: Model? = nil
	for _, model in CollectionService:GetTagged(Config.PLOT_TAG) do
		if model:IsA("Model") and model:GetAttribute("OwnerUserId") == self._player.UserId then
			mine = model
			break
		end
	end
	if mine == self._plot then
		return
	end
	self:_unbind()
	if mine then
		self:_bind(mine)
	end
end

function DrillController._unbind(self: DrillController)
	local maid = self._plotMaid
	self._plotMaid = nil
	self._plot = nil
	table.clear(self._prompts)
	if maid then
		maid:Clean() -- destroys the prompts and disconnects their Triggered
	end
end

function DrillController._bind(self: DrillController, plot: Model)
	local maid = Maid.new()
	self._plotMaid = maid
	self._plot = plot

	local folder = plot:FindFirstChild("DrillSlots")
	if not folder then
		return -- legacy single-dropper plot: nothing to buy
	end
	for index = 2, Config.MAX_DRILL_SLOTS do
		local slot = folder:FindFirstChild(`DrillSlot_{index}`)
		local pad = slot and slot:FindFirstChild("Pad")
		if pad and pad:IsA("BasePart") then
			local prompt = Instance.new("ProximityPrompt")
			prompt.Name = "UnlockPrompt"
			prompt.ActionText = Config.drillSlotPromptText(index)
			prompt.ObjectText = `Drill #{index}`
			prompt.HoldDuration = 0.4
			prompt.MaxActivationDistance = 12
			prompt.RequiresLineOfSight = false
			prompt.Enabled = false -- _refresh decides
			prompt.Parent = pad
			maid:Give(prompt)
			maid:Give(prompt.Triggered:Connect(function()
				self:_request(index)
			end))
			self._prompts[index] = prompt
		end
	end
	maid:Give(plot:GetAttributeChangedSignal("OwnedSlots"):Connect(function()
		self:_refresh()
	end))
	self:_refresh()
end

-- Shows a prompt for every pad the server says is not owned yet.
function DrillController._refresh(self: DrillController)
	local plot = self._plot
	if not plot then
		return
	end
	local owned: { [number]: boolean } = {}
	local raw = plot:GetAttribute("OwnedSlots")
	if typeof(raw) == "string" then
		for n in string.gmatch(raw, "%d+") do
			owned[tonumber(n) :: number] = true
		end
	end
	for index, prompt in self._prompts do
		prompt.Enabled = not owned[index]
	end
end

--------------------------------------------------------------------------------
-- Actions (send intent only)
--------------------------------------------------------------------------------

function DrillController._request(self: DrillController, index: number)
	local remote = self._remote
	if not remote or self._pending then
		return
	end
	self._pending = true
	task.spawn(function()
		local ok, result = pcall(remote.InvokeServer, remote, index)
		self._pending = false
		local message = if ok and typeof(result) == "table" and typeof((result :: any).message) == "string"
			then (result :: any).message
			else "Purchase failed, try again"
		self:_showToast(message)
	end)
end

function DrillController._buildToast(self: DrillController)
	local gui = Instance.new("ScreenGui")
	gui.Name = "DrillUI"
	gui.ResetOnSpawn = false
	local toast = Instance.new("TextLabel")
	toast.Name = "Toast"
	toast.AnchorPoint = Vector2.new(0.5, 0)
	toast.Position = UDim2.new(0.5, 0, 0, 150)
	toast.Size = UDim2.new(0.9, 0, 0, 34)
	toast.BackgroundColor3 = Color3.fromRGB(28, 30, 40)
	toast.BackgroundTransparency = 0.1
	toast.Font = Enum.Font.FredokaOne
	toast.TextScaled = true
	toast.TextColor3 = Color3.fromRGB(240, 240, 245)
	toast.Visible = false
	local corner = Instance.new("UICorner")
	corner.CornerRadius = UDim.new(0, 8)
	corner.Parent = toast
	local limit = Instance.new("UISizeConstraint")
	limit.MaxSize = Vector2.new(420, 34)
	limit.Parent = toast
	toast.Parent = gui
	gui.Parent = self._player:WaitForChild("PlayerGui")
	self._maid:Give(gui)
	self._toast = toast
end

function DrillController._showToast(self: DrillController, text: string)
	local toast = self._toast
	if not toast then
		return
	end
	self._toastToken += 1
	local token = self._toastToken
	toast.Text = text
	toast.Visible = true
	task.delay(TOAST_TIME, function()
		if self._toastToken == token then
			toast.Visible = false
		end
	end)
end

return DrillController.new()
