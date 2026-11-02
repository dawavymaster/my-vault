> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Level Of Detail

> [!success] Checked 2026-10-22
> [Model.LevelOfDetail](https://create.roblox.com/docs/reference/engine/classes/Model#LevelOfDetail) and [ModelLevelOfDetail](https://create.roblox.com/docs/reference/engine/enums/ModelLevelOfDetail). The property dump publishes no default value. The enum calls `Automatic` the default behavior.

`LevelOfDetail` is a `ModelLevelOfDetail`. It is ReadWrite. Read and write security are both None. It loads and it saves. Thread safety is ReadSafe. The dump lists the capability `PluginOrOpenCloud`. The description does not say a script write errors.

It sets the level of detail for a model in an experience with instance streaming enabled. The class introduction says that, with `StreamingEnabled`, `ModelStreamingMode` controls how the model is replicated, and `LevelOfDetail` affects how it renders. Streaming behavior stays on StreamingEnabled and [[ModelStreamingMode]]. Pivot behavior stays on [[World Pivot]].

Composite or imposter meshes do not support physics, collision detection, or raycasting. The enum page and the property text use that same sentence.

The enum names four items:

- `Automatic` (0). The enum calls this the default behavior, currently equivalent to `Disabled`.
- `StreamingMesh` (1). A lower-resolution imposter mesh renders outside the streaming radius. It is a colored, coarse mesh that wraps all child parts. It does not support textures.
- `Disabled` (2). A lower-resolution mesh is not displayed.
- `SLIM` (4). A Scalable Lightweight Interactive Model renders a composite of all child parts at progressively lower resolutions, at distances based on the streaming radius. The page says this greatly improves visual quality over `StreamingMesh`.

The table names values 0, 1, 2, and 4. It does not name a value of 3.

The property text says `StreamingMesh` and `SLIM` in the same words as the enum. It says that when the property is `Disabled` or `Automatic`, lower-resolution meshes are not displayed. That matches the enum sentence that `Automatic` is currently equivalent to `Disabled`. The performance-guide note stays on [[SLIM Level of Detail]].

No two sentences disagree.

## Links
[[World Pivot]] · [[SLIM Level of Detail]] · StreamingEnabled · [[ModelStreamingMode]] · [[Building and Physics]]
