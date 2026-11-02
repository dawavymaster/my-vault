> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Performance Dashboard

Creator Hub's Monitoring > Performance page shows how your live servers and clients run: frame rate, memory, crash rate, server heartbeat and load times, split by device.

- **Key charts**:
  - Client FPS and memory by device (low-end phones matter most).
  - Client crash rate.
  - Server CPU / heartbeat and server memory.
  - Join or load time.
- **Why growth cares**: crashes and lag lower [[Session Length and Playtime]] and [[Retention Metrics]], which lowers discovery ([[Discovery Algorithm]]).
- **Workflow**: watch after every update; if memory climbs over a server's life, look for leaks (connections not disconnected). Reproduce with [[MicroProfiler]] and the Developer Console ([[Error Report and Developer Console Logs]]).
- **Fixes**: StreamingEnabled, fewer parts, smaller textures, fewer per-frame loops on RunService.
- **Gotchas**: averages hide the worst devices; filter by platform. Data updates with a delay.

## Links
[[Analytics and Growth]] | [[Error Report and Developer Console Logs]] | [[Experience Launch Checklist]] | [[Creator Hub Analytics Overview]] | StreamingEnabled | [[Roblox Wiki]]
