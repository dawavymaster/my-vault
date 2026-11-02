> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Vector3Curve

> [!success] Checked 2026-10-22
> [Vector3Curve](https://create.roblox.com/docs/reference/engine/classes/Vector3Curve).

`Vector3Curve` groups three [[FloatCurve]] channels, named `X`, `Y`, and `Z`. The class page does not list `InsertKey` and does not say what that call returns. The sample inserts keys on the child curves. See [[FloatCurve]]. The page publishes no key cap and no time range.

- `X()`, `Y()`, and `Z()` return the first child `FloatCurve` with that name. If none exists, the method creates an empty one.
- A missing curve, or a curve with no keys, does not participate. `GetValueAtTime` returns an array of three numbers. A missing channel, or a channel with no key, is `nil`.

The opening says the curve groups three `FloatCurve` instances. `X()`, `Y()`, and `Z()` create a channel only when none exists, so a channel can be absent until that call. `GetValueAtTime` says the result is an array of three numbers, and a missing channel is `nil`. The returns line says it returns the three `FloatCurve`s. The sample comment writes `void` for a missing channel.

## Links
[[FloatCurve]] · [[CurveAnimation]] · [[Building and Physics]]
