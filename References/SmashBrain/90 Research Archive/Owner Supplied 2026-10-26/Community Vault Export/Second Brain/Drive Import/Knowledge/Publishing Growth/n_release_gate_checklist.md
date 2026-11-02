> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-publishing-growth
source: "Google Drive folder 'aihivemind' (brain/publishing_growth), imported 2026-10-23, scrubbed"
---
# Release Gate Checklist
Skills: [[skill_publishing_growth]] (+ [[skill_studio_workflow]] [[skill_bug_fixing]])
Source: `TabooHarmony/roblox-brain/skills/tools/roblox-publish-checklist/SKILL.md`
- Before publish, list what changed: places, scripts, assets, data schema, products, devices, rollback plan.
- Hard blockers (any fail = not ready): data load/save/migration/shutdown; remote validation and spam; purchase grants idempotent; cloud keys/webhooks.
- Run one happy path plus failure, retry, leave/rejoin and rapid-click cases for each change.
- Test every input (KB/mouse, touch, gamepad) and a small phone viewport; watch errors, memory, network, streaming.
- Accessibility: touch target size, contrast, not color-only states, reduced motion, long localized text.
- Every pass needs evidence (log, screenshot, profiler); "looks fine" is not evidence.
- After publishing, confirm the new version is actually running (new servers / migrate to latest update).
Related: [[h_publishing_flow_reach]] · [[g_studio_playtest_emulation]] · [[lesson_screenshot_check]]
Linked from: [[n_tool_library_catalog_by_job]]
