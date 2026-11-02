> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Roblox API Dump and Client Tracker
Skills: [[skill_roblox_api]] (+ [[skill_studio_workflow]] · [[skill_scripting_luau]])
Source: `MaximumADHD/Roblox-Client-Tracker (README.md, API-Dump.txt)`
- Unofficial datamined repo: every Studio build is diffed. Files: API-Dump.json/.txt, Full-API-Dump.json (with defaults), LuauTypes.d.luau, FVariables.txt (fast flags), ReflectionMetadata.xml, shaders, textures, built-in plugin sources, version-history.json.
- Use it to check if a class/property/method exists, its type, and tags, before writing code; diff history shows when APIs changed or got deprecated.
- Snapshot (2026): ~947 classes, ~652 enums, ~1000 deprecated members, 575 NotCreatable classes.
- Tags: `[Deprecated]` avoid; `[NotCreatable]` no Instance.new; `[NotReplicated]` server/client values differ; `[ReadOnly]`; `[Yields]` blocks; `[Hidden]`/`[NotScriptable]`; `{RobloxScript}` / `{RobloxEngine}` = you can NOT call it (e.g. `IKControl:Solve`).
- Text format: `Class X : Parent [tags]` then tab-indented `Property/Function/Event X.Name: type`. grep `^Class IKControl` -A40 to read a class fast.
- Handy facts found: IKControlType = Transform/Position/Rotation/LookAt; VehicleSeat has ThrottleFloat, SteerFloat, MaxSpeed, Torque, TurnSpeed, HeadsUpDisplay; Bone inherits Attachment; EditableMesh is NotCreatable (use AssetService).
- Prefer official creator docs for behavior; tracker is for exact signatures and new/unreleased APIs (fast flags may gate them).
Related: [[g_engine_api_visual_refs]] · [[m_ik_solvers_ikcontrol]] · [[m_studio_plugin_building]]
