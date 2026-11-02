---
title: "GitHub Actions Luau Execution test job"
tags: [tools, ci, github-actions, open-cloud, testing, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# GitHub Actions Luau Execution test job

## Purpose
Run SMASH's pure-module tests inside real Roblox servers from CI:
1. build a test place with Rojo;
2. publish it to a **test** place;
3. run one Luau Execution task that runs all tests;
4. fail the job on any failure.

This adapts Roblox's own demo, with its known issues fixed.

## Mechanism (Roblox demo, adapted)
The demo pipeline is: install tools, then lint, format and Luau tests in parallel, then deploy (only on pushes to `production`). The test job:
- builds `dist.rbxl` with `rojo build`;
- uploads it and runs `tasks/runTests.luau` through a Python wrapper;
- deletes the file.

It holds **one concurrency group** (`luau-execution`, `cancel-in-progress: false`), because Luau Execution once allowed 2 concurrent tasks per universe. The current docs say 10 per place, but creation is still limited to 5 per minute per owner.

Secrets: a repository secret `ROBLOX_API_KEY`, plus repository variables for the test universe and place ids.

## Job (proposal; validated as YAML only)
```yaml
  luau-tests:
    runs-on: ubuntu-latest
    needs: [luau-quality]
    if: ${{ vars.SMASH_TEST_PLACE_ID != '' }}
    concurrency:
      group: luau-execution
      cancel-in-progress: false
    steps:
      - uses: actions/checkout@v4
      - uses: CompeyDev/setup-rokit@v0.2.1
      - name: Build test place
        run: rojo build test.project.json -o dist.rbxl
      - name: Publish to TEST place and run tests
        env:
          ROBLOX_OC_KEY: ${{ secrets.SMASH_TEST_OC_KEY }}
          U: ${{ vars.SMASH_TEST_UNIVERSE_ID }}
          P: ${{ vars.SMASH_TEST_PLACE_ID }}
        run: python -I tools/ci_luau_tests.py dist.rbxl tasks/runTests.luau
```
`tools/ci_luau_tests.py` (sketch, using the tested client from [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md)):
```python
import os, sys, json, urllib.request
from oc import call, luau_task
PROD = 123183928199368
u, p = os.environ["U"], os.environ["P"]
assert int(p) != PROD, "refusing: production place"
place = open(sys.argv[1], "rb").read()
req = urllib.request.Request(f"https://apis.roblox.com/universes/v1/{u}/places/{p}/versions?versionType=Published",
    data=place, method="POST", headers={"x-api-key": os.environ["ROBLOX_OC_KEY"], "Content-Type": "application/octet-stream"})
version = json.loads(urllib.request.urlopen(req, timeout=300).read())["versionNumber"]
task, logs = luau_task(u, p, open(sys.argv[2], encoding="utf-8").read(), version=version)
print("".join(m + "\n" for m in logs["luauExecutionSessionTaskLogs"][0]["messages"]) if logs.get("luauExecutionSessionTaskLogs") else "(no logs)")
if task["state"] != "COMPLETE": print(json.dumps(task.get("error"))); sys.exit(1)
res = task["output"]["results"]
sys.exit(0 if res and res[0].get("failed", 1) == 0 else 1)
```
`tasks/runTests.luau` returns `{passed = n, failed = m}`. With Jest-Lua it returns the aggregated result ([42](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md)).

**Passing the version number** means the tests run against exactly the place just published, not "latest", which another run might replace.

## Applying it to SMASH
- `test.project.json` builds a **minimal** place: the modules under test and fixtures. It is never the full SMASH game.
- The `if:` condition keeps forks or repos without the variables from failing.
- The key is restricted to the test experience ([31](31%20Open%20Cloud%20API%20keys%20-%20scopes%20and%20hygiene.md)).

## Failure checklist
- No concurrency group, so parallel runs fight over the place.
- Running tests against "latest" instead of the published version number.
- A production id in the variables (the guard catches it).
- A key with production scopes.
- Tests that take more than 5 minutes (the task limit). Split suites by universe, not by many tasks.
- A demo-style poller that stops on QUEUED (fixed in `oc.py`).

## Sources
- [Roblox/place-ci-cd-demo](https://github.com/Roblox/place-ci-cd-demo): README, `cicd.yml`, `luau_execution_task.py`, `runTests.luau` and `test.sh`, read 2026-10-25.
- [Luau Execution feature page](https://create.roblox.com/docs/cloud/reference/features/luau-execution): current concurrency text.
- [Place publishing guide](https://create.roblox.com/docs/cloud/guides/usage-place-publishing).

## Evidence limits
The job and script are sketches. They weren't run (no repo, no key). The YAML structure mirrors the demo's.

## Next exercise
Once the test universe and key exist, run `ci_luau_tests.py` locally against `lab.rbxl` with a runTests that returns `{passed = 1, failed = 0}`. Confirm exit code 0, and exit 1 when failed is 1.

Related: [Track P index](INDEX.md) · [40 lint workflow](40%20GitHub%20Actions%20lint%20and%20format%20workflow.md) · [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) · [34 publishing](34%20Place%20publishing%20API%20-%20test%20place%20only.md)
