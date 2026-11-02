> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UDim

> [!success] Checked 2026-10-22
> [UDim](https://create.roblox.com/docs/reference/engine/datatypes/UDim).

A `UDim` is one axis: `Scale * reference + Offset`. The reference is usually the parent along that axis. The offset is logical pixels and is stored as an integer. `Scale` and `Offset` are read-only. Both constructor arguments default to 0.

`UICorner.CornerRadius`, `UIPadding`, and `UIStroke.Thickness` use a `UDim`. A `UDim2` is two of them. See [[UDim2 Scale vs Offset]].

Adding or subtracting two `UDim` values adds or subtracts the components.

## Links
[[UDim2 Scale vs Offset]] · UICorner · [[UIPadding]] · UIStroke · [[UI and Interface]]
