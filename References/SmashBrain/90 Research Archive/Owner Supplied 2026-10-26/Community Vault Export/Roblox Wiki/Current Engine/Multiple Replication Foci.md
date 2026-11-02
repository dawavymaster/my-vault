> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Multiple Replication Foci

> [!success] Released
> Announced 2025-07-29 and still the streaming API to use. [DevForum announcement](https://devforum.roblox.com/t/new-instance-streaming-feature-multiple-replication-foci/3848736).

With StreamingEnabled, each player used to stream only around one focus, usually the character. `Player:AddReplicationFocus(part)` and `Player:RemoveReplicationFocus(part)` add more.

- Server only. A LocalScript cannot ask the server to stream an arbitrary area. That is intentional: streaming is also a fog-of-war tool.
- The focus follows the part, so a moving camera or a vehicle works.
- The 2025 announcement says each extra focus keeps its minimum radius loaded and will not drop that radius under memory pressure. Filling it is not instant. The 2026 streaming guide says too many foci stop the client from shedding memory. A few foci are not the same as a pile of them.
- Client physics, including server-authority prediction, only runs in streamed areas, even for Persistent instances and instances the client created. A far mechanism that must keep simulating needs its own focus. See [[Streaming Assemblies]].
- The 2026 streaming guide repeats the cost warning: nine moving foci on one player can match about ten players of server streaming work, and too many foci stop the client from shedding memory.
- Use for a plot that must stay loaded while the player is far away, a scope, or a second camera. Do not add a focus per egg.

`Player:RequestStreamAroundAsync` is still the one-shot preload before a teleport. A focus is for an area that should stay.

## Links
StreamingEnabled · [[Replication Focus]] · [[Streaming Radius Settings]] · [[ModelStreamingMode]] · [[WaitForChild and Streaming]] · [[Current Engine]]
