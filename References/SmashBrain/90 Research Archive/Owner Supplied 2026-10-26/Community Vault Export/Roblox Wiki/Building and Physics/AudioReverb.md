> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# AudioReverb

> [!success] Checked 2026-10-22
> [AudioReverb](https://create.roblox.com/docs/reference/engine/classes/AudioReverb).

`AudioReverb` sits on a wire and models room echo. It has one `Input` pin and one `Output` pin. `Bypass` true passes the stream through unchanged. The page does not publish defaults for the ranges below.

- `DecayTime` is 0.1 to 20 seconds. `DecayRatio` is 0.1 to 1, and it compares decay above `ReferenceFrequency` with the total decay.
- `Density` and `Diffusion` are each 0.1 to 1.
- `DryLevel` and `WetLevel` are each -80 to 20 decibels.
- `EarlyDelayTime` is 0 to 0.3 seconds. `LateDelayTime` is 0 to 0.1 seconds.
- `HighCutFrequency`, `LowShelfFrequency`, and `ReferenceFrequency` are each 20 to 20,000 hertz. `LowShelfGain` is -36 to 12 decibels.

This is the effect on the wire. It is not the global room switch on [[Acoustic Simulation]].

## Links
[[Audio Objects]] · [[Audio Wire]] · [[Acoustic Simulation]] · [[Building and Physics]]
