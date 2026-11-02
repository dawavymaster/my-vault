> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-scripting-luau
source: "Google Drive folder 'aihivemind' (brain/scripting_luau), imported 2026-10-23, scrubbed"
---
# task Library, Parallel Luau Actors, Transparent Batching
Skills: [[skill_scripting_luau]] (+ [[skill_optimization]] [[skill_npcs_ai]])
Source: `creator-docs/content/en-us/scripting/{scheduler,multithreading,transparent-batching,module,capabilities}.md`
- Replace legacy: wait->task.wait, spawn->task.defer, delay->task.delay. task.spawn runs now; task.defer runs at end of current resumption point.
- Parallel: put scripts under separate Actor instances; code still serial until task.desynchronize() or Signal:ConnectParallel; call task.synchronize() before writing instances.
- Scripts in the SAME actor run serially; split by logic unit (one actor per NPC / per player validator), more actors balance cores better.
- require() is not allowed in a parallel phase: require at top in serial. API members without a thread-safety tag are Unsafe.
- Cross-actor: Actor:SendMessage(topic, data) + BindToMessage/BindToMessageParallel; SharedTable for big shared state.
- Pattern: Heartbeat:ConnectParallel(compute raycasts/pathing) -> task.synchronize() -> apply results.
- Transparent batching: fire many GetProductInfoAsync / UserOwnsGamePassAsync / GetItemDetailsAsync / GetBundleDetailsAsync concurrently (task.spawn each) and the engine merges them into 1-2 HTTP calls; sequential loops do not batch.
- ModuleScript runs once per environment and returns the same table to every require; circular requires error "required recursively".
- Script capabilities (beta): Workspace.SandboxedInstanceMode = Experimental, then Sandboxed + Capabilities on a Folder/Model to limit what third-party code can do.
Related: [[j_remote_events_delivery_rules]] · [[j_luau_language_gotchas]] · [[g_microprofiler_workflow]]
