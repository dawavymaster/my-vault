> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Chorus

> [!success] Checked 2026-10-22
> [AudioChorus](https://create.roblox.com/docs/reference/engine/classes/AudioChorus). The page publishes no default for `Depth`, `Mix`, `Rate`, or `Bypass`.

`AudioChorus` duplicates the input stream and modulates the pitch of several delayed copies, so one voice can sound like several. It has one `Input` pin and one `Output` pin. `GetInputPins` returns `Input` only. `GetOutputPins` returns `Output` only. `Bypass` true passes the stream through unchanged.

- `Depth` changes the maximum delay of those copies. The range is 0 to 1, which the page says is 0 to 100 milliseconds of maximum delay.
- `Mix` is the balance of the plain input to the modified output. The range is 0 to 1.
- `Rate` is how fast the pitch modulates, in hertz. The range is 0 to 20.

`Depth`, `Mix`, `Rate`, and `Bypass` all save. No two sentences on those properties disagree.

## Links
[[Audio Distortion]] · [[Audio Pitch]] · [[Audio Wire]] · [[Audio Objects]] · [[Building and Physics]]
