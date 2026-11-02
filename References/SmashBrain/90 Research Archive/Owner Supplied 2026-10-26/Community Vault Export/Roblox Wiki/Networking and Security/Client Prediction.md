> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Client Prediction

Showing the expected result of an action on the client immediately, before the server confirms, so the game feels responsive.

- Example: play the swing animation, hit sound, and a "+1" popup on click, while the server decides the real reward.
- If the server disagrees, correct the client (reset the number, undo the effect). Make corrections subtle.
- Keep predicted state cosmetic; the authoritative value always comes from the server. See [[Server Authority]].
- Roblox characters already work this way: your client moves your own character instantly because you own its physics.
- Good fit for clickers, tool swings, UI counters, and placing objects with a ghost preview.

## Links
[[Networking and Security]] · [[Latency Compensation]] · [[Replication Lag]] · [[Server Authority]] · [[UnreliableRemoteEvent]] · [[User Input Service]] · [[Roblox Wiki]]
