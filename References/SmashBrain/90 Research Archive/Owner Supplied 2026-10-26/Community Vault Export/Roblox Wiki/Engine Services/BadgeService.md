> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BadgeService

> [!success] Checked 2026-10-22
> [BadgeService](https://create.roblox.com/docs/reference/engine/classes/BadgeService). `AwardBadge` and `UserHasBadge` are deprecated. Use the Async methods.

A badge is an achievement on the player's profile. Award it from a server script (`RunContext` Server or Legacy) or from a ModuleScript that a server script requires. A LocalScript cannot award one.

`AwardBadgeAsync(userId, badgeId)` returns true only when all of these hold:

- The player is in this server right now.
- They do not already own it. They can delete it from their profile, and then you can award it again.
- The badge is enabled. `GetBadgeInfoAsync` returns `IsEnabled`, plus `Name`, `Description`, `IconImageId`, and `AwardCount`.
- The badge belongs to this experience, and you award it from a place in that experience.

`UserHasBadgeAsync` is the single-badge check. On the server, a user who has not been in this server recently can only be checked for this experience's badges. Any other badge id comes back as not owned. On the client it only answers for the local player.

`CheckUserBadgesAsync(userId, ids)` takes up to 10 ids and returns the ones they own. `GetUserBadgesAsync` takes up to 100 and returns `{BadgeId, AwardedDate}` for each owned badge. The same "recently in this server" rule applies.

`AwardBadgeAsync` and `UserHasBadgeAsync` each allow `50 + 35 × players` calls per minute. See [[Badge Request Budgets]]. Wrap both in `pcall`.

## Links
[[Badge Request Budgets]] · [[RunContext Property]] · [[Players Service]] · [[Engine Services]]
