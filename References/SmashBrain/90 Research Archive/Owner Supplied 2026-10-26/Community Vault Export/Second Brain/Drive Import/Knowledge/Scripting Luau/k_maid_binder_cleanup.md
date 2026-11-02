> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# Cleanup + Tag-Bound Classes (Maid, Binder, Scopes)
Skills: [[skill_scripting_luau]] (+ [[skill_optimization]])
Source: `Quenty/NevermoreEngine/docs/architecture/patterns.md, src/maid, src/binder; dphfox/Fusion/docs/tutorials/fundamentals/scopes.md`
- Maid = list of things to clean: connections, Instances, functions, threads, objects with Destroy. `maid:GiveTask(x)` then `maid:DoCleaning()` once. Stops connection leaks.
- Named slot trick: `maid._char = newModel` auto-destroys the old value. Great for "current character/target" state.
- `GiveTask` returns an id; `Add` returns the task itself (handy inline: `local p = maid:Add(Instance.new("Part"))`).
- BaseObject: base class giving every object `self._maid` + `self._obj`; `:Destroy()` cleans all.
- Binder = class per CollectionService tag. Tag a part "Lantern" -> `Lantern.new(part)` runs; untag/destroy -> its Destroy runs. Ideal for doors, kill zones, NPC spawners, flicker lights (HSP).
- Own mini Binder: `CollectionService:GetInstanceAddedSignal(tag)` -> create; `GetInstanceRemovedSignal` -> destroy; also loop `GetTagged` at start.
- Fusion scopes are the same idea: an array of cleanup items; `doCleanup(scope)` destroys in reverse creation order.
- Rx/Brio gotcha: a stream that "never emits" is not the same as one emitting nil; UI waiting on a missing child shows stale values. Always handle the empty case.
- Rule: whoever creates a connection owns its cleanup; tie it to the object's lifetime, not to the script.
Related: [[k_service_lifecycle_patterns]] · [[k_library_picker_map]] · [[g_perf_case_study_patterns]] · [[lesson_group_scripted_models]]
Linked from: [[k_pathfinding_follow_wrapper]] · [[k_reactive_ui_fusion_react]]
