> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# FloatCurve

> [!success] Checked 2026-10-22
> [FloatCurve](https://create.roblox.com/docs/reference/engine/classes/FloatCurve).

`FloatCurve` is an Instance: a sorted list of `FloatCurveKey` values that animate one number. The class page does not say to parent it under a Folder. See [[CurveAnimation]].

- `InsertKey` adds one key. A key at the same time replaces the old one. The returned array is `true` and the index when a key was added, or `false` and the index when one was replaced.
- `SetKeys` clears the curve, sorts the new keys by ascending time, and drops keys that share a time. It returns how many were inserted.
- The page publishes no time range and no key cap. `Length` is the number of keys. The dump says ReadWrite, `can_load` false, and `can_save` true. The description does not say what writing `Length` does.
- The shape between two keys comes from `FloatCurveKey.Interpolation`. `GetKeyAtIndex` and `GetKeys` return copies.

The `InsertKey` return text says "the index at which the marker was added." The method inserts a key. `GetValueAtTime` is an optional number, and the page does not say when that result is missing.

## Links
[[CurveAnimation]] · [[FaceControls]] · [[Building and Physics]]
