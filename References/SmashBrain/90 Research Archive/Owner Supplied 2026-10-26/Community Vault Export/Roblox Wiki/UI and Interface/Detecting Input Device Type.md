> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Detecting Input Device Type

Games adapt UI (button prompts, layout, sizes) by detecting whether the player is using touch, keyboard and mouse, or a gamepad.

- **Capability flags on [[User Input Service]]:** `TouchEnabled`, `KeyboardEnabled`, `MouseEnabled`, `GamepadEnabled`. A laptop with a touchscreen reports several at once, so flags alone are not enough.
- **Last input:** `UIS:GetLastInputType()` and the `LastInputTypeChanged` event tell you what the player is using right now. Swap "Press E" vs "Tap" vs "X button" prompts on change.
- **Preferred input:** newer engines expose `UserInputService.PreferredInput` (KeyboardAndMouse, Touch, Gamepad) with a change signal, a simpler single answer for UI decisions.
- **Gamepad types:** `Enum.UserInputType.Gamepad1`-`Gamepad8`; `UIS:GetStringForKeyCode` and `GetImageForKeyCode` give the right button label or glyph for the connected controller.
- **Gotchas:**
  - Do not lock layout at join; players switch from touch to controller mid-session.
  - Screen size is not a device check; small windows on desktop are not phones.

```lua
local function update()
    local t = UIS:GetLastInputType()
    hint.Text = t == Enum.UserInputType.Touch and "Tap to collect" or "Press E"
end
UIS.LastInputTypeChanged:Connect(update)
update()
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[User Input Service]] · [[Gamepad UI Navigation]] · [[Mobile UI Design]] · [[ProximityPrompts]]
