> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-optimization
source: "Google Drive folder 'aihivemind' (brain/optimization), imported 2026-10-23, scrubbed"
---
# Buffers, Custom Replication and Actors
Skills: [[skill_optimization]] (+ [[skill_player_movement]], [[skill_scripting_luau]])
Source: `00826/cc` cc/replication.luau, README; `mustafakhafaji/mineblox` Chunks/ChunksManager.luau, TerrainShapeGenerator.luau
- cc = Humanoid-less character controller. Each character state packs into a 13-byte `buffer`: pos XYZ as i24 (3 bytes each, scaled by `precision`), rot X/Y 1 byte each, then 16-bit field (input x 6b, up/down 2b, input z 6b, state 2b: idle/walk/fall/fly).
- Sent via UnreliableRemoteEvent; keep each send under ~1000 bytes; batch many players into one "big buffer" with timestamps.
- i24 range limit: position overflows past ~precision * 2^23 studs; keep maps near origin or raise precision.
- Divide once on write (once per frame), multiply on read (done for every character): put the cheap op on the hot path.
- Frame-rate-independent smoothing: `alpha = 1 - base^dt` (base tiny, e.g. 1e-10), then `lerp(current, target, alpha)`.
- Custom controller replaces default PlayerModule: put an empty `PlayerModule` ModuleScript + `PlayerScriptsLoader` in StarterPlayerScripts to disable Roblox's.
- Mineblox: `--!native` on heavy math modules; pre-create N Actors (clamped 2..24, half terrain, half biome) each with a cloned loader script; render/unrender at most K chunks per update to avoid hitches.
- Lesson for HSP: do not build custom replication unless you need 30+ NPCs; but the per-update cap and Actor pool apply to spawning trees/fog props at night start.
Related: [[g_streaming_slim_lod]] · [[g_character_controller_abilities]] · [[l_procedural_tile_maps]] · [[g_perf_case_study_patterns]]
