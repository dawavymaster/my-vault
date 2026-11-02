> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Marker Curve

> [!success] Checked 2026-10-22
> [MarkerCurve](https://create.roblox.com/docs/reference/engine/classes/MarkerCurve).

`MarkerCurve` is a chronological list of string markers. Each marker stores a time and a string. The string cannot exceed 64 characters and must contain only printable characters. The page does not say what a longer string or a non-printable character does.

- Two markers cannot share a time. `InsertMarkerAtTime` adds a marker, or modifies the marker already at that time. The returned array is `true` and the index when a marker was added, or `false` and the index when one was modified.
- The page publishes no marker-count cap. `Length` is the number of markers. The dump says ReadWrite, `can_load` false, and `can_save` true. The description does not say what writing `Length` does.
- `GetMarkerAtIndex` takes a one-based index in chronological order and returns the time and string. An index outside the range throws. `GetMarkers` returns every marker's time and string.
- `RemoveMarkerAtIndex` starts at an index. `count` defaults to `1`. It returns how many markers were actually removed, which can be less than `count`.

The return sentence says "the index of the added marker" even when the boolean is `false` and the call modified an existing marker. Rotation rules stay on [[RotationCurve]].

## Links
[[RotationCurve]] · [[CurveAnimation]] · [[Building and Physics]]
