> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Content

> [!success] Checked 2026-10-22
> [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound). `SoundId` and `AudioContent` both load and save. The class page does not publish a property named `SoundContent`, and it does not say writing one updates the other. `TimeLength` stays on [[Sound Loaded]].

`SoundId` is a `ContentId`. It is the content ID of the sound file associated with the `Sound`. The property text points at [Audio assets](https://create.roblox.com/docs/sound/assets) and does not publish a string format. That page says Studio assigns each imported audio asset a unique asset ID. It does not publish a string format either. The property is `ReadWrite`. Read and write security are both `None`. Thread safety is `ReadSafe`. The listed capability is `LegacySound`. It loads and it saves.

`AudioContent` is a `Content`. The description says it is a reference to an audio asset. It is `ReadWrite`, security `None`, thread safety `ReadSafe`, and the listed capability is `LegacySound`. It loads and it saves. Neither description says a write to `SoundId` changes `AudioContent`, or the other way around.

> [!warning] The HTML class page marks AudioContent hidden
> The [HTML class page](https://create.roblox.com/docs/reference/engine/classes/Sound) heading is `Sound.AudioContent (hidden)`. The [markdown class page](https://create.roblox.com/docs/reference/engine/classes/Sound.md) heading is `Sound.AudioContent` and does not use the word hidden. `SoundId` is not marked hidden on either page. Both stay.

## Links
[[Sound Loaded]]
