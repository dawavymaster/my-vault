> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Matchmaking

> [!success] Checked 2026-10-22
> [Matchmaking](https://create.roblox.com/docs/matchmaking) and [customize matchmaking](https://create.roblox.com/docs/matchmaking/customize-matchmaking).

There is no game script named MatchmakingService on these pages. Roblox scores eligible servers and sends the player to the highest score. Full, private, reserved, and shutting-down servers are left out.

Roblox signals use attributes it already has, such as location, age group, and latency. A custom configuration allows 5 player attributes, 5 server attributes, and 2 custom signals. A player attribute is read from a DataStore. The key template replaces `{UserId}`.

Sending a group yourself is TeleportService `TeleportAsync`, not this configuration. `TeleportPartyAsync` is deprecated.

[[Server Regions]] still lists friends and server fill among the weights. The scoring page still includes them. This overview names location, age group, and latency as the examples. It does not say the older weights were removed. See [[Matchmaking Default Weights]].

## Links
TeleportService · [[Server Regions]] · [[Matchmaking Default Weights]] · [[Reserved Servers]] · [[SocialService]] · [[Engine Services]]
