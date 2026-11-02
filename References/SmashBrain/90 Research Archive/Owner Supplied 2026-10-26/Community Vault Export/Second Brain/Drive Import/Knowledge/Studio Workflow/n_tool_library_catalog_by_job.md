> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# Tool and Library Catalog by Job
Skills: [[skill_studio_workflow]] (+ [[skill_scripting_luau]] [[skill_ui_gui]] [[skill_building_parts]])
Source: `elevenpassin/awesome-roblox`, `JodeRBX/awesome-roblox`, `Wingsky6/awesome-roblox`, `TabooHarmony/roblox-brain/skills/tools/roblox-tooling`
- Files as truth: Rojo (sync files to Studio); `rojo syncback` pulls saved place edits, not live two-way; dry-run first. Studio Script Sync conflicts = pick Keep Studio or Keep Disk.
- Toolchain pins: Rokit (new projects; Aftman archived, Foreman old). Packages: Wally (or pesde). Lint Selene, format StyLua (check-mode in CI, never silent rewrite). Editor: luau-lsp + Rojo sourcemap. Standalone Luau scripts: Lune.
- Tests: Jest-Roblox / lest for new work; TestEZ archived (keep only where already used). Admin/debug console: Cmdr.
- Frameworks: Knit (services/controllers), Nevermore (big module library). Old: Aero, Freya, Valkyrie (skip for new code).
- UI: React-Lua (successor of Roact), Fusion (reactive state), Rodux (store). Topbar buttons: TopbarPlus. Region enter/leave: ZonePlus.
- Async/cleanup: Promise (evaera), Signal, Maid / Janitor / Trove for connection cleanup.
- Data: ProfileStore (session-locked profiles); prefer over hand-rolled DataStore wrappers.
- Typed alt: roblox-ts (TypeScript to Luau) if team knows TS.
- Building plugins: F3X Building Tools, Stravant suite (ResizeAlign, GapFill & Extrude, Model Reflect, Edge Align, Material Flip), Archimedes (arcs/curves), Brick Cutter, CSG/Bezier path tools, Fence and Tree generators, Model Resize.
- Studio helpers: Tag Editor (now built-in Tags in Properties), Load Character, RigEdit (rig joints), Cutscene Editor, Light Editor.
- Plugin/MCP script writes: use `ScriptEditorService:UpdateSourceAsync` (raw `.Source` can clobber open editor) and one ChangeHistoryService recording per change.
- Learning: Creator Hub docs, DevForum, EgoMoose (CFrame/math), Quenty blog, Open Source Levels (Roblox sample places), Lua style guide (Roblox).
Related: [[g_developer_modules_setup]] · [[g_collab_drafts_packages]] · [[g_explorer_properties_tricks]] · [[n_release_gate_checklist]]
