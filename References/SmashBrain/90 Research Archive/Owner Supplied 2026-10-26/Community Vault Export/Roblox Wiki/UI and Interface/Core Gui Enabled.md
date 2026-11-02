> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Core Gui Enabled

> [!success] Checked 2026-10-22
> [StarterGui:SetCoreGuiEnabled](https://create.roblox.com/docs/reference/engine/classes/StarterGui#SetCoreGuiEnabled). The item list is on [CoreGuiType](https://create.roblox.com/docs/reference/engine/enums/CoreGuiType).

`SetCoreGuiEnabled(coreGuiType, enabled)` sets whether the CoreGui element for that `CoreGuiType` is enabled. It returns nothing. Security is `None`. Thread safety is `Unsafe`. The capability is `UI`.

The method section does not list `CoreGuiType` items. It does not name an `All` item.

The same class page's `GetCoreGuiEnabled` sample passes the string `"PlayerList"`. That section says the call should run on the client. The `SetCoreGuiEnabled` section does not say that. `GetCoreGuiEnabled` also says setting `"TopbarEnabled"` to `false` hides CoreGui types, and that hide does not change what `GetCoreGuiEnabled` returns.

The top bar cannot be disabled with `SetCoreGuiEnabled`. The method says to set `"TopbarEnabled"` to `false` through `StarterGui:SetCore()`. The `TopbarEnabled` section says that also disables CoreGuis such as the chat, inventory, and player list. The reset callback stays on [[Reset Button]].

The `CoreGuiType` enum page lists these items:

- `PlayerList` (0). The players list, commonly used as a leaderboard.
- `Health` (1). The character's health bar.
- `Backpack` (2). The backpack that contains in-experience tools.
- `Chat` (3). The text chat window.
- `All` (4). The page says this refers to all available core UI.
- `EmotesMenu` (5). The popup menu of character emotes.
- `SelfView` (6). A player's view of their own character.
- `Captures` (7). A capture button along the right side of the screen.
- `AvatarSwitcher` (8). Lets users change their platform avatar.
- `ExperienceShop` (9). The in-experience shop overlay.

> [!warning] The method section and the enum page do not list the same names
> The `SetCoreGuiEnabled` section does not name `All`. The `CoreGuiType` enum page names `All` with value `4`.

## Links
[[Reset Button]] · [[StarterGui SetCore]] · [[CoreGui and SetCoreGuiEnabled]] · [[Roblox Topbar]] · [[UI and Interface]]
