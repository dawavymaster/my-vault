> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# TestEZ

TestEZ is Roblox's older open-source BDD-style test framework for Luau (describe / it / expect). Many existing projects still use it, though Roblox's own code moved to [[Jest-Lua]].

- **Spec files**: name them `Thing.spec.luau` next to the module.

```lua
return function()
	local Inventory = require(script.Parent.Inventory)
	describe("add", function()
		it("stacks items", function()
			local inv = Inventory.new()
			inv:add("Egg", 2); inv:add("Egg", 3)
			expect(inv:count("Egg")).to.equal(5)
		end)
	end)
end
```
- **Runner**: `TestEZ.TestBootstrap:run({ ReplicatedStorage.Shared })` finds all `.spec` modules and prints results.
- **Matchers**: `.to.equal`, `.to.be.ok()`, `.to.throw()`, `.never.to.equal`, `.to.be.a("table")`, `.to.be.near(x, eps)`.
- **Where to run**: Studio Run mode, a test place, or CI via [[Open Cloud Luau Execution]].
- **Gotchas**:
  - Test pure-logic [[ModuleScripts]]; code tied to Players/UI is hard to test without mocks.
  - Install through [[Wally Package Manager]] (`roblox/testez`), map it only into a test project.
  - The project is no longer actively developed.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Jest-Lua]] | [[CI for Roblox Projects]] | [[Open Cloud Luau Execution]] | [[Wally Package Manager]] | [[ModuleScripts]]
