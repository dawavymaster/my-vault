> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Performance Check 2026-10-10 (v2)

Egg VS Egg, after today's changes (v2 egg meshes up to 4.6k tris, 10 flyer meshes, 33 new powers with board visuals, lobby rebuild).
Measured in a Studio play session with the **iphone_14** device emulator (viewport 750x390). Numbers come from `Stats.RenderBreakdown`, `FrameRateManager` and `PerformanceStats.Memory`. Fights were driven by a throwaway server loop running real EggSim matches on the real boards, sending snapshots and events through the real remotes with the server's own size routing (JSON over 450 chars goes reliable).

Notes on reading the numbers:
- Studio runs on a PC. Frame ms shows the client's own work, not phone GPU time. Use draw calls and tris for phone budgets.
- The "before" session was vsync-capped at 16.7 ms and the "after" session was uncapped (about 4.2 ms), so compare **renderCPU**, not frame ms.
- Bytes are JSON chars. Lessons Learned puts the real remote size at up to about 1.5x that.

## Results

| Check | Before | After | Budget / verdict |
|---|---|---|---|
| **Lobby** (spawn view) tris | 151k opaque + 188k terrain = ~340k | 151k + 132k = ~283k | OK |
| Lobby draw calls (batches) | **570** (terrain 480, opaque 46, UI 18) | **294** (terrain 204, opaque 46, UI 18) | was over (water alone used 84%), now OK |
| Lobby instances | 51.2k total, 1,878 workspace, 1,066-1,071 PlayerGui, 60 MeshParts (46 Automatic fidelity, the 14 Precise are the avatar) | same | OK |
| Lobby renderCPU | 2.22 ms | 2.07 ms | OK |
| **Busiest fight** (2v2 Board11: Machine Gun + Orbit vs Cell + Zone), fighter view | 16.7 ms frame (vsync), worst 26.7, renderCPU 2.12 ms; 21k tris, 213 batches | 4.2 ms frame, worst 6.6, renderCPU 1.97 ms; 28k tris, 223 batches | OK |
| Busiest fight snapshots | 13.1 KB/s (snaps + events), 19.2 snaps/s, max snap 978 B, 85% sent reliable | 12.7 KB/s, 19.1 snaps/s, max 997 B, 82% reliable | OK (a fighter still gets 20 Hz) |
| "Unreliable Event dropped" | none | none | OK (big snaps already go over the reliable Fx route) |
| **8 fights from the plaza** (Boards 1-8, MG/Cell and Orbit/Zone pairs) bandwidth | **47.4 KB/s** (45.8 snaps + 1.6 events), 114 snaps/s | **27.2 KB/s** (25.6 + 1.6), 63 snaps/s | was over (about 70 KB/s on the wire against a ~50 KB/s phone budget), now OK, -43% |
| 8 fights render | 692 batches (terrain 468, UI 129), 130k opaque tris, renderCPU 2.41 ms | 413 batches (terrain 204, UI 124), 121k tris, renderCPU 2.45 ms | OK |
| Server sim cost | 0.011-0.033 ms per board step | 0.008-0.023 ms | OK |
| **Windows memory** (all 19 windows opened, 3 cycles) | — | Peak 74 ViewportFrames / 180 parts (Shop / Incubator). After each close: PlayerGui back to 1,071, ViewportFrames back to 3, instance count steady (51,448 -> 51,450) | **No leak.** Gui memory goes 34 -> 56 MB and then back to 41 MB on the next pass (cache/GC, not growth). renderCPU with Shop open is 2.7 ms |

## Fixes
1. **Smaller terrain sea:** 4096x4096 water became 2048x2048, centred on the lobby (`EggWorldBuilder.luau`, also applied in the saved place). The haze hides the edge: checked from the plaza and from the side looking out to sea. A 1280 sea showed its edge, so 2048 was kept.
2. **Lower snapshot rate for spectators** (`EggServer.luau` `F.viewers`, new `K.CloseDist = 30`): fighters and spectators within 30 studs get 20 Hz, within 50 studs 10 Hz, within 90 studs about 7 Hz, and further out 5 Hz (was 20 / 10 / 7). Events (damage numbers) still go out every tick. The client already renders 1.4 snapshot gaps behind, so slow boards stay smooth.

Not changed (already within budget): RenderFidelity (lobby meshes are already Automatic), viewport egg count (no leak, low cost), projectile pooling (EggBoard already pools parts with `getPart` / `freePart`).

Local check PASS, full install, selftest PASS 255, console clean, saved.
