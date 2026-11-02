> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Studio Script Sync

> [!success] Released
> Guide checked 2026-10-22. [Script Sync](https://create.roblox.com/docs/scripting/sync). Full release was in the 15 June 2026 weekly recap.

Right-click a folder, choose Sync to…, and pick a directory. Studio remembers it and resumes on the next open. Sync a folder, not one script, so new files appear without another setup. Open in External Editor works on a single script.

Use this when the place stays the source of truth and you want Cursor, VS Code, or Sublime. Use [[Rojo]] when the repo is the source of truth for the whole place, not just scripts. An external editor cannot drive the Studio debugger.

| File | Instance |
|---|---|
| `name.luau` | ModuleScript |
| `name.server.luau` | Script, RunContext Server |
| `name.client.luau` | Script, RunContext Client |
| `name.local.luau` | LocalScript |
| `name.legacy.luau` | Script, RunContext Legacy |
| `name.plugin.luau` | Script, RunContext Plugin |
| `name/` | Folder |
| `name/init.*.luau` | A script that has children |

Limits: 10,000 scripts under one synced root, and 128 roots.

- Only Script, LocalScript, ModuleScript, and Folder sync. Do not sync a folder that also holds parts.
- Packages can sync. The PackageLink is not written to disk.
- Do not sync scripts that have attributes or tags. Sync ignores them, and a later delete or an old disk copy can drop that data.
- Names must be legal files. Duplicates and bad characters stop the sync until you fix them.
- Team Create shows who is syncing. Two people editing one synced script will overwrite each other. New instances under a synced tree get a numeric suffix so names do not collide.
- The conflict dialog lists what Keep Studio and Keep Disk will add, change, or delete. The default on open is not to resume a conflicted sync.
- Deleting a file only removes Luau. Models and parts stay.
- To delete the root you synced: Stop Sync, delete the files, then delete it in Studio. Children can be deleted from either side.

The docs recommend the community Luau Language Server plus its Studio companion, plus Selene and StyLua. They are not Roblox products. Read who published them before you install.

## Links
[[Rojo]] · [[Luau LSP]] · [[Selene Linter]] · [[StyLua Formatter]] · [[Git Workflow for Roblox]] · [[Team Create]] · [[RunContext Property]] · [[Studio and Tooling]] · [[Current Engine]]
