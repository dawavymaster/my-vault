> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RotationCurve

> [!success] Checked 2026-10-22
> [RotationCurve](https://create.roblox.com/docs/reference/engine/classes/RotationCurve). [EulerRotationCurve](https://create.roblox.com/docs/reference/engine/classes/EulerRotationCurve). [RotationCurveKey](https://create.roblox.com/docs/reference/engine/datatypes/RotationCurveKey).

A [[CurveAnimation]] rotation channel is a `RotationCurve` or an `EulerRotationCurve`. Neither page says the stored rotation is a quaternion. The page publishes no key cap.

- `RotationCurve` holds a sorted list of `RotationCurveKey` values. A key stores `Time` in seconds and `Value` as a `CFrame`. Only the rotational part of that `CFrame` is used. The position is ignored. `Value` defaults to `CFrame.identity`. `Time` defaults to `0`.
- `Interpolation` defaults to `Cubic`. `Constant` holds the key until the next one. `Linear` is spherical linear interpolation between this key and the next. The page does not call that a quaternion. `Cubic` uses the tangents. `RightTangent` can be set only in `Cubic` mode. An uninitialized tangent is evaluated as `0`.
- `InsertKey` replaces a key at the same time. `SetKeys` sorts by ascending time and removes duplicate times in a stable way. `GetValueAtTime` returns a `CFrame`. An empty curve is `CFrame.identity`.
- `Length` is the number of keys. The dump says ReadWrite, `can_load` false, and `can_save` true. The description does not say what writing `Length` does.

`EulerRotationCurve` stores the rotation as three Euler-angle [[FloatCurve]] channels named `X`, `Y`, and `Z`. It does not say quaternion.

- `X()`, `Y()`, and `Z()` return the first child `FloatCurve` with that name. If none exists, the method creates an empty one.
- `RotationOrder` is the Euler order. It loads and saves. The page does not name the default or the enum items.
- `GetRotationAtTime` returns a `CFrame` built from those three angles in `RotationOrder`. An empty channel is zero. `GetAnglesAtTime` returns the three angles. A missing channel, or a channel with no key, is `nil`. Time is in seconds.

The `InsertKey` return text says "the index at which the marker was added." The method inserts a key. `GetAnglesAtTime` returns `nil` when no key is found. `GetRotationAtTime` treats an empty channel as zero. The pages do not say those are the same case. `RightTangent` returns `nil` when it was never assigned, and the constructor says an uninitialized tangent is evaluated as `0`.

## Links
[[CurveAnimation]] · [[FloatCurve]] · [[Building and Physics]]
