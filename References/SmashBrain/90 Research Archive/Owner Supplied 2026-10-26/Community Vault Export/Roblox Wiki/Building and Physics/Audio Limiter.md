> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Audio Limiter

> [!success] Checked 2026-10-22
> [AudioLimiter](https://create.roblox.com/docs/reference/engine/classes/AudioLimiter). The page publishes no default for `MaxLevel`, `Release`, or `Bypass`.

`AudioLimiter` limits how loud an input stream is allowed to be. When the stream exceeds the maximum level, its volume is reduced for a moment. It has one `Input` pin and one `Output` pin. `GetInputPins` returns `Input` only. `GetOutputPins` returns `Output` only. `GetConnectedWires` names those same two pins. `Bypass` true passes the stream through unchanged.

- `MaxLevel` is the loudest volume, in decibels, that passes without reduction. The range is `-12` to `0`. A louder input is turned down to compensate.
- `Release` is how long, in seconds, a stream that is no longer over the limit takes to return to its normal volume. The range is `0.001` to `1`.

The page does not name a threshold property or a makeup property. `MaxLevel`, `Release`, and `Bypass` all save. No two sentences on those properties disagree.

## Links
[[Audio Flanger]] · [[Audio Chorus]] · [[Audio Distortion]] · [[Audio Wire]] · [[Audio Objects]] · [[Building and Physics]]
