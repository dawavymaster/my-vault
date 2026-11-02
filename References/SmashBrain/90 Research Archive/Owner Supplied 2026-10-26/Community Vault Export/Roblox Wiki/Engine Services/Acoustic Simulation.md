> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Acoustic Simulation

> [!success] Checked 2026-10-22
> [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService).

`SoundService.AcousticSimulationEnabled` is the global switch for the new audio graph. When it is true, `AudioEmitter` and `AudioListener` can muffle through walls, bend around corners, and echo. When it is false, they do none of that, even if the instance's own `AcousticSimulationEnabled` is on.

`CharacterSoundsUseNewApi` is a `RolloutState` a script can read and cannot write. `Enabled` means the core character sounds are `AudioPlayer` and `AudioEmitter`. `Disabled` means they are still `Sound`.

`DefaultListenerLocation` is plugin security for both read and write. The class page says the default `AudioListener` is wired to an `AudioDeviceOutput` for you, and its `InteractionGroup` starts empty. A script should not try to set that property.

## Links
[[Audio Objects]] · [[Audio 2D and 3D Wiring]] · SoundService · [[Engine Services]]
