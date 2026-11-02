> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Teleport Detection

Catching characters that jump an impossible distance between two server samples.

- Track last known good position per player on the server.
- If the new position is farther than max speed x elapsed time plus a margin, treat it as a teleport.
- Mark your own teleports (`PivotTo` on spawn, portals, rebirth) so they reset the baseline instead of flagging.
- Simple response: move the character back to the last good position.
- Don't only check positions; also make sure rewards check where the player really is. See [[Distance Checks]].

## Links
[[Networking and Security]] · [[Speed and Fly Detection]] · [[Physics Exploits]] · [[Distance Checks]] · [[Anti-Cheat Design]] · [[Players Service]] · [[Roblox Wiki]]
