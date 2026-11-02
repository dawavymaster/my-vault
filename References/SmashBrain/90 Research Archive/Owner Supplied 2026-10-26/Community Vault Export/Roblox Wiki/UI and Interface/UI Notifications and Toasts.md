> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UI Notifications and Toasts

Toasts are short, non-blocking messages ("+500 Coins", "Not enough gems", "Quest complete!") that slide in, stay a couple of seconds and leave.

- **Built-in option:** `StarterGui:SetCore("SendNotification", {Title=..., Text=..., Icon=..., Duration=...})` shows a Roblox-style corner card. Quick, but generic and limited styling ([[CoreGui and SetCoreGuiEnabled]]).
- **Custom toast stack:** a ScreenGui with high [[ScreenGui DisplayOrder]], a container with a UIListLayout, and a template label cloned per message. Tween in, `task.delay` then tween out and destroy.
- **Server-triggered toasts:** server fires a [[RemoteEvents]] event with a message key; the client formats and localises it.
- **Gotchas:**
  - Cap the queue (about 3-4 visible) and merge repeats ("+50 Coins x3") so spam does not bury the screen.
  - Colour-code by type (success, warning, error) and also use an icon, not colour alone ([[UI Accessibility]]).
  - Error toasts should say what to do: "Need 200 more gems" beats "Error".
  - `SetCore` can error if called before the core scripts are ready; wrap in `pcall` and retry.

```lua
pcall(function()
    game.StarterGui:SetCore("SendNotification", {Title = "Reward", Text = "+500 Coins", Duration = 3})
end)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · UIListLayout · [[Tweening UI]] · [[ScreenGui DisplayOrder]] · [[RemoteEvents]] · [[CoreGui and SetCoreGuiEnabled]] · [[RichText]]
