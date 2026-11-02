> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StreamingEnabled

`Workspace.StreamingEnabled` makes the server send only nearby parts of the world to each client. New places start with it on. A script cannot turn it on or off. Checked 2026-10-22 on [instance streaming](https://create.roblox.com/docs/workspace/streaming).

- Cuts join time and client memory on big maps.
- Content outside the radius may not exist on the client. See [[WaitForChild and Streaming]] and [[ModelStreamingMode]].
- Radii, stream-out, and the pause mode are in [[Streaming Radius Settings]]. [[Predictive Streaming]] is a separate opt-in.
- Streaming out sets `Parent` to nil. It is not `Destroy`. See [[Stream Out Does Not Destroy]]. Assemblies have their own rule. See [[Streaming Assemblies]].
- `Player:RequestStreamAroundAsync(position)` is a one-shot preload. [[Multiple Replication Foci]] keeps extra areas loaded.
- The server always has the full world. Streaming is not a security boundary.

## Links
[[Networking and Security]] · [[Streaming Radius Settings]] · [[ModelStreamingMode]] · [[Multiple Replication Foci]] · [[WaitForChild and Streaming]] · [[Replication]] · [[Network Bandwidth Budgets]] · [[Mobile UI Design]] · [[Roblox Wiki]]
