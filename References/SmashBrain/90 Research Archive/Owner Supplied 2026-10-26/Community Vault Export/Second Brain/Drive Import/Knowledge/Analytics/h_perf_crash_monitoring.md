> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-analytics
source: "Google Drive folder 'aihivemind' (brain/analytics), imported 2026-10-23, scrubbed"
---
# Performance, Crash and Error Monitoring Dashboards
Skills: [[skill_analytics]] (+ [[skill_optimization]], [[skill_bug_fixing]])
Source: `roblox-docs/analytics/performance/*`, `analytics/crashes/*`, `analytics/error-report/*`
- Performance dashboard: client/server tabs; server CPU time by category (physics, animation, scripts, networking), server memory, frame rate, client API calls in first 60s after join.
- Filter by place version to compare before/after an update; Roblox engine updates are marked on charts.
- Crash charts split by cause (out of memory, timeouts); client crash rate % per platform.
- Server out-of-memory snapshots: open one to see a memory treemap of the biggest classes (e.g. ParticleEmitter bloat) - find what leaks.
- Investigate spike: zoom a crash spike, check which version/time matches, then fix and confirm the line drops.
- Error report: groups script errors/warnings with count and first/last seen; create rules with a regex (e.g. "Failed to load sound:.*") to Ignore or Group noise.
- Microprofiler (Ctrl+F6) for per-frame detail; dashboards for fleet-wide trends.
Related: [[h_analytics_dashboards_metrics]] · [[h_configs_experiments]]
Used in: [[lesson_group_scripted_models]] · [[lesson_wall_backing_and_live_edits]]
