> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Weld and WeldConstraint

> [!success] Not deprecated
> Checked 2026-10-22. [Weld](https://create.roblox.com/docs/reference/engine/classes/Weld) and [WeldConstraint](https://create.roblox.com/docs/reference/engine/classes/WeldConstraint). Neither class page names a replacement that removes the class. Weld points at [[RigidConstraint]] as the attachment-based alternative.

Neither `Weld` nor `WeldConstraint` is marked deprecated.

- **WeldConstraint:** `Part0` and `Part1` lock the current offset, even if the parts are not touching. Setting `CFrame` moves the connected parts with it. Setting `Position` moves only that part and the weld recalculates the offset. The same is true for `Orientation`.
- **Weld:** while it is active, `Part1.CFrame * C1 == Part0.CFrame * C0`. Changing `C0` or `C1` leaves the assembly root where it was. The page names [[RigidConstraint]] as the attachment-based alternative. The lowercase `part1` property is deprecated.
- A weld or either part outside `Workspace` makes a `WeldConstraint` inactive. Rigid joints between the same two parts, or a cycle, can be disabled and later re-enabled. Duplicate `WeldConstraint`s do not conflict with each other, but a redundant one or a cycle can still be turned off.
- The Studio tool creates nothing if you click the same part twice. With several parts selected, it welds only the ones that touch or overlap.
- The class dump marks `Part0`, `Part1`, and `Enabled` as not saved, and `Active` as not loaded. Confirm a saved place before you rely on those flags.
- Welding an unanchored prop to an anchored part anchors the whole assembly.

```lua
local w = Instance.new("WeldConstraint")
w.Part0, w.Part1 = handle, blade
w.Parent = handle
```

## Links
[[Building and Physics]] · [[RigidConstraint]] · [[Roblox Constraints Overview]] · [[Motor6D Joints]] · [[Physics Assemblies]] · [[Anchored Property]] · [[Models and PrimaryPart]] · [[Roblox Wiki]]
