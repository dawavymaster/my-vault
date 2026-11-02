> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GroupService

> [!success] Checked 2026-10-22
> [GroupService](https://create.roblox.com/docs/reference/engine/classes/GroupService).

Use this for group info. Do not use it as the membership test.

- `Player:IsInGroupAsync(groupId)` is the check the page names. `GetGroupsAsync(userId)` lists groups. It is the wrong call for "is this player in my group?"
- `GetRolesInGroupAsync(userId, groupId)` replaces `GetRankInGroupAsync` and `GetRoleInGroupAsync`. Those two only return the highest public role. See [[Group Roles]].
- `GetGroupInfoAsync(groupId)` is the group's name, description, owner, roles, and emblem.
- `GetAlliesAsync` and `GetEnemiesAsync` list ally and enemy groups.
- `PromptJoinAsync` is the join prompt. It runs for the local player. See [[Prompt Join Group]].
- Results are cached per user and per group, and the server cache is not the client cache. A perk check belongs on the server.

```lua
local result = GroupService:GetRolesInGroupAsync(player.UserId, GROUP_ID)
if result.IsMember then
	-- result.Roles[1] is the highest public role, not "rank >= 250"
end
```

## Links
[[Group Roles]] · [[Prompt Join Group]] · [[Players Service]] · [[Server Authority]] · [[Engine Services]]
