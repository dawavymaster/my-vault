> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Group Roles

> [!success] Checked 2026-10-22
> [GroupService](https://create.roblox.com/docs/reference/engine/classes/GroupService).

`GetRolesInGroupAsync` returns `{IsMember, Roles}`. `Roles` is empty when they are not a member, or when they have no public role above the base. The array is highest role first. Only public roles are included.

Each role is `{Id, Name, Rank}`. `Rank` is still 0 to 255 so old checks keep compiling. The page says that number does **not** decide the role's place in the hierarchy. Identify a role by `Id`.

A player can hold more than one role. `GetRankInGroupAsync` and `GetRoleInGroupAsync` only tell you the highest public one, which is why a `rank >= 250` admin check misses a second role and can trust a rank number the hierarchy no longer uses.

The result is cached for that user and group on the machine that asked. Calling it again can return the same table until the cache expires. The server and the client do not share that cache.

## Links
GroupService · [[Prompt Join Group]] · [[Server Authority]] · [[Engine Services]]
