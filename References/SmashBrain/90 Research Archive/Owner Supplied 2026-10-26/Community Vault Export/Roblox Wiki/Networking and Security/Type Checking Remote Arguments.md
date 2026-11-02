> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Type Checking Remote Arguments

Static Luau types do not protect remotes; you need runtime checks because exploiters send whatever they want.

- Use `typeof(x)` (Roblox types like `Vector3`, `Instance`) rather than `type(x)`.
- Numbers: reject `NaN` and infinity with `math.isfinite`. A range check does not do this. `NaN < 0` and `NaN > 100` are both false, so a price of `NaN` walks through a min/max test. `x ~= x` is the component test for a `Vector3`.
- Strings: cap length (`#s <= 50`) before using as a key or storing. `utf8.len` returns nil when the string is not valid UTF-8, which a DataStore will reject.
- Instances: a table with `ClassName` and `Name` is not an instance. Check `typeof(x) == "Instance"`, then `x:IsA("BasePart")`, then `x:IsDescendantOf` the folder you expect. A fake price of 0 is the usual shop payload.
- Tables: check type and size; avoid accepting nested tables at all if you can.
- Annotate handler params as `unknown` in `--!strict` to force yourself to narrow them.

```lua
local function isFiniteNumber(x: unknown): boolean
    return typeof(x) == "number" and x == x and math.abs(x) ~= math.huge
end
```

## Links
[[Networking and Security]] · [[Remote Argument Validation]] · [[Remote Payload Rules]] · [[Luau Type Checking]] · [[RemoteEvents]] · [[Luau]] · [[Roblox Wiki]]
