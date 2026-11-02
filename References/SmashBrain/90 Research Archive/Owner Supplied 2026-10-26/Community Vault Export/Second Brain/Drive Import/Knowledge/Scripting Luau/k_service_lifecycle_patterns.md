> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Service Lifecycle: Init then Start
Skills: [[skill_scripting_luau]] (+ [[skill_studio_workflow]])
Source: `Sleitnick/Knit/src/KnitServer.luau, docs/executionmodel.md; Quenty/NevermoreEngine/docs/architecture/servicebag.md`
- Pattern both Knit and Nevermore share: each service is a singleton module with `Init` (wire deps, no yielding) and `Start` (run loops, may yield). One Script on server, one LocalScript on client boots everything.
- Boot order: require all services -> call every `Init` (all finish first) -> `task.spawn` each `Start`. So in Start, every other service is ready.
- Never yield in Init: one slow service would delay the whole game start. Put DataStore/HTTP calls in Start or return promises.
- Keep server services in ServerScriptService/ServerStorage so clients can't read them.
- Knit trick: the client remotes folder is parented to ReplicatedStorage only after Start finishes, so clients never see half-built services.
- Knit trick: `debug.setmemorycategory(service.Name)` before Init/Start, so the Dev Console memory tab shows memory per service.
- Freeze the service table after boot (`table.freeze`) so nobody adds services or client methods late.
- Nevermore ServiceBag: `bag:GetService(require(Module))` inside Init pulls in dependencies; services start in the order they were initialized.
- Minimal own version (no lib):
  `for _, m in mods do m:Init() end`
  `for _, m in mods do task.spawn(m.Start, m) end`
- Middleware idea (Knit): inbound fn `(player, args) -> (ok, ...)` runs before every client->server call; good spot for type checks and rate limits.
Related: [[k_library_picker_map]] · [[k_maid_binder_cleanup]] · [[f_core_scripting_patterns]] · [[g_developer_modules_setup]]
Linked from: [[k_networking_libs_lessons]]
