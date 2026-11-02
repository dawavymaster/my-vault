---
title: "VirtualInput scripted combat input"
tags: [tools, studio, testing, input, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# VirtualInput scripted combat input

## Purpose
Drive real input events (M1 clicks, X/C/V/G presses, typed text) from inside a test, processed the same way hardware input is. Then combo windows, buffering and UI flows can be checked with exact timing instead of by hand.

## Mechanism
`UserInputService:CreateVirtualInput()` returns a `VirtualInput` object, or nil when the feature isn't available, so check for nil. Its methods are:
- `SendKey(isPressed, keyCode, isRepeatedKey)`
- `SendMouseButton(position: Vector2, button: UserInputType, isDown: boolean, repeatCount: int)`: a press or release at a screen position
- `SendMousePosition(position)`
- `SendMouseDelta(positionDelta)`: only while the cursor is locked
- `SendPointerAction(position, pointerAction)`: scroll, pan or pinch
- `SendTextInput(text)`

Events go through the normal input pipeline, so `UserInputService`, `ContextActionService` and GUI buttons react as they would to a player. Any call that would touch Roblox's built-in UI (CoreGui: top bar, chat, escape menu) throws an error by design. Testing docs list it as Studio scripted-testing tooling, and the reference says it is for testing only.

Compare the MCP route: `user_keyboard_input` and `user_mouse_input` send input from outside, with millisecond waits between steps. VirtualInput runs inside the client, at frame-accurate timing, next to the code being tested.

## Recipe: a combo-window probe (client test script)
```lua
local UIS = game:GetService("UserInputService")
local RunService = game:GetService("RunService")
local vi = UIS:CreateVirtualInput()
if not vi then warn("[ZZ] VirtualInput unavailable"); return end
local cam = workspace.CurrentCamera
local centre = cam.ViewportSize / 2

local function click(holdFrames)
    vi:SendMouseButton(centre, Enum.UserInputType.MouseButton1, true, 0)
    for _ = 1, holdFrames do RunService.Heartbeat:Wait() end
    vi:SendMouseButton(centre, Enum.UserInputType.MouseButton1, false, 0)
end

local results = {}
for _, gap in { 0.10, 0.30, 0.45, 0.60 } do -- seconds between clicks
    click(2); task.wait(gap); click(2)
    task.wait(1.2)
    table.insert(results, { gap = gap, step = game.Players.LocalPlayer:GetAttribute("ComboStep") })
end
print("[ZZ] combo window", game:GetService("HttpService"):JSONEncode(results))
```
The signatures were taken from the class YAML parameter lists on 2026-10-25 (position, button, isDown, repeatCount). What `repeatCount` means beyond its name is not documented there.

Key presses for abilities:
```lua
vi:SendKey(true, Enum.KeyCode.X, false); task.wait(0.05); vi:SendKey(false, Enum.KeyCode.X, false)
```

## Applying it to SMASH
- **Combo window:** a gap inside the window (for example 0.45 s if that is the tuned value) should advance the step, and a longer gap should reset to step 1. This exercises the same logic as the Combo module in the lab fixture.
- **Input buffering:** press C during the last frames of an M1 and check whether it queues or is dropped. Compare with the design note from tracks A and K.
- **UI flows:** shop or skin equip clicks, without the owner's mouse. VirtualInput can't click CoreGui, so a test can't accidentally open the escape menu.
- Pair with [08](08%20Multi-client%20tests%20with%20StudioTestService.md) so client 1 attacks while the server records the result.

## Failure checklist
- Not checking for nil from `CreateVirtualInput`.
- Mouse position in the wrong space (viewport versus GUI inset): clicks miss buttons.
- Assuming a press was handled. Assert on a state change instead (an attribute or a GUI property).
- `SendMouseDelta` without a locked cursor does nothing (documented).
- Leaving the test script enabled in StarterPlayerScripts.

## Sources
- [VirtualInput reference](https://create.roblox.com/docs/reference/engine/classes/VirtualInput): raw YAML read 2026-10-25. It covers the method list, behaviour that matches hardware events, CoreGui errors and the mouse-delta lock requirement.
- [UserInputService.CreateVirtualInput](https://create.roblox.com/docs/reference/engine/classes/UserInputService): may return nil; Input capability.
- [Studio testing modes, Scripted testing](https://create.roblox.com/docs/studio/testing-modes).

## Evidence limits
The parameter names and types come from the YAML. What each parameter does beyond its name is unverified. It is not confirmed whether VirtualInput works in a published live server or only in Studio. The testing page calls the scripted services Studio-only, but the class page itself doesn't say so.

## Next exercise
In a scratch place, make a ScreenGui button that counts clicks. Drive 10 clicks with VirtualInput and assert the count is 10. Then try the SMASH combo probe on a test copy.

Related: [Track P index](INDEX.md) · [07 Play-mode](07%20Play-mode%20testing%20with%20Client%20and%20Server%20datamodels.md) · [08 multi-client](08%20Multi-client%20tests%20with%20StudioTestService.md) · [64 verification loops](64%20Verification%20loop%20library.md)
