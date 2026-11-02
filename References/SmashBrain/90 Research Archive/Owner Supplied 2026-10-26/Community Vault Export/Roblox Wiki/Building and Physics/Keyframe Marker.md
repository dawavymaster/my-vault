> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Keyframe Marker

> [!success] Checked 2026-10-22
> [KeyframeMarker](https://create.roblox.com/docs/reference/engine/classes/KeyframeMarker).

A `KeyframeMarker` belongs under a `Keyframe`. Set `Parent`, or call `Keyframe:AddMarker`. `RemoveMarker`, or clearing `Parent`, takes it off. `GetMarkers` lists the markers on that keyframe.

`Value` is a string. A script can read and write it, and it loads and saves. The page calls the property optional. When the keyframe is reached, that string is passed into the function connected to the marker signal. The page publishes no character limit and no default. The curve marker's string rule stays on [[Marker Curve]].

`Name` is the instance name. The page says names do not need to be unique. Two markers on one keyframe can share a name, and the signal for that name fires once for every one of them.

The property dump types `Value` as a string. The add-marker samples assign `100`. The listening sample names the callback argument `paramString`. The using section names `AnimationTrack.GetKeyframeMarkerReached`. The same page later names `AnimationTrack:GetMarkerReachedSignal`.

Pose rules stay on [[Keyframe]]. Playback stays on [[Animation Track]].

## Links
[[Marker Curve]] · [[Keyframe]] · [[Animation Track]] · [[Building and Physics]]
