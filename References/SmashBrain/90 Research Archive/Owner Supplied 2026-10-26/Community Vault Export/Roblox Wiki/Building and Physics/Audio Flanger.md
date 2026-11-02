> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Flanger

> [!success] Checked 2026-10-22
> [AudioFlanger](https://create.roblox.com/docs/reference/engine/classes/AudioFlanger). The page publishes no default for `Depth`, `Mix`, `Rate`, or `Bypass`.

`AudioFlanger` overlays a delayed copy of the input and modulates that copy's pitch, which the page calls a whooshing or sweeping sound. It has one `Input` pin and one `Output` pin. `GetInputPins` returns `Input` only. `GetOutputPins` returns `Output` only. `GetConnectedWires` names those same two pins. `Bypass` true passes the stream through unchanged.

- `Depth` is how strong the pitch modulation is. The range is 0.01 to 1. That range is the maximum delay of the modulated signal. A value of 1 is 10 milliseconds. The page says a longer delay starts to sound like an echo.
- `Mix` is the balance of the plain input to the modified output. The range is 0 to 1.
- `Rate` is how fast the pitch modulates, in hertz. The range is 0 to 20.

`Depth`, `Mix`, `Rate`, and `Bypass` all save. No two sentences on those properties disagree.

## Links
[[Audio Chorus]] · [[Audio Distortion]] · [[Audio Pitch]] · [[Audio Wire]] · [[Audio Objects]] · [[Building and Physics]]
