> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-studio-workflow
source: "Google Drive folder 'aihivemind' (brain/studio_workflow), imported 2026-10-23, scrubbed"
---
# CI/CD + Tests via Open Cloud
Skills: [[skill_studio_workflow]] (+ [[skill_bug_fixing]])
Source: `Roblox/place-ci-cd-demo (README, scripts/, tasks/runTests.luau); Roblox/jest-roblox (README, docs/UpgradingToJest3.md); Roblox/luau/README.md`
- Pipeline: Selene lint -> StyLua format check -> build rbxl with Rojo -> upload to a TEST place -> run Luau tests in cloud -> on `production` branch `rojo upload` to live place.
- Use a separate test place. API key needs `universe.places:write` + `universe.place.luau-execution-session:write`; keep it as a CI secret.
- Upload: POST place file to `.../universes/{u}/places/{p}/versions?versionType=Saved` (Published for live).
- Run tests: POST script to `cloud/v2/universes/{u}/places/{p}/versions/{v}/luau-execution-session-tasks`, poll until state != PROCESSING, then read `/logs`.
- Limit: ~2 concurrent execution tasks per universe -> use a CI concurrency group.
- Test task can be tiny: require a module that runs `assert`s; an error = failed job.
- Jest Roblox: `.spec.luau` files, `describe/it/expect(x).toBe(y)`; needs `jest.config.luau` (`testMatch={"**/*.spec"}`) or it errors; entry `Jest.runCLI(root, opts, {root}):awaitStatus()`, fail if numFailedTests > 0.
- Jest needs LoadModule enabled when run outside normal Studio flows.
- `luau-analyze` CLI = type check/lint offline; `--!strict` at top of files.
- Design pure logic modules (no Instances) so they test fast anywhere.
Related: [[k_rojo_wally_project_setup]] · [[lesson_open_cloud_upload]] · [[g_studio_playtest_emulation]]
