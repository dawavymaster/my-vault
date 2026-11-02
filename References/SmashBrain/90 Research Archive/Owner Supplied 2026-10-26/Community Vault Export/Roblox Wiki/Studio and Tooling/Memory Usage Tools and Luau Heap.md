> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Memory Usage Tools and Luau Heap

Roblox gives you three ways to track memory: the Memory tab of the Developer Console, the Luau Heap snapshot tool, and the `Stats` service from code.

- **Dev Console > Memory**: totals by category (CoreMemory, PlaceMemory: Instances, Luau heap, Physics, Sounds, Graphics textures/meshes). Watch for numbers that grow forever.
- **Luau Heap tool** (Dev Console > LuauHeap tab): take a snapshot, play, take another, compare. Shows which tables, functions and scripts hold memory.
- **From code**:

```lua
local Stats = game:GetService("Stats")
print(Stats:GetTotalMemoryUsageMb())
```
- **Common leaks**: connections never disconnected, tables keyed by Player never cleared on leave, cloned instances never destroyed, caches that only grow.
- **Gotchas**:
  - Mobile devices crash much earlier than PCs; keep client memory low.
  - Server memory climbing over hours often means a per-player table leak.
  - Studio numbers include the editor itself.
- Pair with StreamingEnabled to cut client instance memory.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Developer Console (F9)]] | [[MicroProfiler]] | [[Script Profiler]] | StreamingEnabled | [[Players Service]]
