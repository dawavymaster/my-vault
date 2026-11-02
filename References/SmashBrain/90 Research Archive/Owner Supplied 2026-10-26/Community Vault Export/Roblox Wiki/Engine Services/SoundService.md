> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SoundService

> [!success] Checked 2026-10-22
> [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService). The audio guide discourages new `Sound` and `SoundGroup` work. See [[Audio Objects]].

SoundService is the mixer for the legacy Sound system and the switchboard for the new audio graph.

- `SoundGroup` children are the mixer channels. Set `Sound.SoundGroup`, then change the group's `Volume`.
- `AmbientReverb`, `RolloffScale`, `DistanceFactor` (default 3.33 studs per meter), and `DopplerScale` tune 3D `Sound` objects parented to a part or an attachment. See [[Volumetric Sound]].
- A Sound on a part is positional. A Sound on SoundService or a GUI is 2D.
- `PlayLocalSound` plays a client-only copy. `RespectFilteringEnabled` defaults to true so a LocalScript `Play()` stays on that client. See [[Sound Playback Replication]].
- Occlusion and the default listener live on [[Acoustic Simulation]].
- An audio asset the experience is not allowed to use will not load. See [[Audio Asset Privacy]].

```lua
local SFX = game:GetService("SoundService")
SFX.Music.Volume = 0.5
SFX:PlayLocalSound(SFX.UIClick)
```

## Links
[[Audio Objects]] · [[Sound Playback Replication]] · [[Volumetric Sound]] · [[Acoustic Simulation]] · [[Audio Asset Privacy]] · [[Engine Services]]
