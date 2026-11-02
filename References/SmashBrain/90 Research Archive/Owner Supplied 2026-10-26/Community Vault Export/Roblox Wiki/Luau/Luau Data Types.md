> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Data Types

Luau has ten basic value types; Roblox adds many userdata types (Vector3, CFrame, Instance...) on top.

- **nil** - absence of a value. See [[Luau nil and Truthiness]].
- **boolean** - `true` / `false`.
- **number** - always a 64-bit double. See [[Luau Numbers and Integer Precision]].
- **string** - immutable byte strings. See [[Luau Strings]].
- **table** - the only data structure. See [[Luau Tables]].
- **function** - first-class values. See [[Luau Functions]].
- **userdata** - host objects (Instances, Color3, CFrame...). See [[Luau typeof vs type]].
- **thread** - a coroutine. See [[Coroutines]].
- **buffer** - fixed-size raw bytes. See [[Luau buffer Library]].
- **vector** - native 3-component float vector; Roblox Vector3 uses it. See [[Luau vector Type]].
- `type(v)` returns one of these names; `typeof(v)` also knows Roblox types.
- In type annotations, `any` opts out of checking and `unknown` forces a check before use; `never` is the empty type.

```lua
print(type(5), type("a"), type({}), typeof(Vector3.zero))
```

## Links
[[Luau Language]] - [[Luau]] - [[Luau Type Annotations]] - [[Luau Type Checking]] - [[Luau typeof vs type]] - [[Luau Tables]] - [[Roblox Wiki]]
