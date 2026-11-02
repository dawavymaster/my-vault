> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide]
---
# Guide - Mobile and Console Input

**Use this for:** making one action (use, reload, dash, sprint) work on keyboard, gamepad and touch, and showing the right button hint for the device the player is actually using.

## Three ways to read input
| API | Best for | Notes |
|---|---|---|
| `ContextActionService` (CAS) | Actions that turn on/off with context (in a car, holding a tool) | `BindAction(name, handler, createTouchButton, ...inputs)`; auto touch button; `UnbindAction` when the context ends |
| `UserInputService` (UIS) | Raw input, device detection | `InputBegan` / `InputEnded` give `(input, gameProcessedEvent)`; `PreferredInput`, `TouchEnabled`, `GamepadEnabled`, `KeyboardEnabled` |
| Input Action System | New, setup in Studio without code | `InputContext` → `InputAction` → `InputBinding` (KeyCode or `UIButton` for touch); listen to `Pressed` / `Released` / `StateChanged` |

## Steps
1. Pick an action name and bind **one key per device**: e.g. `Enum.KeyCode.F` and `Enum.KeyCode.ButtonX` (gamepad). Pass `true` for the touch button.
2. In the handler, act only on `Enum.UserInputState.Begin` (or `End` for release). Return `Enum.ContextActionResult.Sink` to eat the input or `Pass` to let lower bindings see it.
3. Style the touch button: `SetTitle`, `SetImage`, `SetPosition(name, UDim2)`.
4. Show hints from `UserInputService.PreferredInput` (`Enum.PreferredInput.KeyboardAndMouse`, `Gamepad`, `Touch`) and update on `GetPropertyChangedSignal("PreferredInput")`. It changes live when someone plugs a controller into a phone.
5. With UIS, **always** skip when `gameProcessedEvent` is true (the player was typing in chat or clicking a GUI).
6. Send the *intent* to the server with a RemoteEvent; the server checks range and cooldown.
7. UI buttons: use `GuiButton.Activated` (works for click, tap and gamepad select), not `MouseButton1Click`.

## Code (LocalScript inside a ScreenGui with a TextLabel `HintLabel`)
```lua
local ContextActionService = game:GetService("ContextActionService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local UserInputService = game:GetService("UserInputService")

local useRemote = ReplicatedStorage:WaitForChild("UseItem") -- RemoteEvent
local hintLabel = script.Parent:WaitForChild("HintLabel")

local HINTS = {
	[Enum.PreferredInput.KeyboardAndMouse] = "Press F to use",
	[Enum.PreferredInput.Gamepad] = "Press X to use",
	[Enum.PreferredInput.Touch] = "Tap USE",
}

local function refreshHint()
	hintLabel.Text = HINTS[UserInputService.PreferredInput] or ""
end
UserInputService:GetPropertyChangedSignal("PreferredInput"):Connect(refreshHint)
refreshHint()

local function onUse(_actionName, inputState)
	if inputState == Enum.UserInputState.Begin then
		useRemote:FireServer() -- server validates
	end
	return Enum.ContextActionResult.Sink
end

ContextActionService:BindAction("UseItem", onUse, true, Enum.KeyCode.F, Enum.KeyCode.ButtonX)
ContextActionService:SetTitle("UseItem", "USE")
ContextActionService:SetPosition("UseItem", UDim2.new(1, -170, 1, -150))
```

## Gotchas
- CAS bindings are a **stack**: the most recent binding for a key wins. Use `BindActionAtPriority` if you need to beat a default (like jump on `ButtonA`).
- The CAS touch button only shows on touch devices; it lives in a ScreenGui named "ContextActionGui". If the default spot covers the jump button, move it with `SetPosition`.
- `Cancel` input state arrives when another binding takes the key or you unbind mid-press. Treat it like `End`, or keys get "stuck".
- Don't hard-code "Press E" text. Console and gamepad players have no E key; show the button for their device.
- The new Input Action System can coexist with old code, but don't bind the same key both ways while learning; it's confusing. See the sprint example in [[Guide - Custom Sprint and Stamina]].
- Test devices in Studio with the **Device emulator** (phone/tablet/console) and test a real gamepad if you can.

## Official / source docs
- https://create.roblox.com/docs/reference/engine/classes/ContextActionService
- https://create.roblox.com/docs/reference/engine/classes/UserInputService
- https://create.roblox.com/docs/input/input-action-system
- https://create.roblox.com/docs/input/mobile

## Related notes
- [[Guide - Custom Sprint and Stamina]]
- [[Guide - ProximityPrompts]]
- [[Guide - RemoteEvent Security and Server Validation]]
- [[Guide - Tweening UI]]

## Skills
- Skill - UI and GUI
- Skill - Player Movement and Character Controllers
- Skill - Scripting (Luau)

## In my existing vault
- GuiButton Activated Event
- UI and UX
- RemoteEvents

Back to Second Brain Home
