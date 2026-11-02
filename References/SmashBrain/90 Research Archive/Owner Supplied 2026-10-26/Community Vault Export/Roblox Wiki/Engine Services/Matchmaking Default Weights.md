> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Matchmaking Default Weights

> [!warning] Checked 2026-10-22
> [Server scoring](https://create.roblox.com/docs/matchmaking/scoring) and [matchmaking](https://create.roblox.com/docs/matchmaking).

The default configuration still scores these signals:

- Friends 15
- Latency 3
- Text Chat 3
- Occupancy 2
- Play History 2
- Language 2
- Age 1
- Voice Chat 1
- Device Type 0

Friends is heavier than every other signal added together. If a server has a friend, or a player on the same IP address, that server wins when it is eligible. Occupancy is the server-fill signal. Device Type is in the table and does nothing until you raise its weight.

The overview still names location, age group, and latency as examples. It does not say friends or occupancy were removed. [[Server Regions]] keeps both sentences.

## Links
[[Matchmaking]] · [[Server Regions]] · [[Engine Services]]
