> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Functions

Functions are first-class values: store them in variables and tables, pass them as arguments, and return multiple values.

- **Declare:** `local function add(a, b) return a + b end`. `local function` lets the function call itself recursively.
- **Anonymous:** `button.Activated:Connect(function() ... end)`.
- **Multiple returns:** `return a, b`. Only the last call in a list expands: `f(g())` passes all of g's returns; `f(g(), 1)` passes only the first.
- Wrap in parentheses to keep only the first value: `(g())`.
- **Missing arguments** are `nil`; extra arguments are dropped.
- **Method syntax:** `obj:Method(x)` is sugar for `obj.Method(obj, x)`; `function T:M()` adds a hidden `self`. Mixing `.` and `:` is a classic bug.
- **Variadic:** see [[Luau Varargs]].
- **Typed:** `local function f(x: number): string`. See [[Luau Type Annotations]].
- Tail calls are not guaranteed to be optimized in Luau; avoid deep recursion.

```lua
local function minMax(a: number, b: number): (number, number)
    return math.min(a, b), math.max(a, b)
end
local lo, hi = minMax(5, 2)
```

## Links
[[Luau Language]] - [[Luau Closures and Upvalues]] - [[Luau Varargs]] - [[Luau Type Annotations]] - [[Luau OOP Classes]] - [[Luau Syntax Basics]] - [[Roblox Wiki]]
