> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Predictive Streaming

> [!success] Checked 2026-10-22
> [Instance streaming](https://create.roblox.com/docs/workspace/streaming).

`Workspace.PredictiveStreamingMode` is off until you set it to Enabled in Studio. The streaming properties are not scriptable, including this one.

When it is on, the engine adds small temporary foci on top of the foci you already have. It does not replace `RequestStreamAroundAsync` or `AddReplicationFocus`. If you already have a focus at that spot, it does not add a second one. A prediction that is not used expires, and the extra content unloads. Low-memory clients skip the prediction.

Two signals are documented:

- On death, small foci appear at possible spawn locations before the character loads.
- After a `CFrame` move, a small focus stays at the place the player left, so a quick return does not have to stream that area from nothing.

## Links
StreamingEnabled · [[Multiple Replication Foci]] · [[Streaming Radius Settings]] · [[Networking and Security]]
