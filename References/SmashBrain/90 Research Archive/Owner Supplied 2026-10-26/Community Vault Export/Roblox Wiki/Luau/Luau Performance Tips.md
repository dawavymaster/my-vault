> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Performance Tips

Most Roblox lag comes from engine work (physics, rendering, replication), but Luau code still matters in hot paths; measure first, then optimize.

- **Measure:** [[MicroProfiler]] with `debug.profilebegin("Label")`/`debug.profileend()`, or `os.clock()` deltas.
- **Locals over globals:** cache services and library functions in locals at the top.
- **Preallocate:** `table.create(n)` for arrays of known size; reuse tables with `table.clear`.
- **Avoid allocations per frame:** no new tables/closures/strings inside RunService Heartbeat loops when avoidable.
- **Lookups not searches:** dictionaries instead of `table.find` on big arrays.
- **String building:** `table.concat`, not `..` in loops.
- **Cache Instance access:** read `part.Position` once into a local; property reads cross into the engine.
- **Event-driven over polling:** use signals instead of `while task.wait() do` checks.
- **Native code:** `--!native` for math-heavy modules ([[Luau Native Code Generation]]).
- **Batch work** across frames with `task.wait()` to avoid spikes.
- **Disconnect** unused connections ([[RBXScriptSignal Connections]]) to prevent leaks.

```lua
local positions = table.create(#parts)
for i, p in parts do
    positions[i] = p.Position
end
```

## Links
[[Luau Language]] - [[Luau Native Code Generation]] - [[Luau table Library]] - [[RBXScriptSignal Connections]] - [[MicroProfiler]] - RunService - StreamingEnabled - [[Roblox Wiki]]
