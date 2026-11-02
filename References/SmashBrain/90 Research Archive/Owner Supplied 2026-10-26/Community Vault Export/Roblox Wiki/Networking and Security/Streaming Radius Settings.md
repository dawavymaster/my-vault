> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Streaming Radius Settings

Workspace properties that control how much of the world streams to each client under StreamingEnabled.

- `StreamingMinRadius` defaults to 64 studs. The guide says leave it there so low-end devices can scale down. Raising it costs memory and server bandwidth.
- `StreamingTargetRadius` defaults to 1024 studs. It must be larger than the minimum or there is no buffer and pauses get worse. The engine may keep instances past the target if memory allows.
- `StreamOutBehavior`: LowMemory is the default. Opportunistic is the recommended setting. See [[Stream Out Does Not Destroy]].
- `StreamingIntegrityMode`: `PauseOutsideLoadedArea` is the recommended pause when the player walks into unloaded space. `Player.GameplayPaused` is the signal. `GuiService:SetGameplayPausedNotificationEnabled(false)` hides the default notice.
- `ModelStreamingBehavior` defaults to Legacy. Improved is recommended for models that contain parts. See [[ModelStreamingMode]].
- `PredictiveStreamingMode` is a separate opt-in. See [[Predictive Streaming]].
- None of these Workspace properties can be set from a script. Checked 2026-10-22 on [instance streaming](https://create.roblox.com/docs/workspace/streaming).

## Links
[[Networking and Security]] · StreamingEnabled · [[ModelStreamingMode]] · [[Stream Out Does Not Destroy]] · [[Predictive Streaming]] · [[Network Bandwidth Budgets]] · [[MeshParts]] · [[Roblox Wiki]]
