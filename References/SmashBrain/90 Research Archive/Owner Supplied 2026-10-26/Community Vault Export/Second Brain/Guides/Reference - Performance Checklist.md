> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, roblox-dev, guide, reference]
---
# Reference - Performance Checklist

Tick these off before release. Most come from Roblox's official *Improve performance* guide. **Measure first** (MicroProfiler: Ctrl+Alt+F6; Developer Console F9 > Memory / Network). Then fix the biggest thing.

## Scripts
- [ ] No heavy work in `Heartbeat`, `PreSimulation`, `PostSimulation`, `PreRender` or `RenderStepped`. Run it less often or spread it over frames (`task.wait()` in batches).
- [ ] No polling loops where an event exists (`Changed`, `GetAttributeChangedSignal`, `ChildAdded`).
- [ ] Hot math-heavy modules: `--!native` (native code generation) and typed code.
- [ ] Connections disconnected and per-player tables cleared on `PlayerRemoving`.

## Physics
- [ ] Every static part **Anchored**.
- [ ] Small or detailed meshes: `CollisionFidelity = Box` or `Hull`; `CanCollide`/`CanTouch`/`CanQuery` off where not needed.
- [ ] Fewer constraints and assemblies. Weld decorations into one assembly.
- [ ] Workspace physics stepping set to **Adaptive**.

## Humanoids / NPCs
- [ ] Turn off unused states with `Humanoid:SetStateEnabled(state, false)` (e.g. Climbing, Swimming).
- [ ] Static or animated-only NPCs: use an **AnimationController** instead of a Humanoid.
- [ ] Play NPC animations on the client; pool NPCs; only spawn them near players.
- [ ] Animate procedural joints with `Motor6D.Transform`, not `C0`/`C1`.

## Rendering
- [ ] Reuse identical meshes (same MeshId + texture = instanced).
- [ ] Large models: `Model.LevelOfDetail` with streaming; `RenderFidelity = Automatic` or `Performance`.
- [ ] `CastShadow = false` on small/decor parts; few shadow-casting lights (`Light.Shadows`).
- [ ] Avoid stacks of transparent parts/decals (overdraw).

## Networking
- [ ] Don't fire remotes or change replicated properties **every frame**. Throttle input-driven remotes.
- [ ] Tweens and VFX run on the **client**, not with TweenService on the server.
- [ ] Use UnreliableRemoteEvent for frequent cosmetic updates.

## Memory and load time
- [ ] **StreamingEnabled** on for big maps (with ModelStreamingMode set per model).
- [ ] Textures usually at most 512x512; reuse trim sheets; tint with `SurfaceAppearance.Color` instead of uploading recoloured copies.
- [ ] Keep ReplicatedFirst/ReplicatedStorage lean (everything there downloads before play).
- [ ] Only `ContentProvider:PreloadAsync` what's needed for the first screen.

## Test on a phone
Studio's Device emulator doesn't test performance. Publish and play on a real low-end phone and watch the FPS and memory.

## Official / source docs
- https://create.roblox.com/docs/performance-optimization/improve
- https://create.roblox.com/docs/performance-optimization/identify

## Related notes
- [[Reference - Common Bugs and Fixes]]
- [[Guide - Pet Follow System]]
- [[Guide - Tweening UI]]

## Skills
- Skill - Performance
- Skill - Map Building
- Skill - Scripting (Luau)

## In my existing vault
- Performance and Optimization
- MicroProfiler
- StreamingEnabled
- Humanoid Performance
- UI Performance
- Luau Native Code Generation
- Performance Dashboard

Back to Second Brain Home
