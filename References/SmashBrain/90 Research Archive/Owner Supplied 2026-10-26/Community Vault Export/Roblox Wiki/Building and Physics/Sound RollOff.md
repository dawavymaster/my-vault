> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound RollOff

> [!success] Checked 2026-10-22
> [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound). The page does not publish a default stud distance or a default `RollOffMode`.

A `Sound` parented to a `BasePart` or an `Attachment` plays from that part's position or the attachment's world position. Volume then depends on the distance from the client's listener, which is the camera position by default. A sound parented anywhere else is global and stays at one volume. The roll-off properties below apply only to the parented case. All three save.

- `RollOffMode` controls how the volume fades as the listener moves away from that parent. The property section does not name the modes. A later section on the same page, under the deprecated `MaxDistance`, names Inverse, InverseTapered, Linear, and LinearSquared.
- `RollOffMinDistance` is the distance, in studs, where attenuation starts.
- `RollOffMaxDistance` is the farthest distance, in studs, at which the listener can still hear the sound.
- How either distance changes the fade depends on `RollOffMode`. The page does not give those two distances a number.

`EmitterSize` is deprecated. The page says to use `RollOffMinDistance` and `RollOffMaxDistance` in new work. It is the minimum distance, in studs, where a 3D sound starts to attenuate, and `RollOffMode` decides the fade past that distance. It can load and it does not save. The page does not publish its default. A sample sets it to 5 as an example, not as the default.

`Looped` repeats the sound after it finishes. The page does not say whether it starts true or false. `Ended` does not fire while it is true. `TimePosition` is the playback progress in seconds and can be set before or during playback. It increases by `PlaybackSpeed` each second. At `TimeLength` the sound stops unless it is looped. Setting it past the length of a looped track does not wrap. It saves. The page does not publish a default other than the `Play()` rule below.

`Playing` says whether the sound is playing. It can be toggled, it always replicates, and it saves. In Studio edit mode, setting it true does not start playback. Playback starts at runtime. Setting it false does not reset `TimePosition`, and setting it true again continues from that position. The page says not to confuse it with `IsPlaying`.

> [!warning] The page disagrees with itself
> The `Playing` description says using `Play()` to resume resets `TimePosition` to 0. The `Play()` method says it sets `TimePosition` to the last value a script set, or to 0 if a script has not set it, and then sets `Playing` true. `Pause()` sets `Playing` false and leaves `TimePosition`. `Resume()` sets `Playing` true and does not change `TimePosition`. `Stop()` sets `Playing` false and then sets `TimePosition` to 0. The `IsPlaying` description says that property is read-only. Its dump lists the access as ReadWrite.

## Links
[[Sound Objects and 3D Audio]] · [[Volumetric Sound]] · [[Sound Playback Replication]] · [[Building and Physics]]
