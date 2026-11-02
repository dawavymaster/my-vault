> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Instance Attributes

Attributes are custom key/value data stored on any Instance, editable in the Properties panel and replicated from server to clients.

- **Set/get:** `inst:SetAttribute("Coins", 10)`, `inst:GetAttribute("Coins")`, `inst:GetAttributes()` (dictionary). Set to `nil` to remove.
- **Listen:** `inst:GetAttributeChangedSignal("Coins"):Connect(f)` or `inst.AttributeChanged:Connect(function(name) end)`.
- **Types:** string, boolean, number, UDim, UDim2, BrickColor, Color3, Vector2, Vector3, CFrame, NumberSequence, ColorSequence, NumberRange, Rect, Font and a few more. **Not** tables or Instance references (use ObjectValue or a name).
- **Names:** up to 100 characters. Alphanumeric, plus `.`, `-`, `/`, and `_`. No spaces, and no symbols such as `@`, `~`, or `!`. Cannot start with `RBX` unless the caller is a Roblox core script. A bad type throws. The class page does not publish a separate byte cap on the value. Checked 2026-10-22 on [SetAttribute](https://create.roblox.com/docs/reference/engine/classes/Instance).
- Faster and lighter than creating `IntValue`/`StringValue` children, and visible in Studio.
- **Replication:** server changes replicate; client changes stay local. Do not trust client-side attributes ([[Server Authority]]).
- Pairs well with CollectionService tags: tag says "what it is", attributes hold its config.

```lua
local door = workspace.Door
door:SetAttribute("Locked", true)
door:GetAttributeChangedSignal("Locked"):Connect(function()
    door.Transparency = if door:GetAttribute("Locked") then 0 else 0.7
end)
```

## Links
[[Luau Language]] - [[Instance Name Rules]] - [[Instance.new and Parent]] - [[RBXScriptSignal Connections]] - CollectionService - [[Replication]] - [[Server Authority]] - [[Roblox Wiki]]
