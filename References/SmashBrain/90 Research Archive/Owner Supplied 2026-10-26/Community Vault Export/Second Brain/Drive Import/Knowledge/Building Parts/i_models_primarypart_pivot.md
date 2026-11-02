> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# Models: PrimaryPart, Moving and Sharing
Skills: [[skill_building_parts]] (+ [[skill_studio_workflow]], [[skill_scripting_luau]])
Source: `creator-docs/content/en-us/parts/models.md`
- Group = Ctrl/Cmd+G, Ungroup = Ctrl/Cmd+U.
- Set `PrimaryPart` on welded/jointed models; without it, transforms use bounding-box center.
- Script moves: `model:PivotTo(cf)` (best, moves all descendants), `model:MoveTo(pos)` (moves PrimaryPart, avoids overlaps by stacking up), `model:TranslateBy(v3)` (keeps rotation).
- Hover outlines models; click again on a selected model to cycle to inner child parts.
- Model with a Humanoid + part named `Head` shows name/health bar automatically.
- Parts below `Workspace.FallenPartsDestroyHeight` are destroyed; model goes when its last part does.
- Streaming: set `ModelStreamingMode` / LOD so far models show as SLIM or imposter, not pop out.
- Gotcha: restricted assets you lack permission for are invisible/silent at runtime.
- Publish: right-click > Save to Roblox, Content Type = Development Item, Category = Model.
- Creator Store selling: < 15,000 dependencies, each mesh <= 20,000 tris, audio must be on the Store before you child it.
Related: [[e_cframe_positioning_patterns]] · [[lesson_folders_vs_models]] · [[g_streaming_slim_lod]] · [[i_procedural_models]]
