> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Cmdr Admin/Debug Console
Skills: [[skill_studio_workflow]] (+ [[skill_bug_fixing]], [[skill_scripting_luau]])
Source: `evaera/Cmdr/docs/03-setup.md, 04-commands.md, 06-permissions.md, 53-security.md`
- Server: `Cmdr.Registry:RegisterDefaultCommands()` + `RegisterCommandsIn(folder)` + `RegisterHooksIn(folder)`. Client: `require(ReplicatedStorage:WaitForChild("CmdrClient"))`, `SetActivationKeys({Enum.KeyCode.F2})`.
- Command = definition module (Name, Aliases, Group, Args with Type) + `<Name>Server` module returning `function(context, ...args)`; server module never reaches clients.
- Args arrive already type-checked (players, player, number, vector3, duration...). Add your own types for item ids, zones.
- `Data` function runs on client first (e.g. mouse hit position) -> `context:GetData()` on server.
- `ClientRun` for local-only commands (toggle fps, debug draw); must return a string if no server module.
- SECURITY: commands are blocked in live games until a SERVER BeforeRun hook exists. Hook returns error string to deny.
- Permission pattern: deny by default; allow public groups (DefaultUtil, Help); allow creator/allowlisted UserIds; admin groups need group rank (pcall the group API).
- Client hooks are only UX; exploiters skip them. Command definitions in ReplicatedStorage are readable by anyone.
- Don't edit Cmdr source or put commands in its BuiltInCommands folder.
- HSP QA: commands like `setnight`, `spawnmonster`, `givecoins` in Group "Admin" for fast testing.
Related: [[k_library_picker_map]] · [[g_script_debugger_tools]] · [[e_text_chat_bubbles_commands]]
