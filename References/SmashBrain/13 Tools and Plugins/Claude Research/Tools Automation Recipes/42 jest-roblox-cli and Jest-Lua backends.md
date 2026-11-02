---
title: "jest-roblox-cli and Jest-Lua backends"
tags: [tools, testing, jest, ci, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# jest-roblox-cli and Jest-Lua backends

## Purpose
Track C chose Jest-Lua to replace the archived TestEZ. This note records a community runner that can run Jest-Lua tests three ways (Open Cloud, an attached Studio, or a headless Studio it launches itself), and the constraints that matter on the owner's PC.

## Mechanism
- **Jest-Lua** (jsdotlua/jest-lua, v3.10.0) is a Luau port of Jest 27.4: `describe`, `it`, `expect` and matchers.
- **jest-roblox-cli** (`christopher-buss/jest-roblox-cli`, v0.4.9, MIT, **community**) is a command-line tool that:
  - builds the place with Rojo;
  - runs the tests inside Roblox;
  - prints results with source-mapped errors, coverage, and human, agent, JSON or GitHub Actions formatters.

  It ships through npm (`@isentinel/jest-roblox`) or as a standalone binary installable with `rokit add christopher-buss/jest-roblox-cli`.
- **Backends:**
  - `open-cloud`: needs `ROBLOX_OPEN_CLOUD_API_KEY`, `ROBLOX_UNIVERSE_ID` and `ROBLOX_PLACE_ID`, with scopes `universe-places:write` and `universe.place.luau-execution-session:write`. A 403 names the missing scope. Its `parallel` option means concurrent sessions, and each costs one task create.
  - `studio`: attached to an open Studio through a plugin.
  - `studio-cli`: launches **Roblox Studio headless itself through the documented `--task RunScript` interface** ([15](15%20Studio%20command%20line%20-%20RunScript%20smoke%20tests%20and%20API%20dump.md)). It installs its own runner plugin into the local plugins folder, needs a logged-in Studio, and can hide the window (`hiddenDesktop`).
  - `auto`: the default. It picks studio-cli when Studio is installed.

## Recipe (pure Luau project, proposal)
```json
{ "backend": "open-cloud", "placeFile": "./test.rbxl", "test": { "projects": ["ReplicatedStorage/SmashLib"] } }
```
```lua
-- src/SmashLib/Combo.spec.luau
local Combo = require(script.Parent.Combo)
return function()
    describe("combo window", function()
        it("resets after the window", function() expect(Combo.next(3, 0.6)).toBe(1) end)
        it("advances inside the window", function() expect(Combo.next(3, 0.1)).toBe(4) end)
        it("wraps after step 4", function() expect(Combo.next(4, 0.1)).toBe(1) end)
    end)
end
```
The exact spec style (returning a function, or top-level describe) depends on the Jest-Lua version, so check its docs before writing.

## Applying it to SMASH
- **Force `--backend open-cloud` against a TEST place on the owner's PC.** `auto` would choose `studio-cli`, which launches another Studio and installs a plugin into the owner's plugins folder. That conflicts with the live-editing workflow and with the track rule against installs without approval.
- **Unit-test candidates:**
  - combo windows;
  - damage and knockback tables;
  - cooldown rules;
  - G-only control-denial guards, as pure functions;
  - skin catalog integrity.
- **Coverage numbers** are useful only for pure modules. Don't chase coverage on choreography scripts.

## Failure checklist
- The `auto` backend launching Studio unexpectedly.
- Its plugin being written into the owner's plugins folder without approval.
- The `parallel` setting exceeding the 5-per-minute task-create limit.
- Treating a community tool as official. Pin its version and read its changelog.
- Spec style mismatched to the Jest-Lua version.

## Sources
- [jest-roblox-cli README](https://github.com/christopher-buss/jest-roblox-cli): raw read 2026-10-25 (install, quick start, backends, config fields, required scopes, studio-cli behaviour). Latest release v0.4.9 from the release redirect. **Community project: treat it as a lead.**
- Jest-Lua latest tag v3.10.0 (release redirect).
- [Track C note 41](../Tools%20Plugins%20Integrations/41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md).

## Evidence limits
Not installed, not run. The spec example is illustrative.

## Next exercise
After approval, install the standalone binary through Rokit in a tooling folder. Run the three Combo specs against the scratch lab project with the `open-cloud` backend on a test universe.

Related: [Track P index](INDEX.md) · [41 CI job](41%20GitHub%20Actions%20Luau%20Execution%20test%20job.md) · [33 Luau Execution](33%20Open%20Cloud%20Luau%20Execution%20recipe.md) · [C41](../Tools%20Plugins%20Integrations/41%20Jest-Lua%20and%20jest-roblox%20replace%20archived%20TestEZ.md)
