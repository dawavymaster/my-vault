> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Player UserId

> [!success] Checked 2026-10-22
> [Player.UserId](https://create.roblox.com/docs/reference/engine/classes/Player#UserId). [Instance.Name](https://create.roblox.com/docs/reference/engine/classes/Instance#Name) is the `Name` a `Player` inherits. The Player class page does not publish its own `Name` property. [Players:GetNameFromUserIdAsync](https://create.roblox.com/docs/reference/engine/classes/Players#GetNameFromUserIdAsync).

`UserId` is the integer that identifies that account. The property text says it is read-only, that it never changes for the same account, and that `DisplayName` may change. It names `GlobalDataStores` as the reason to use this id when saving player data. The property does not load or save. The lowercase `userId` is deprecated, and that line says to use `UserId`.

The `UserId` property text does not name a lookup method. `Players:GetNameFromUserIdAsync` is the method that asks the website for the username of that id. It yields. It returns that username, and the sample calls the result `Player.Name`. It errors when no account has that id. Wrap the call in `pcall` when the account might not exist. The page says you can cache a result so the same id does not yield again.

`Name` is the inherited instance name. A script can change it: the dump is ReadWrite and the write security is None. It loads and saves. The name cannot exceed 100 characters. It is not unique. The page does not say a write changes the account username. See [[Player Account]] for `AccountAge`, `FollowUserId`, `HasVerifiedBadge`, and `MembershipType`.

Left flagged:

- The `UserId` text says the property is read-only and that the value never changes. The dump says ReadWrite, and its write security is None.

## Links

[[Player Account]] · [[Players Service]] · [[Engine Services]]
