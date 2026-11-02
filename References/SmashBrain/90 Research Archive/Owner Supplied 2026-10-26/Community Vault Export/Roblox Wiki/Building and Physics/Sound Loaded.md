> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Loaded

> [!success] Checked 2026-10-22
> [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound). `TimeLength` is 0 until the sound has loaded. `Loaded` fires at that moment, and it does not fire if you connect after the sound is already loaded. `IsLoaded` does not save.

`TimeLength` is the length of the `Sound` in seconds. If the sound is not loaded, the value is `0`. The property does not load and it does not save. The page publishes no maximum length. Volume and `PlaybackSpeed` stay on [[Sound Playback Speed]].

`IsLoaded` is true when the sound has loaded from the Roblox servers and is ready to play. It does not load and it does not save.

`Loaded` fires when the sound is loaded. It passes the `SoundId` that loaded. The page says the event only fires at the time the sound is loaded. Check `IsLoaded` before connecting. If the sound has already loaded, the event will not fire, and `Loaded:Wait()` yields indefinitely. The page does not say whether a later `SoundId` change fires the event again.

> [!warning] The dumps list both properties as ReadWrite
> `IsLoaded` and `TimeLength` are described as the loaded state and the length. Their dumps list the access as ReadWrite, with write security None. Neither description says a script write changes the value.

## Links
[[Sound Playback Speed]] · [[Sound RollOff]]
