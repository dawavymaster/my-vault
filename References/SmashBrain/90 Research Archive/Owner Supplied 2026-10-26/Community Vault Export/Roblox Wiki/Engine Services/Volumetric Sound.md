> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Volumetric Sound

> [!success] Checked 2026-10-22
> [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService).

`SoundService.VolumetricAudio` changes a `Sound` whose parent is a `Part`.

| Value | Where the sound comes from |
|---|---|
| `Disabled` | One point, the center of the part |
| `Enabled` | Every point inside the part |

It does not change a Sound parented to anything else. A large waterfall or a room-sized machine wants Enabled. A footstep on a small part does not.

How fast that sound gets quiet is `RolloffScale`. Attenuation still starts at the Sound's `RollOffMinDistance` and the sound is still silent past `RollOffMaxDistance`, whatever `RolloffScale` is. `DistanceFactor` defaults to **3.33**, meaning one meter is 3.33 studs for the Doppler shift on a Sound parented to a `BasePart` or an `Attachment`. `DopplerScale` is how strong that pitch shift is.

## Links
SoundService · [[Sound Objects and 3D Audio]] · [[Audio Objects]] · [[Engine Services]]
