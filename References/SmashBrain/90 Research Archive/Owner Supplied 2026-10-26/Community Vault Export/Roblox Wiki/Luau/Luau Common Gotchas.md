> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Common Gotchas

The mistakes that bite most new (and experienced) Luau scripters, collected in one place.

- **1-based arrays:** first element is `t[1]`; `t[0]` is a hash key. But [[Luau buffer Library]] offsets are 0-based.
- **`#` with holes** is unreliable ([[Luau Length Operator and Holes]]); `#dict` is 0.
- **nil deletes keys** ([[Luau nil in Tables]]); `nil` can't be a key.
- **0 and "" are truthy** ([[Luau nil and Truthiness]]).
- **All numbers are doubles:** `7/2 = 3.5`, precision lost above 2^53, `0.1+0.2 ~= 0.3` ([[Luau Numbers and Integer Precision]]).
- **`.` vs `:`** - `obj.Method()` forgets `self`.
- **`~=` not `!=`**, no `++`, `--` is a comment.
- **Forgetting `local`** creates globals.
- **Tables are references** - `b = a` does not copy.
- **Dictionary order** is random.
- **Instances may not exist yet** on the client - use `WaitForChild` ([[FindFirstChild and WaitForChild]]).
- **Leaked connections** keep objects alive ([[RBXScriptSignal Connections]]).
- **Deprecated `wait/spawn`** ([[Luau Deprecated wait spawn delay]]).
- **Client changes don't replicate** to the server ([[Replication]]).

```lua
local t = {"a", "b"}
print(t[0], t[1]) --> nil a
```

## Links
[[Luau Language]] - [[Luau Arrays]] - [[Luau Length Operator and Holes]] - [[Luau nil in Tables]] - [[Luau Numbers and Integer Precision]] - [[Replication]] - [[Roblox Wiki]]
