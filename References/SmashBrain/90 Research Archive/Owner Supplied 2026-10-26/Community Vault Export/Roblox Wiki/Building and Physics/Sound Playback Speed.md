> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Playback Speed

> [!success] Checked 2026-10-22
> [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound). `Volume` is 0 to 10 and defaults to 0.5. The property description does not publish a `PlaybackSpeed` range or a default.

`Volume` is the loudness of the `Sound`. It can be set between 0 and 10, and it defaults to 0.5. It saves. If the sound is in a `SoundGroup`, that group's `Volume` changes the playback volume. It does not change this property.

`PlaybackSpeed` sets how fast the sound plays. A higher value plays faster and at a higher pitch. It saves. The property description does not publish a minimum, a maximum, or a default. The sample on that property sets the value to 1 and labels that assignment the default. The same sample also sets 3 and 0.5. Those are examples, not a published range.

`Pitch` is deprecated in favor of `PlaybackSpeed`. It can load and it does not save. Its description says a greater integer makes the sound higher and faster. Its dump type is a float, the same type as `PlaybackSpeed`.

`PlaybackLoudness` is a different property. It is how loud the sound is at the moment it is read, from 0 to 1000. It does not save. It is not `Volume`.

> [!warning] The page does not publish a PlaybackSpeed range
> The property description states no minimum and no maximum. The sample comment is the only place that calls 1 the default. `Pitch` says "integer" while its dump type is float.

## Links
[[Sound RollOff]] · [[Sound Objects and 3D Audio]] · [[Sound Playback Replication]] · SoundService · [[Building and Physics]]
