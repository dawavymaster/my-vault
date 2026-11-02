> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Scoped User Identifiers

> [!warning] Early test as of 2026-06-08
> [Weekly recap, June 8–12 2026](https://devforum.roblox.com/t/weekly-recap-june-8-june-12-2026/4680190). No later graduation was in the sources for this note. Check Studio before you migrate saves.

The recap says Roblox was testing a per-experience user id so a player's id in one game cannot be used to track them into another. Opt in by reading the new `Player.User` property. Games that do nothing keep the old `Player.UserId`.

Do not switch DataStore keys, receipt logs, or ban lists to `Player.User` until the docs say it is the stable id. A half-migrated key splits every player's save in two. `UserId` remains the id used by DataStoreService, badges, and TeleportData until Roblox says otherwise.

If you only need to stop your own game from being a tracking pixel, you already should not send `UserId` to a third party. See [[Player Privacy and PII]] and [[HTTP Request Security]].

## Links
[[Player Privacy and PII]] · DataStoreService · [[HTTP Request Security]] · [[Current Engine]]
