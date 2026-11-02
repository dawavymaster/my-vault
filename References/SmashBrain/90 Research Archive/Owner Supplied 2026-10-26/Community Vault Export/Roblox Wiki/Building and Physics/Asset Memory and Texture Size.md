> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Asset Memory and Texture Size

> [!success] Current guidance
> Checked 2026-10-22. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve).

GPU memory follows pixel count, not the file you uploaded. A 1024×1024 texture costs four times a 512×512. Compressing the file, picking a smaller color format, or stripping alpha does not shrink that GPU cost. The engine starts at a lower quality and raises it from device memory, distance, and how many screen pixels the texture covers.

- Unless the image is huge on screen, stay at or under 512×512. Small UI is usually under 256×256.
- Upload each mesh and image once. Duplicate ids load the same pixels twice.
- Tint one texture with `SurfaceAppearance.Color` instead of uploading a copy per color.
- The importer does not dedupe. Import pieces, then duplicate them in Studio.
- One trim sheet or one UI sprite sheet, shown with `ImageRectOffset` and `ImageRectSize`, beats a folder of tiny images.
- Audio that is all loaded at join is a memory cost too. Preload the spawn, not the whole library. See [[ContentProvider PreloadAsync]].

Streaming is still the biggest client-memory lever. See [[Join Load and Replication Cost]].

## Links
[[Draw Calls and Instancing]] · [[SurfaceAppearance and PBR]] · [[Image ScaleType and 9-Slice]] · [[ContentProvider PreloadAsync]] · [[Building and Physics]]
