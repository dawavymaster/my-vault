> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-bug-fixing
source: "Google Drive folder 'aihivemind' (brain/bug_fixing), imported 2026-10-23, scrubbed"
---
# Script Debugger and Editor Tools
Skills: [[skill_bug_fixing]] (+ [[skill_scripting_luau]], [[skill_studio_workflow]])
Source: `roblox-docs/studio/debugging`, `studio/script-editor`, `studio/console`
- Click gutter for a breakpoint (red dot). Right-click: Conditional (pauses only if expression true) or Logpoint (diamond, prints without pausing). Hollow = disabled.
- Breakpoints window lists all, enable/disable per context (server/client).
- Paused: Watch window shows Variables (locals, scope) and My Watches (custom expressions); Call Stack shows the chain of function calls.
- Hover a variable while paused to see table contents.
- Script editor: autocomplete for API, data model paths and your own functions; Ctrl/Cmd+click goes to declaration; Find/Replace with match case, whole word, regex.
- Script Analysis window lists errors/warnings for all scripts before you play.
- Developer Console (F9): Log, Memory, Network, Scripts, ServerStats, MicroProfiler, ScriptProfiler, LuaHeap; Client/Server dropdown.
- ScriptProfiler: Functions/Callgraph views show which functions eat CPU; export JSON. LuaHeap: snapshot memory by object, find leaking references.
- --!native scripts: Native-Code-Size-Analysis shows compiled size per function.
Related: [[g_studio_playtest_emulation]] · [[g_microprofiler_workflow]] · [[lesson_screenshot_check]]
Used in: [[lesson_roblox_blender_plugin]] · [[lesson_wall_backing_and_live_edits]] · roblox_studio_setup (not imported)
Linked from: [[k_cmdr_admin_console]] · [[l_datastore_save_gotchas]] · [[n_symptom_to_fix_table]]
