> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Loop

> [!success] Checked 2026-10-22
> [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound). `Looped` saves, and the property text does not publish a true or false default. `TimePosition` can be set before playback. The page does not say that write requires the sound to be loaded. `TimeLength` stays on [[Sound Loaded]].

`Looped` sets whether the `Sound` repeats once it has finished playing. It is a boolean. A script can read and write it, and it loads and saves. The property text does not publish a default. Samples set it true. Those assignments are examples, not a stated default. `Ended` does not fire while `Looped` is true, because the sound keeps playing when it reaches the end. `Ended` also does not fire when playback is stopped early.

`DidLoop` fires each time the sound loops. It passes the content id and `numOfTimesLooped`, an integer count of how many times that sound has looped. `Stop()` resets that counter, so the next `DidLoop` passes `1`. The page publishes no loop-count cap. The sample that stops after a chosen count uses `5` as that function's argument. That number is an example, not a limit.

`TimePosition` is the playback progress in seconds. A script can read and write it, and it loads and saves. The property text does not publish a default. While the sound plays, it increases by `PlaybackSpeed` each second. When it reaches `TimeLength`, the sound stops unless it is `Looped`. Setting it past the length of a looped track does not wrap. The sample that wants a wrap subtracts `TimeLength` once when the new position is at least that length. How `Play()` treats the position stays on [[Sound RollOff]]. `PlaybackSpeed` stays on [[Sound Playback Speed]].

The property text says `TimePosition` can be changed before playback and during playback. The sample assigns it, then calls `Play()`, and does not wait for `Loaded`. The page does not say that assignment requires the sound to be loaded, and it does not say what the value is while `TimeLength` is still `0`.

## Links
[[Sound Loaded]] · [[Sound Playback Speed]] · [[Sound RollOff]]
