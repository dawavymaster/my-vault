> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# HapticEffect

> [!success] Checked 2026-10-22
> [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect). [HapticService](https://create.roblox.com/docs/reference/engine/classes/HapticService) says to use this for new work.

Parent a `HapticEffect` and call `Play` and `Stop`. The class page lists phones that support haptics, PlayStation and Xbox gamepads, and Quest Touch controllers.

`Type` picks a preset such as `GameplayExplosion` or `GameplayCollision`. `Custom` needs `SetWaveformKeys`. Each key is time in milliseconds, an intensity from 0 to 1, and an interpolation mode.

`Looped` repeats until `Stop`. `Ended` does not fire for a loop, and it does not fire if you stop the effect before it finishes.

`Position` and `Radius` place the impact relative to the input device. Some gamepads do not have both a small and a large motor. The page says gamepad large left and right is not supported on PC.

## Links
[[HapticService]] · [[VRService]] · [[User Input Service]] · [[Engine Services]]
