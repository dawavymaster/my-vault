> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Content Data Type

> [!success] Released
> Checked 2026-10-22. [Content](https://create.roblox.com/docs/reference/engine/datatypes/Content). This is the datatype. [[Data Model Content]] is a different bake API and was announced as its own Studio beta.

A `Content` value wraps one source. `SourceType` says which field is set: `None`, `Uri`, `Object`, or `Opaque`.

- `Content.fromUri` stores an asset URI. An empty string returns `Content.none`.
- `Content.fromAssetId` is `fromUri` with an `rbxassetid://` URI. An id of `0` returns `Content.none`. A non-finite id throws. The page's examples are `math.huge()` and `0/0`.
- `Content.fromObject` stores a strong reference. That reference keeps the object alive. `nil` throws. The page lists an `Opaque` field and does not list a constructor for it.
- `Content.none` is the empty value. Its source type is `None`.

Replication is not supported yet for an `Object` value. When an instance whose `Content` property holds an object replicates, clients get an unusable placeholder of the same type. Reading or writing that placeholder throws, and it draws as a cyan and magenta checkerboard. Do not put an `EditableImage` or an `EditableMesh` on the server on an instance that clients receive. The page does not say a `Uri` value is blocked the same way. See [[EditableImage]].

## Links
[[EditableImage]] · [[Data Model Content]] · [[AssetService]] · [[Current Engine]]
