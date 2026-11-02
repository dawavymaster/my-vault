> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# MicroProfiler

The MicroProfiler is a frame-by-frame timing tool that shows how long each engine task and script takes per frame. It is the main way to find what causes lag spikes.

- **Open**: Ctrl+Alt+F6 in the client (Ctrl+F6 in Studio), or from the [[Developer Console (F9)]]. A bar graph of frame times appears at the top.
- **Pause**: Ctrl+P (in the profiler) freezes so you can inspect a spike; switch to Detailed mode to see labelled bars per thread.
- **Common labels**: `Heartbeat`, `Stepped`, `RenderStepped`, `physicsStepped`, `Render`, `$Script`. Wide bars = slow.
- **Custom labels**: wrap your own code so it shows up by name:

```lua
debug.profilebegin("PetFollow")
updatePets(dt)
debug.profileend()
```
- **Dumps**: save an HTML dump (Dump button or from the web profiler) to share and inspect in a browser. Server profiles can be grabbed from the Dev Console.
- **Targets**: 60 FPS means about 16.7 ms per frame for everything.
- **Gotchas**: Studio adds its own overhead; profile on a real device or live server. Find *which* script with the [[Script Profiler]] first if `$Script` is wide.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Script Profiler]] | [[Memory Usage Tools and Luau Heap]] | [[Developer Console (F9)]] | RunService | StreamingEnabled
