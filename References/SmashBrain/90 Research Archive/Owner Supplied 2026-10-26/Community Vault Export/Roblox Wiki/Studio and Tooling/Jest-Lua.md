> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Jest-Lua

Jest-Lua is a Luau port of JavaScript's Jest, used by Roblox internally and open-sourced (now maintained as `jsdotlua/jest-lua`). It's the modern choice for testing Roblox code.

- **Test file** `Inventory.spec.luau`:

```lua
local JestGlobals = require(ReplicatedStorage.DevPackages.JestGlobals)
local describe, it, expect = JestGlobals.describe, JestGlobals.it, JestGlobals.expect

describe("Inventory", function()
	it("stacks items", function()
		local inv = Inventory.new()
		inv:add("Egg", 2)
		expect(inv:count("Egg")).toBe(2)
	end)
end)
```
- **Config**: a `jest.config.luau` ModuleScript in the test root (`return { testMatch = {"**/*.spec"} }`).
- **Run**: `Jest.runCLI(root, { ci = true }, { root })` from a script, then check `results.success`.
- **Features**: `toBe`, `toEqual` (deep), `toThrow`, `toHaveBeenCalled` with `jest.fn()` mocks, `beforeEach`, snapshots, timers.
- **Where**: Studio, or CI via [[Open Cloud Luau Execution]] / `run-in-roblox`.
- **Gotchas**: needs `FFlagEnableLoadModule` style debug features for some module-reset behaviour in Studio; check the repo's setup notes.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[TestEZ]] | [[CI for Roblox Projects]] | [[Open Cloud Luau Execution]] | [[Wally Package Manager]] | [[ModuleScripts]]
