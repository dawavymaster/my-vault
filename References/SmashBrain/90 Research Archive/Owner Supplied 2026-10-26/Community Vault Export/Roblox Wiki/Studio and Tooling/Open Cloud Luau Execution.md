> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Open Cloud Luau Execution

The Luau Execution API runs a Luau script inside a headless Roblox server for a given place version and returns its output. It's the official way to run [[TestEZ]] or [[Jest-Lua]] tests from CI on the real engine.

- **Endpoint**: `POST https://apis.roblox.com/cloud/v2/universes/{universeId}/places/{placeId}/luau-execution-session-tasks` (optionally `/versions/{versionId}/` in the path) with JSON `{"script": "..."}`.
- **Flow**: create task > poll the returned task path until `state` is `COMPLETE` or `FAILED` > read `output.results` and fetch logs.
- **Typical CI**: [[Open Cloud Place Publishing|upload]] a test build as a Saved version, run a script that requires your test runner, fail the job if any test failed.
- **Key scope**: "universe.place.luau-execution-session" read/write, see [[Open Cloud API Keys]].
- **Gotchas**:
  - Runs a server only: no players, no client scripts, no rendering.
  - Time limit of a few minutes per task; keep tests fast.
  - Uses real DataStores of that experience; point tests at a separate test experience.
- Older community tool `run-in-roblox` did this by driving a local Studio instead.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Open Cloud APIs]] | [[CI for Roblox Projects]] | [[TestEZ]] | [[Jest-Lua]] | [[Open Cloud Place Publishing]]
