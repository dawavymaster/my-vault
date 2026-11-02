> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# User Id From Name

> [!success] Checked 2026-10-22
> [Players:GetUserIdFromNameAsync](https://create.roblox.com/docs/reference/engine/classes/Players#GetUserIdFromNameAsync). The reverse lookup stays on [[Player UserId]].

`Players:GetUserIdFromNameAsync` asks the Roblox website for the `Player.UserId` of the account with the given player name. The call yields. Security is `None`. Thread safety is `Unsafe`. The capability is `Players`.

The markdown signature returns an `int64`. The returns line calls that value the `Player.UserId` of the user whose name was given. The methods list on the same class page types the return as `number`.

The method errors if no account exists with the given username. Wrap the call in `pcall` when that account might not exist. The page says a caller can manually cache a result so the same username does not yield again. That sentence is a manual cache. The page does not describe an engine cache.

The sample that wraps the call says `pcall` catches the failure in case the `UserId` does not exist. The method text says the error is a missing username. Both stay.

## Links

[[Player UserId]]
