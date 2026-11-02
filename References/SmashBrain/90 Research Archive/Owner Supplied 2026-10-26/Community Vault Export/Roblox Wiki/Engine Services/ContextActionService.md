> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ContextActionService

ContextActionService binds named actions to inputs (keys, gamepad buttons) and can auto-create touch buttons for mobile. Client only.

- `BindAction(name, handler, createTouchButton, ...inputs)` and `UnbindAction(name)`.
- `BindActionAtPriority` controls which binding wins when several use the same key.
- Handler gets `(actionName, inputState, inputObject)`; return `Enum.ContextActionResult.Sink` to consume or `Pass` to let others see it.
- Touch button helpers: `SetTitle`, `SetImage`, `SetPosition`, `GetButton`.
- Great for context actions that should only exist while relevant (a tool equipped, a vehicle seat).
- Roblox also shipped the [[Input Action System]] as a full release on 2026-06-11 (`InputContext`, `InputAction`, `InputBinding`). New projects should use that. [[Server Authority Model]] requires `Workspace.PlayerScriptsUseInputActionSystem`. ContextActionService remains for older places.
- For raw input events see [[User Input Service]].

```lua
local CAS = game:GetService("ContextActionService")
CAS:BindAction("Sprint", function(_, state)
  if state == Enum.UserInputState.Begin then sprint(true) end
  return Enum.ContextActionResult.Sink
end, true, Enum.KeyCode.LeftShift, Enum.KeyCode.ButtonL3)
```

## Links
[[Engine Services]] - [[Input Action System]] - [[User Input Service]] - GuiService - [[HapticService]] - [[Mobile UI Design]] - [[Roblox Wiki]]
