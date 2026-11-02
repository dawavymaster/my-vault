> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Wire

> [!success] Checked 2026-10-22
> [Wire](https://create.roblox.com/docs/reference/engine/classes/Wire).

A `Wire` carries one pin on `SourceInstance` to one pin on `TargetInstance`. `SourceName` defaults to `Output`. Most audio targets use `Input`. `AudioCompressor` also has a `Sidechain` pin.

`Connected` is true only when both instances and both pin names are set, those pins exist, and the graph has no cycle. The property does not load from a saved place. It is computed.

The description says only audio streams are supported today and that this may expand. The same page's connectable list also names `VideoPlayer` and `VideoDisplay`.

An `AudioPlayer` has only `Output`. An `AudioEmitter` has only `Input`. An `AudioListener` has only `Output`. `Play()` and `Stop()` on the player replicate from the server to the client. `AutoPlay` starts a player that was created or deserialized locally. It does not start a player that arrived by replication. `AssetId` is deprecated. Use `Asset`.

## Links
[[Audio Objects]] · [[Audio Emitter and Listener]] · [[Audio 2D and 3D Wiring]] · [[VideoPlayer and VideoDisplay]] · [[Building and Physics]]
