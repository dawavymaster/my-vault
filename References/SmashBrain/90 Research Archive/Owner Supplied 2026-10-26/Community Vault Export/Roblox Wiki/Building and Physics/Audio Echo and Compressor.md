> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Echo and Compressor

> [!success] Checked 2026-10-22
> [AudioEcho](https://create.roblox.com/docs/reference/engine/classes/AudioEcho) and [AudioCompressor](https://create.roblox.com/docs/reference/engine/classes/AudioCompressor). Neither page publishes defaults for the ranges below.

`AudioEcho` overlays delayed copies of a stream. It has one `Input` pin and one `Output` pin. `Bypass` true passes the stream through unchanged.

- `DelayTime` is 0.001 to 5 seconds.
- `Feedback` is 0 to 1. 0 is a single echo. 1 means old echoes never fully disappear.
- `RampTime` is 0 to 60000 seconds. That is how long a change of `DelayTime` takes to interpolate.
- `DryLevel` and `WetLevel` are each -80 to 10 decibels.

`AudioCompressor` clamps momentary loudness. Its input pins are `Input` and `Sidechain`. Its output pin is `Output`. `Bypass` true passes the stream through unchanged. When any wire is connected to `Sidechain`, `Threshold` analyzes those streams instead of the `Input` streams.

- `Attack` is 0.0001 to 0.5 seconds.
- `Release` is 0.01 to 5 seconds.
- `Threshold` is -60 to 0 decibels.
- `Ratio` is 1 to 50.
- `MakeupGain` is -30 to 30 decibels.

## Links
[[Audio Objects]] · [[Audio Wire]] · [[Acoustic Simulation]] · [[Building and Physics]]
