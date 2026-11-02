> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetServerTimeNow

> [!success] Checked 2026-10-22
> [Workspace:GetServerTimeNow](https://create.roblox.com/docs/reference/engine/classes/Workspace).

This is the client's estimate of the server's current Unix time. Clients in different time zones get roughly the same number. It never decreases. It moves at the same rate as the local clock, to within 0.6%. Pass it to `DateTime.fromUnixTimestamp` or `os.date`.

A call from a client that is not connected throws. The page says this clock is not secure enough for timed rewards. Track those on the server. For a benchmark, use `os.clock()`. The game-instance clock is [[DistributedGameTime]] and `time()`. See [[Luau os and Time Functions]].

## Links
[[DistributedGameTime]] · [[DateTime]] · [[Luau os and Time Functions]] · [[Simulation Time]] · Workspace · [[Engine Services]]
