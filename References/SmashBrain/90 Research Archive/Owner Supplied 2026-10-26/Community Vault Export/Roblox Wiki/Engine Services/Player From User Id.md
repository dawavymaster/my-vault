> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player From User Id

> [!success] Checked 2026-10-22
> [Players:GetPlayerByUserId](https://create.roblox.com/docs/reference/engine/classes/Players#GetPlayerByUserId). The name lookup stays on [[User Id From Name]].

`Players:GetPlayerByUserId` searches each `Player` in `Players` for one whose `Player.UserId` matches the given id. If such a player does not exist, the call returns `nil`. The returns line says that `nil` means no connected player has that `UserId`. The sample treats a missing result as the player not being in this server.

The page does not say the call yields. Security is `None`. Thread safety is `Safe`. The capability is `Players`.

The page says the method is useful for finding the purchaser of a developer product. ProcessReceipt provides the purchaser's `UserId` and not a reference to the `Player`.

## Links

[[User Id From Name]]
[[Player UserId]]
ProcessReceipt
