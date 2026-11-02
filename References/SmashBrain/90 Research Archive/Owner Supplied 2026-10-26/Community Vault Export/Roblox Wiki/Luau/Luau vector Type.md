> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau vector Type

`vector` is a native Luau value type holding three floats, with a `vector` library; in Roblox, `Vector3` values are this native type, which makes vector math fast.

- **Create:** `vector.create(x, y, z)` or `Vector3.new(x, y, z)`.
- **Library:** `vector.magnitude`, `vector.normalize`, `vector.dot`, `vector.cross`, `vector.floor`, `vector.ceil`, `vector.abs`, `vector.sign`, `vector.clamp`, `vector.min`, `vector.max`, `vector.angle`, `vector.zero`, `vector.one`.
- Operators `+ - * /` work component-wise and with numbers.
- Components are immutable. Read them as `x` or `X`, `y` or `Y`, and `z` or `Z`. A write to one component is not supported.
- `vector.angle(a, b, axis)` is radians. The optional axis sets the sign. Checked 2026-10-22 on the [Luau vector library](https://luau.org/library).
- The default vector has three components. A fourth `w` component exists only when the VM is built in 4-wide mode. Do not treat that as a switch a game script can turn on. In that mode, `magnitude` and `dot` include `w`, and `cross` and `angle` ignore it.
- It is a value type: no allocation, compared by value with `==`.
- Vector3 methods (`:Dot`, `.Magnitude`, `.Unit`, `:Lerp`) still work.
- With `--!native`, annotating parameters as `Vector3` lets [[Luau Native Code Generation]] emit faster code.
- `type(v)` returns `"vector"`; `typeof(v)` returns `"Vector3"`.

```lua
local a = vector.create(1, 0, 0)
local b = Vector3.new(0, 1, 0)
print(vector.cross(a, b), vector.magnitude(a + b))
```

## Links
[[Luau Language]] - [[Luau Data Types]] - [[Luau typeof vs type]] - [[Luau math Library]] - [[Luau Native Code Generation]] - [[BaseParts]] - [[Roblox Wiki]]
