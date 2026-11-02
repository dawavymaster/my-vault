> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Server Moderation Best Practices

Good in-game moderation is server-side, logged, and boring. Keep admin power small and checked.

- **Admin list on the server:** check `player.UserId` or `player:GetRankInGroup(groupId)` before any admin action.
- **Log every action** (who, target ID, action, reason, time) to a data store or webhook, with no personal info.
- **Auto-detect, human-confirm:** let anti-cheat kick automatically, but have a person confirm permanent bans.
- **Use official tools:** [[Players BanAsync]] instead of homemade ban lists in data stores.
- **Cross-server actions:** use MessagingService to kick a player from another server.
- **Gotcha:** free-model admin scripts often contain backdoors; review or avoid them.

## Links
[[Policy and Safety]] · [[User Restriction Systems]] · [[Players BanAsync]] · [[Flagging Abuse on Roblox]] · [[Exploits and Cheaters]] · MessagingService · [[Server Authority]] · [[Roblox Wiki]]
