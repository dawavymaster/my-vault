> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Sound Playback Replication

> [!success] Checked 2026-10-22
> [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService).

`SoundService.RespectFilteringEnabled` decides whether a client's `Sound:Play()` is heard by other people. The default is **true**.

- True: a LocalScript that plays a Sound is heard only on that client.
- False: that same `Play()` is replicated, and other clients hear it too.

Leave it true. A client that can start a sound everyone hears is a grief and a bandwidth cost. UI clicks and local feedback stay local. A sound that must be shared is played by the server.

`PlayLocalSound(sound)` is a different call. It plays a **copy** that only the calling client hears, no matter where the original is parented. The copy keeps `Volume`, `TimePosition`, `PlaybackSpeed`, spatialization, and SoundGroup effects. It does not keep `Looped`, and it ignores `AmbientReverb`.

## Links
SoundService · [[Sound Objects and 3D Audio]] · [[Never Trust the Client]] · [[Engine Services]]
