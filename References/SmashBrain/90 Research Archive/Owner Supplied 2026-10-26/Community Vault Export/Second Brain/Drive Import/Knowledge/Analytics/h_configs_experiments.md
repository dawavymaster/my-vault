> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-analytics
source: "Google Drive folder 'aihivemind' (brain/analytics), imported 2026-10-23, scrubbed"
---
# Experience Configs and A/B Experiments
Skills: [[skill_analytics]] (+ [[skill_scripting_luau]], [[skill_game_design]])
Source: `roblox-docs/analytics/configs/*`
- Configs = live key/value settings (String, Number, JSON) changed without republishing; read in code via ConfigService. Example key: dynamicBossHealth = 100.
- Edit in Creator Hub or Studio Experience Configs widget; changes are Staged then Published (now or rolled out over 15 min). History tab shows diffs.
- Targeting: conditional values by rules (active payer status Top 15%, first played 0-30 days ago, platform) - e.g. isActivePayerInFirst30Days.
- Experiments: create, pick config keys, Control vs Treatment variants (split 50/50), optional targeting (engagement level), schedule.
- Results show goal metrics (ARPU, playtime, conversion, D1/D7) with confidence intervals; only intervals not crossing 0 are significant.
- MDE warning: tiny audience (200 users -> >100% MDE) means results won't be reliable; run longer or bigger.
- Health checks: SRM banner (variant enrollment not matching planned split) = bug, stop and investigate; auto-notification if a variant critically harms playtime.
- HSP: test monster speed, battery drain rate, or night length via configs instead of republishing.
Related: [[h_analytics_dashboards_metrics]] · [[h_virtual_economy_balancing]]
Used in: [[lesson_group_scripted_models]] · [[lesson_upgrade_scripted_models]]
Linked from: [[h_perf_crash_monitoring]] · [[j_analytics_event_api_limits]]
