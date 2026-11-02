> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Path Blocked

> [!success] Checked 2026-10-22
> [Path](https://create.roblox.com/docs/reference/engine/classes/Path).

`Blocked` fires when a computed path becomes blocked. The index is 1-based. The block can be behind the character, so a later waypoint is not the only case. `Unblocked` fires when that spot opens again, and the page says reacting to a block behind the agent is unnecessary.

`CheckOcclusionAsync(start)` yields and checks from that 1-based waypoint. It returns the first blocked waypoint index, or `-1` if nothing is blocked. A start below 0 or past the last waypoint errors.

`GetPointCoordinates` is deprecated. Use `GetWaypoints`. An empty waypoint array means the path was not computed.

## Links
[[PathfindingService]] · [[Humanoid MoveTo]] · [[PathfindingModifier]] · [[Engine Services]]
