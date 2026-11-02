> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# User Restriction Systems

Your moderation toolbox, from lightest to heaviest: mute, kick, temporary ban, permanent ban. Use the lightest one that fixes the problem.

- **Mute:** block delivery with `TextChannel.ShouldDeliverCallback`, or set the player's `TextSource.CanSend = false`.
- **Kick:** `player:Kick("reason")` removes them from this server only.
- **Temp / perm ban:** [[Players BanAsync]] with a `Duration`.
- **Soft limits:** trade cooldowns, chat slow mode, restricting new accounts from trading.
- **Who can act:** only trusted admins, checked on the server by user ID or group rank. See [[Server Moderation Best Practices]].
- **Gotcha:** never trust a client "ban this player" remote; validate the caller on the server.

## Links
[[Policy and Safety]] · [[Players BanAsync]] · [[Ban History and UnbanAsync]] · [[TextChatService Policy]] · [[Server Moderation Best Practices]] · [[RemoteEvents]] · [[Server Authority]] · [[Roblox Wiki]]
