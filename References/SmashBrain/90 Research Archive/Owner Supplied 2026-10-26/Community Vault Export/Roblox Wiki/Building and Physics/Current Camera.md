> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Current Camera

> [!warning] Checked 2026-10-22
> [Workspace.CurrentCamera](https://create.roblox.com/docs/reference/engine/classes/Workspace#CurrentCamera). The property page says setting it destroys every other `Camera` in the `Workspace`. The [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera) class page says only cameras parented directly to `Workspace` are destroyed, and a camera inside a `Folder` or `Model` stays.

`Workspace.CurrentCamera` is the `Camera` the local player is using. The dump is `ReadWrite`. Read security and write security are both `None`. The property can load and it can save. The docs source for this property tags it `NotReplicated`. The rendered class-page dump does not print that tag, and the description never uses the word replicate. It tells you to use this property for a client's camera rather than a child of `Workspace` named `Camera`.

The [camera guide](https://create.roblox.com/docs/workspace/camera) says each client has its own `Camera` in the local `Workspace`, reached through this property.

Setting the property destroys the previous `CurrentCamera` along with the other cameras the page names. Setting it to `nil`, or to a camera that is not a descendant of `Workspace`, or destroying `CurrentCamera` some other way, creates a new `Camera` and assigns it. The page says to avoid those cases.

## Links
[[Workspace Wind]] · [[Camera Type]] · Camera · Workspace · [[Building and Physics]]
