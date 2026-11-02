> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Script Profiler

The Script Profiler samples running Luau code and shows which functions use the most CPU time, on the client or the server.

- **Open**: View tab > Script Profiler in Studio, or the Scripts/ScriptProfiler tab of the [[Developer Console (F9)]] in a live game.
- **Use**: pick Client or Server, set sampling frequency (higher = more detail, more overhead), Start, play for a while, Stop.
- **Views**: Call Tree (who called what) and Function list (total time per function). Sort by total or self time.
- **Export**: save a profile to JSON to share or compare before/after.
- **Gotchas**:
  - Anonymous functions show as `<anonymous>` plus line; name important functions so the profile is readable.
  - It measures Luau time only. Physics, rendering and networking show in the [[MicroProfiler]].
  - Short spikes may be missed by sampling; profile long enough.
- **Typical wins it finds**: per-frame `FindFirstChild` loops, table allocation in `Heartbeat`, unnecessary `GetDescendants()` calls.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[MicroProfiler]] | [[Memory Usage Tools and Luau Heap]] | [[Developer Console (F9)]] | RunService | [[Luau]]
