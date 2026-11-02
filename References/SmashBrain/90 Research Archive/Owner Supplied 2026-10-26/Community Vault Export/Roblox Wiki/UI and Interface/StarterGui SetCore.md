> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StarterGui SetCore

> [!success] Checked 2026-10-22
> [StarterGui:SetCore](https://create.roblox.com/docs/reference/engine/classes/StarterGui#SetCore). The page publishes no character cap for `Title` or `Text`.

`SetCore` is not `SetCoreGuiEnabled`. The first argument is a string that picks a core-script function. `SendNotification` is the string that shows a toast at the bottom right of the screen. The second argument is a required dictionary. This toast is drawn by the core scripts. It is not an experience notification, and it is not an Open Cloud user-notification send.

The dictionary requires `Title` and `Text`, both strings. `Duration` is seconds and defaults to `5`. `Icon` is an optional image string. `Button1` and `Button2` are optional button labels. The notification may have up to two buttons. `Callback` is an optional `BindableFunction`. When the player presses a button, that function is invoked with the text of the button.

The method says to call it again inside `pcall` when the core script has not loaded yet, or when that core script is disabled. The page does not say how many retries to use.

## Links
[[CoreGui and SetCoreGuiEnabled]] · [[StarterGui and StarterPack]] · [[UI and Interface]]
