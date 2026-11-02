> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Studio Playtest Modes and Device Emulation
Skills: [[skill_studio_workflow]] (+ [[skill_bug_fixing]])
Source: `roblox-docs/studio/general` (Mezzanine-*, Device-Emulator-*, Controller-Emulator-*, Party-Simulator, Output-Window-*)
- Test toolbar (top "mezzanine") has a mode dropdown: Test (play as you), Run (server only, no character), Team Test (live collaborators), Server + Clients (pick player count).
- Pause / Step Forward freeze physics+scripts for frame-by-frame checks; red square stops and returns to edit.
- During a test, the Client/Server toggle switches the viewport and Explorer between views: server sees ServerScriptService/ServerStorage, client sees PlayerGui/PlayerScripts. Use it to check what really replicated.
- Output window tags each line Server or Client (blue/green bars). Filter by source/level to find the side that errors.
- Device Emulator: pick phone/tablet/console, size, orientation; "Actual resolution" vs "Physical size". Add custom devices in Device Manager.
- Controller Emulator maps gamepad, Quest VR and TV remote to keys; touch simulation draws a fake thumbstick for mobile tests.
- Network Simulator adds latency/jitter/packet loss per direction (client->server, server->client): test remotes under lag.
- Party Simulator groups fake players into parties to test spawn-with-friends / social features.
- Command Bar runs Luau in edit mode (bulk renames, property fixes); History button reuses old commands.
- HSP: always test horror lighting + UI on phone emulator; small dark screens hide clues.
Related: roblox_studio_setup (not imported) · [[lesson_screenshot_check]] · [[g_script_debugger_tools]]
Used in: [[lesson_group_scripted_models]] · [[lesson_wall_backing_and_live_edits]]
Linked from: [[g_input_action_system]] · [[k_ci_cd_open_cloud_tests]] · [[n_release_gate_checklist]]
