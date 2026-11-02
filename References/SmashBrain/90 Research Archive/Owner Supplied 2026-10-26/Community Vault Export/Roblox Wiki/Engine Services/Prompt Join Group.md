> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Prompt Join Group

> [!success] Checked 2026-10-22
> [GroupService](https://create.roblox.com/docs/reference/engine/classes/GroupService).

`GroupService:PromptJoinAsync(groupId)` opens the join prompt for the **local player**. The group has to exist, and the player has to be allowed to join. If they are not, the call returns `GroupMembershipStatus.None`.

Call `Player:IsInGroupAsync` first so you do not prompt someone who is already in.

A successful join clears the cached role results on the client that showed the prompt. That cache covers `GetRolesInGroupAsync`, `GetRankInGroupAsync`, and `GetRoleInGroupAsync` for that player and group. The page does not say the server cache is cleared. Read the server again before you grant a perk. See [[Group Roles]].

## Links
GroupService · [[Group Roles]] · [[Server Authority]] · [[Engine Services]]
