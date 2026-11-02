> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# StudioService

> [!success] Checked 2026-10-22
> [StudioService](https://create.roblox.com/docs/reference/engine/classes/StudioService).

This service is for plugins. It reads Studio's move tools and imports files from the user's disk.

- `ActiveScript` is the script open in the editor, or nil.
- `GridSize` is the move snap in studs. `RotateIncrement` is the rotate snap in degrees. `UseLocalSpace` is the local-versus-world toggle, the same one as Ctrl+L or Cmd+L.
- `DraggerSolveConstraints` and `ShowConstraintDetails` are read-only and default to false. Read them if a custom dragger should match the Model tab.
- `DrawConstraintsOnTop` is deprecated and does nothing.
- `StudioLocaleId` is Studio's locale, such as `en_US`, for plugin text.
- `Secrets` is not readable by a plugin. Read secrets at runtime with `HttpService:GetSecret`.

Import and icon calls are PluginSecurity:

- `GetClassIcon(className)` returns `Image`, `ImageRectOffset`, and `ImageRectSize` for an Explorer icon.
- `GetUserId` is the logged-in Studio user, or 0 if nobody is logged in.
- `PromptImportFileAsync` takes extensions without a dot, such as `{"png"}`. It returns nil if the user cancels or the file is over 100 megabytes. No filter means any type.
- `PromptImportFilesAsync` errors if the filter list is empty. No selection returns an empty list. One oversized file makes the whole call return nil.
- `PromptImportFile` and `PromptImportFiles` are also on the class page. The description points plugins at the Async calls.

## Links
[[Writing a Studio Plugin]] · [[Plugin Mouse and Settings]] · [[Studio and Tooling]]
