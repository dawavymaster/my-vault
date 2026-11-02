> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# EditableImage

> [!success] Released, with a published-experience toggle
> Checked 2026-10-22 on [EditableImage](https://create.roblox.com/docs/reference/engine/classes/EditableImage) and [Content](https://create.roblox.com/docs/reference/engine/datatypes/Content). The class page does not mark this as a Studio beta. [[EditableMesh Quads]] is a separate beta.

`AssetService:CreateEditableImage` makes a blank image. `CreateEditableImageAsync` makes one from an existing image. Assign it with `Content.fromObject`. Pixel `(0, 0)` is the top left. The bottom right is `(Size.X - 1, Size.Y - 1)`.

- `Size` maxes at 1024×1024 pixels. The description says the image cannot be resized and that `Size` is read-only. Make a new image, copy with `DrawImageTransformed`, then `Destroy` the old one. The property dump says ReadWrite, `can_load` false, and `can_save` true. Those two accounts stay.
- Pixel writes are `DrawCircle`, `DrawLine`, `DrawRectangle`, `DrawImage`, `DrawImageTransformed`, `DrawImageProjected`, `SampleImageProjected`, and `WritePixelsBuffer`. `ReadPixelsBuffer` only reads. Draw calls use transparency, where 0 is opaque and 1 is clear. The buffer calls use alpha bytes instead. `DrawRectangle` rejects a position outside the canvas. The other draw calls allow it.
- Only one displayed `EditableImage` updates per frame. Three displayed edits take three frames.
- The client has a strict memory budget. The page does not publish a byte cap. Server, Studio, and plugins are unlimited. `Destroy` frees the pixels immediately. One image can feed several image `Content` properties.
- A published experience rejects these APIs until Enable Mesh / Image APIs is on in Creator Dashboard settings, or Allow Mesh / Image APIs is on under Experience Settings, Security. `CreateEditableImageAsync` loads an image only when the experience owner, the logged-in Studio user, or the logged-in client player owns or is shared that asset, or holds a group role that can edit it. Anything else throws.
- The class page does not say the object replicates. The `Content` page does: an Object value is not replicated yet. A server `Content` that points at an `EditableImage` on an instance clients receive becomes an unusable placeholder. Reading or writing that placeholder throws, and it draws as a cyan and magenta checkerboard. Do not put one on the server on an instance that replicates. Publishing still goes through `PromptCreatePlatformContentAsync`, which turns the image into an asset id.

## Links
[[AssetService]] · [[Data Model Content]] · [[EditableMesh Quads]] · [[Engine API Diff September 2026]] · [[Current Engine]]
