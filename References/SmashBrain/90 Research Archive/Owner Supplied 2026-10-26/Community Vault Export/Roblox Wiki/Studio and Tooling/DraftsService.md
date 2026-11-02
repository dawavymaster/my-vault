> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# DraftsService

> [!success] Checked 2026-10-22
> [DraftsService](https://create.roblox.com/docs/reference/engine/classes/DraftsService).

In Team Create with collaborative editing, a change to a Script, LocalScript, or ModuleScript stays a local draft. Other people do not see it until the draft is committed.

`GetDrafts` lists drafts. `GetDraftStatus` reports one. `GetEditors` lists who is editing a script. `CommitEdits` publishes. `DiscardEdits` drops the draft. `RestoreScripts` and `UpdateToLatestVersion` reconcile with the server. `ShowDiffsAgainstBase` and `ShowDiffsAgainstServer` open the diff views.

`DraftAdded`, `DraftRemoved`, `DraftStatusChanged`, and `EditorsListChanged` fire as that state changes. The service exists in Studio. Get it with `GetService("DraftsService")`.

## Links
[[Team Create]] · [[Studio Script Sync]] · [[Writing a Studio Plugin]] · [[Studio and Tooling]]
