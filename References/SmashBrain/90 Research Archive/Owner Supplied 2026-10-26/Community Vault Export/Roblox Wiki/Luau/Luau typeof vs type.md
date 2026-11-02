> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau typeof vs type

`type(v)` returns the basic Luau type name; `typeof(v)` (Roblox) also names Roblox data types like `"Vector3"`, `"CFrame"` and `"Instance"`.

- `type(Instance.new("Part"))` is `"userdata"`; `typeof(...)` is `"Instance"`.
- `typeof(CFrame.new())` is `"CFrame"`, `typeof(Color3.new())` is `"Color3"`, `typeof(Enum.Material.Plastic)` is `"EnumItem"`.
- Vector3 is built on the native vector type, so `type(Vector3.zero)` returns `"vector"` (see [[Luau vector Type]]).
- **userdata** = host-owned objects: Instances, CFrame, Color3, UDim2, RBXScriptSignal, etc. Their metatables are locked.
- **Class checks:** for Instances, use `inst:IsA("BasePart")` (respects inheritance) or `inst.ClassName == "Part"` (exact).
- **Validate remote arguments:** `typeof(pos) == "Vector3"` before using client data; also reject NaN and huge values.
- Both refine types in [[Luau Strict Mode]] (see [[Luau Type Refinement]]).

```lua
remote.OnServerEvent:Connect(function(player, pos)
    if typeof(pos) ~= "Vector3" or pos ~= pos then return end
    -- safe to use pos
end)
```

## Links
[[Luau Language]] - [[Luau Data Types]] - [[Luau Type Refinement]] - [[Luau vector Type]] - [[RemoteEvents]] - [[Exploits and Cheaters]] - [[Roblox Wiki]]
