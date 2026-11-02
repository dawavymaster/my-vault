> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ContentProvider PreloadAsync

> [!success] Released
> Checked 2026-10-22. [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider).

`ContentProvider:PreloadAsync(instances, callback)` yields until the engine has requested the assets linked from those instances. The method itself does not error if one asset fails. The callback receives the content id and an `AssetFetchStatus`, and a failed asset also prints.

- Pass instances, not a bare list of id strings, when the property that holds the id matters. A `Sound` uses `SoundId`. A `Decal` in the docs sample uses `ColorMapContent`.
- Preload the loading screen, the UI, and the spawn area. Do not pass `Workspace`.
- Let the player skip the screen, or skip it on a timer.
- `SurfaceAppearance` and `MaterialVariant` are not preloaded by this call. Their textures still stream in later. Calling it on a SurfaceAppearance does nothing.
- If the instance is not visible, the texture may be downloaded into the disk cache and then unloaded to save memory. Preloading a hidden icon does not guarantee it is in GPU memory when you show it.
- Assets stream in anyway as they are needed, whether or not StreamingEnabled is on. Preload is only for avoiding a pop the first time they are needed.

Pair this with [[Custom Loading Screens]] in ReplicatedFirst. Do not block the whole join on every pet mesh.

## Links
[[Custom Loading Screens]] · [[ReplicatedFirst]] · [[MeshParts]] · [[SurfaceAppearance and PBR]] · [[MaterialVariants and MaterialService]] · [[Engine Services]]
