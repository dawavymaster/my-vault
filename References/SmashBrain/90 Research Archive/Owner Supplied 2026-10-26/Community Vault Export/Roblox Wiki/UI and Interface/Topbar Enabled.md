> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Topbar Enabled

> [!success] Checked 2026-10-22
> [StarterGui:SetCore](https://create.roblox.com/docs/reference/engine/classes/StarterGui#SetCore). The string is `"TopbarEnabled"`.

`SetCore("TopbarEnabled", enabled)` takes a required boolean. The section says that boolean determines whether the topbar is displayed. The parameter text says it determines whether the topbar should be visible. The page does not publish a true or false default. `SetCore` security is `None`. Thread safety is `Unsafe`. The capability is `UI`. The method says to retry inside `pcall` when the core script has not loaded. It does not say how many retries to use. The `GetCore` string list on this page does not include `"TopbarEnabled"`.

The page spells the disabled case. Disabling the topbar also disables all CoreGuis, such as the chat, inventory, and player list, including ones set with `SetCoreGuiEnabled`. While it is disabled, the region the topbar occupied still captures mouse events, and buttons placed there do not respond to clicks. The origin of GUI space stays offset 36 pixels from the top of the screen. The page does not call 36 the height of the topbar. It does not say `true` restores those CoreGuis.

`SetCoreGuiEnabled` cannot disable the top bar. That section says to set `"TopbarEnabled"` to `false` through `SetCore`. The enum split stays on [[Core Gui Enabled]].

`GetCoreGuiEnabled` says setting `"TopbarEnabled"` to `false` hides all `CoreGuiType` values and does not change what `GetCoreGuiEnabled` returns. The page does not say that about `true`.

> [!warning] Disable and the query do not say the same thing
> The `TopbarEnabled` section says disabling the topbar disables those CoreGuis. The `GetCoreGuiEnabled` section says the same `false` call hides every `CoreGuiType` and does not affect the result of `GetCoreGuiEnabled`.

## Links
[[Core Gui Enabled]] · [[StarterGui SetCore]] · [[UI and Interface]]
