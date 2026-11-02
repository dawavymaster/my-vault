> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Replication Focus

> [!success] Checked 2026-10-22
> [Player](https://create.roblox.com/docs/reference/engine/classes/Player).

`Player.ReplicationFocus` is the part that replication centers on. Physics, streaming, and other network systems replicate faster when an object is closer to that part.

`nil` uses the character's `PrimaryPart`. Set it from a server `Script`. A `LocalScript` write does not apply. Changing the focus does not change [[Network Ownership of Parts]].

`AddReplicationFocus` adds another streaming center. It does nothing when streaming is off. Extra foci use the same `StreamingMinRadius` and `StreamingTargetRadius` as the primary focus. `RemoveReplicationFocus` is also server-only. See [[Multiple Replication Foci]].

## Links
[[Multiple Replication Foci]] · [[Predictive Streaming]] · StreamingEnabled · [[Network Ownership of Parts]] · [[Networking and Security]]
