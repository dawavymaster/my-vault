> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Strict Mode

`--!strict` on the first line makes the type checker report inferred and annotated types. `--!nonstrict` checks only explicit annotations. `--!nocheck` checks nothing.

- **Place default:** `Workspace.LuauTypeCheckMode` is `Default`, `NoCheck`, `Nonstrict`, or `Strict`. `Default` is the engine default, and the enum does not say which mode that is. A first-line comment overrides the place. Checked 2026-10-22 on [LuauTypeCheckMode](https://create.roblox.com/docs/reference/engine/enums/LuauTypeCheckMode).
- Per script; [[ModuleScripts]] used by strict scripts benefit from being strict too.
- **Common errors:**
  - `FindFirstChild` returns `Instance?` - refine with `if` or `assert` (see [[Luau Type Refinement]]).
  - `WaitForChild` returns `Instance` - cast `:: Part` or check `:IsA`.
  - Unknown globals and misspelled properties are flagged.
  - Tables built up field by field after `{}` lose shape; build them in one constructor or annotate.
- Use `:: any` sparingly as an escape hatch.
- Errors appear in Script Analysis and as underlines; they never stop the script running.
- Pays off most on shared code, data schemas and remote payload types.

```lua
--!strict
local door = workspace:FindFirstChild("Door")
if door and door:IsA("BasePart") then
    door.CanCollide = false -- door is BasePart here
end
```

## Links
[[Luau Language]] - [[Luau Type Checking]] - [[Luau Type Annotations]] - [[Luau Type Refinement]] - [[FindFirstChild and WaitForChild]] - [[Roblox Studio]] - [[Roblox Wiki]]
