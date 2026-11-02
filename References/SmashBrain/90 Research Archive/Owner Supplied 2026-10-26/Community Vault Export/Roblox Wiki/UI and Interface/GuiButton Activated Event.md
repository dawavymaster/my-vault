> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GuiButton Activated Event

`GuiButton.Activated` is the click for a TextButton or ImageButton. Checked 2026-10-22 on [GuiButton](https://create.roblox.com/docs/reference/engine/classes/GuiButton).

- **Activated:** the pointer must press and release while it is still over the button. Touch uses the same rule. A gamepad fires it when the button is selected and the A button is pressed and released. The event passes the `InputObject`.
- **MouseButton1Click:** left mouse only, and the same press-and-release must stay inside the button. If the cursor leaves before the release, it does not fire.
- **SecondaryActivated:** right click, a long touch, gamepad R3, or Alt+Enter while keyboard UI navigation is on.
- **Other useful button signals:** `MouseEnter` / `MouseLeave` (hover, desktop only), `InputBegan` / `InputEnded` on the button (press-down and release for squash animations), `SelectionGained` / `SelectionLost` (gamepad focus).
- **Debounce:** buttons that call the server (buy, hatch, rebirth) need a client debounce plus server-side validation and rate limits ([[Server Authority]]).
- **Gotchas:**
  - `Active = false` stops the button from sinking input but it still fires Activated in most cases; use your own enabled flag or `Interactable = false` to truly disable.
  - Hover-only feedback never shows on touch; also animate on press ([[UI Animation Juice]]).
  - Avoid connecting inside loops or on every open; connect once.

```lua
local busy = false
buyButton.Activated:Connect(function()
    if busy then return end
    busy = true
    BuyRemote:FireServer(itemId)
    task.wait(0.5)
    busy = false
end)
```

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[TextLabel and TextButton]] · [[ImageLabel and ImageButton]] · [[UI Animation Juice]] · [[Gamepad UI Navigation]] · [[RemoteEvents]] · [[task Library]]
