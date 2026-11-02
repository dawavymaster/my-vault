> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Badge Request Budgets

> [!success] Checked 2026-10-22
> [BadgeService](https://create.roblox.com/docs/reference/engine/classes/BadgeService).

`AwardBadgeAsync` and `UserHasBadgeAsync` are each limited to **50 + 35 × players** calls per minute. The class page states that number on both methods. It does not say the two methods share one pool, so treat them as two budgets until you measure otherwise.

Check ownership before you award, and do not poll `UserHasBadgeAsync` every frame. A batch of 10 through `CheckUserBadgesAsync`, or 100 through `GetUserBadgesAsync`, is the page's answer for a list. Those batch methods do not publish a per-minute number on the sections checked today.

A player who is not in the server cannot be awarded. A failed award returns false or throws, so `pcall` it and try again later. Do not retry in a tight loop.

## Links
BadgeService · [[DataStore Request Budgets]] · [[Engine Services]]
