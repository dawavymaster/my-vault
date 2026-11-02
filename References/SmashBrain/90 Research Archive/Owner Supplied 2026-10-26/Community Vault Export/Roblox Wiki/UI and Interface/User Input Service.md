> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# User Input Service

UserInputService (UIS) is the client-side service that reports keyboard, mouse, touch, gamepad and other input, and tells you what devices the player has.

- **Events:** `InputBegan`, `InputChanged`, `InputEnded` each pass an `InputObject` and `gameProcessedEvent`. `InputBegan` does not include the mouse wheel. These events fire only while the client window is focused. Checked 2026-10-22 on [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- **Device flags:** `TouchEnabled`, `KeyboardEnabled`, `MouseEnabled`, `GamepadEnabled`, `VREnabled`; and `GetLastInputType()` ([[Detecting Input Device Type]]).
- **InputObject:** `UserInputType` (MouseButton1, Touch, Keyboard, Gamepad1...), `KeyCode`, `Position`, `Delta`, `UserInputState`.
- **gameProcessedEvent:** true means the engine already acted on that input. The class page says this is generally UI, such as a button touch or click. Do not treat it as a complete list of chat and TextBox cases.
- **Other tools:** new bindings belong on the [[Input Action System]], released 2026-06-11. ContextActionService remains for older places. `GuiButton.Activated` is the UI click. See [[GuiButton Activated Event]].
- **Gotchas:**
  - Only works in LocalScripts. Never trust input on the server; send intent via [[RemoteEvents]].
  - `MouseBehavior` and `MouseIconEnabled` control cursor lock and visibility.

```lua
local UIS = game:GetService("UserInputService")
UIS.InputBegan:Connect(function(input, processed)
    if processed then return end
    if input.KeyCode == Enum.KeyCode.E then openShop() end
end)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Input Action System]] · ContextActionService · [[Detecting Input Device Type]] · [[Gamepad UI Navigation]] · [[Mobile UI Design]] · [[TextBox]] · [[RemoteEvents]] · [[Client-Server Model]]
