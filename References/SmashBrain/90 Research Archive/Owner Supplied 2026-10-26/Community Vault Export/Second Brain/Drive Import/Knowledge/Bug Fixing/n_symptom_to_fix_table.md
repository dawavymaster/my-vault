> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-bug-fixing
source: "Google Drive folder 'aihivemind' (brain/bug_fixing), imported 2026-10-23, scrubbed"
---
# Symptom to Fix Table
Skills: [[skill_bug_fixing]] (+ [[skill_scripting_luau]] [[skill_optimization]])
Source: `nonlooped/roblox-suite/roblox-testing/references/common-bugs-and-fixes.md`
- Script silently does nothing: wrong context (Script vs LocalScript / RunContext), handler never connected, or `WaitForChild` yielding forever. Give WaitForChild a timeout; wrap entry points in `xpcall(fn, debug.traceback)`.
- Remote does nothing: handler on wrong side, fired before handler connected, remote not replicated yet. Put remotes in ReplicatedStorage, connect early, validate arg types.
- Data not saving: called from client, value not serializable (function, metatable, cycle, inf/nan), no pcall. Test with `HttpService:JSONEncode` first.
- Lag spikes: pathfinding or UI updates every frame, many effects spawned at once. Throttle, batch, pool, then MicroProfiler.
- Physics jitter: fighting constraints, wrong network owner, anchoring parts inside an assembly. Give vehicles to driver with `SetNetworkOwner(player)`; anchor only root.
- Memory growth: Heartbeat connections never disconnected, tables holding destroyed instances. Use Maid/Janitor, `:Once()` for one-shots, clean up on `Instance.Destroying`.
- Leak hunt: snapshot baseline, repeat suspect action, return to baseline, compare Luau heap + instance count + Scene Analysis "Unparented instances".
- Replace legacy `spawn/delay/wait` with `task.spawn/task.defer/task.delay/task.wait`.
- UI gone after respawn: `ResetOnSpawn = true` on ScreenGui; set false for persistent HUD.
- `AbsoluteSize` is 0 on first frame: read it in `task.defer` or after a render step.
- Clicks fall through frames: add a blocking Frame with `Active = true` or `Modal = true`.
- Never log raw player data or keys; rate-limit prints in loops.
Related: [[g_script_debugger_tools]] · [[g_microprofiler_workflow]] · [[n_datastore_rules_gotchas]]
