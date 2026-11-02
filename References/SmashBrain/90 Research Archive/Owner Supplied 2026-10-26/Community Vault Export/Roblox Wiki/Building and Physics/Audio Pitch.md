> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Pitch

> [!success] Checked 2026-10-22
> [AudioPitchShifter](https://create.roblox.com/docs/reference/engine/classes/AudioPitchShifter). The page does not publish a default for `Pitch`.

`AudioPitchShifter` multiplies the pitch of an input stream. It works in the frequency domain and may introduce artifacts with extreme pitch changes. It has one `Input` pin and one `Output` pin. `GetInputPins` returns `Input` only. `GetOutputPins` returns `Output` only.

- `Pitch` is the multiplier applied to the input stream. It ranges from 0.5 to 2. The page does not publish a default.
- `Bypass` true passes the stream through unchanged. The page does not publish a default.
- `WindowSize` controls how much audio is buffered and shifted at once. A larger window is higher quality and adds more latency. The page does not list the enum items or a default.

All three properties save. No two sentences disagree.

## Links
[[Audio Fader]] · [[Audio Wire]] · [[Building and Physics]]
