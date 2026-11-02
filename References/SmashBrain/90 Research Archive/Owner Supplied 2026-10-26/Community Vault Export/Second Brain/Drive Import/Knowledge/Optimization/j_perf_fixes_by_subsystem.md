> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-optimization
source: "Google Drive folder 'aihivemind' (brain/optimization), imported 2026-10-23, scrubbed"
---
# Performance Fixes by Subsystem (official checklist)
Skills: [[skill_optimization]] (+ [[skill_scripting_luau]] [[skill_npcs_ai]] [[skill_physics]])
Source: `creator-docs/content/en-us/performance-optimization/{improve,design}.md`
- Scripts: no heavy work on Heartbeat/PreRender/PreSimulation each frame; spread big jobs with task.wait(); --!native for hot server math.
- Memory leaks: connections are never GC'd while connected - Disconnect, Destroy the instance, or destroy the script; remove table entries for left players; enable Workspace.PlayerCharacterDestroyBehavior.
- Physics: anchor static parts; Adaptive stepping; fewer constraints and self-collisions; CollisionFidelity Box for small anchored parts, Hull for medium, custom box colliders for huge meshes; CanCollide/CanTouch/CanQuery false when unused.
- Humanoid NPCs: disable unused states (SetStateEnabled), AnimationController for static NPCs, own mover for moving ones, pool instead of respawn, spawn only near players, play NPC animations on client.
- Avatars: animate via Motor6D.Transform, not C0/C1; attach props outside the character model; avoid runtime resize (rebuilds FastCluster).
- Network: do not replicate per frame or per raw input; send only needed fields; client-side VFX, viewmodels and tweens (server TweenService replicates every step).
- Load time: StreamingEnabled; keep ReplicatedStorage and ReplicatedFirst lean (move big assets to ServerStorage, clone in when needed); PreloadAsync only loading-screen images, menu icons, spawn-area assets.
Related: [[g_perf_case_study_patterns]] · [[g_microprofiler_workflow]] · [[g_streaming_slim_lod]]
