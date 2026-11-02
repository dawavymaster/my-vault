> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Part Count Performance

Every part costs memory, physics, rendering and replication. Big maps lag on phones mostly because of too many unique objects, not because of any one part.

- **Anchor static stuff:** anchored parts are much cheaper for physics.
- **Turn off what's unused:** `CanCollide`, `CanTouch`, `CanQuery`, `CastShadow` on small decoration.
- **Merge:** replace dozens of small parts with one [[MeshParts|MeshPart]]; reuse the same mesh + material so it instances.
- **Stream:** StreamingEnabled loads only nearby parts on each client.
- **Effects:** cap ParticleEmitter rates, shadow-casting lights and transparent overlapping parts (overdraw).
- **Measure:** Studio's Stats (Ctrl+Shift+F2 / Render stats), Developer Console memory tab, and the [[MicroProfiler]].
- **Rough guide:** tens of thousands of parts can be fine on PC but struggle on low-end phones; test on a real device.

## Links
[[Building and Physics]] · [[CanCollide CanTouch and CanQuery]] · [[RenderFidelity and CollisionFidelity]] · [[MeshParts]] · [[ParticleEmitters]] · [[Anchored Property]] · [[MicroProfiler]] · StreamingEnabled · [[Roblox Wiki]]
