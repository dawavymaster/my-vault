---
title: "Open Cloud Luau Execution recipe"
tags: [tools, open-cloud, luau-execution, testing, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Open Cloud Luau Execution recipe

## Purpose
Run a Luau script headlessly against a specific version of a Roblox place, with no Studio window, and get back return values and logs. This is the basis for CI tests and for read-only audits of a published test place. Track C judged it adopt-candidate. This note is the exact procedure.

## Mechanism
- A **task** runs a script inside a freshly loaded copy of a place version.
- **No physics, and no server or local scripts run automatically.** The script can `require` modules and call engine APIs, including cloud ones such as DataStores.
- **DataModel changes are local to the task and discarded**, unless the script calls `AssetService:SavePlaceAsync`, which overwrites the place (where enabled). **Never do that in SMASH tasks.**
- **Limits:**
  - script up to 4 MB;
  - runtime up to 5 minutes (the `timeout` field defaults to 5 minutes);
  - return values JSON-serialised, up to 4 MB;
  - logs from `print` retained up to 450 KB;
  - 10 concurrent tasks per place (the feature page). The 2024 CI demo said 2 per universe; follow the current page.
- **Binary input:**
  - `POST .../luau-execution-session-task-binary-inputs` with a `size` returns an `uploadUri`;
  - PUT the object there (up to 100 MiB; valid 15 minutes);
  - pass its `path` as `binaryInput`;
  - inside the script it arrives as `({...})[1].BinaryInput`, a buffer.
- **Binary output:** set `enableBinaryOutput` and return `{BinaryOutput = buf}`.
- **States:** QUEUED, PROCESSING, COMPLETE, FAILED, CANCELLED.

## Recipe
1. **Publish the candidate to a TEST place first** ([34](34%20Place%20publishing%20API%20-%20test%20place%20only.md)), or target an existing version with the `versions/{v}/` path. Never the production place.
2. **Create:**
   ```http
   POST https://apis.roblox.com/cloud/v2/universes/{u}/places/{p}/luau-execution-session-tasks
   x-api-key: <from env>
   Content-Type: application/json

   {"script": "local Combo = require(game.ReplicatedStorage.Shared.Combo)\nassert(Combo.next(4, 0.1) == 1)\nreturn {ok = true}"}
   ```
   The response is a task with a `path`.
3. **Poll** `GET https://apis.roblox.com/cloud/v2/{path}` until the state is COMPLETE, FAILED or CANCELLED. **Keep polling through QUEUED.** The demo's polling loop only waits while the state is PROCESSING, so it would stop early on a queued task.
4. **Read the results:** `output.results` (an array of returned values), or `error` on FAILED.
5. **Logs:** `GET .../{path}/logs` gives `luauExecutionSessionTaskLogs[0].messages`.

The stdlib Python client in [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md) implements this as `luau_task(universe, place, script)`. It was tested against a local mock: it handled a 429 retry, kept polling through QUEUED and PROCESSING to COMPLETE, and read the logs.

## Applying it to SMASH
- **Good uses:**
  - pure-module tests (combo windows, damage tables, cooldown maths, skin catalog integrity such as unique ids, valid rarities and prices);
  - script-size audits of a published **test** copy;
  - QAUlt-style headless cutscene director checks that don't need physics.
- **Bad uses:**
  - anything visual;
  - physics or hitbox behaviour;
  - anything writing to production DataStores.

  A task can call DataStore APIs against **live data**. Keep test tasks in a separate universe with separate data.
- **Batch tests into one task.** Creation is limited to 5 per minute per owner.

## Failure checklist
- Targeting the production place id.
- `SavePlaceAsync` in a task script.
- Treating QUEUED as finished.
- One task per test, which hits the 5 per minute limit.
- Expecting server scripts to have run (they don't run automatically).
- Logging more than 450 KB, so logs truncate.
- Return values that can't be serialised (Instances): return plain tables.

## Sources
- [Luau Execution feature page](https://create.roblox.com/docs/cloud/reference/features/luau-execution): `.md` read 2026-10-25 (last_updated 2026-10-23). Covers the 5-minute and 10-concurrent limits, SavePlaceAsync, SerializationService and the endpoints.
- The `LuauExecutionSessionTask` and `LuauExecutionSessionTaskBinaryInput` schemas in the OpenAPI file: limits, states and the binary IO examples.
- [Roblox/place-ci-cd-demo](https://github.com/Roblox/place-ci-cd-demo) `scripts/python/luau_execution_task.py`: read in full, including the PROCESSING-only poll loop.

## Evidence limits
No real task was created (no key). The mock test proves only the client's control flow.

## Next exercise
With a test universe and key from the owner, run a task returning `{1+1}` and record the latency from create to COMPLETE and the log retrieval.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [41 CI job](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md) · [C05](../Tools%20Plugins%20Integrations/05%20Open%20Cloud%20Luau%20Execution%20as%20the%20CI%20test%20runner.md)
