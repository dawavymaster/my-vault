> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Handles and ArcHandles

> [!success] Checked 2026-10-22
> [Handles](https://create.roblox.com/docs/reference/engine/classes/Handles) and [ArcHandles](https://create.roblox.com/docs/reference/engine/classes/ArcHandles).

Both draw a drag gizmo on a `BasePart`. They receive mouse events only when parented to a player's `PlayerGui` or to `CoreGui`.

`Handles.Faces` chooses which sides appear. `MouseDrag` reports the face and a signed distance in studs along that axis since `MouseButton1Down`. The class intro says the shape can be arrows or spheres. The `Style` property says the two types are Resize and Movement. The page does not say those are the same choice.

`ArcHandles.Axes` chooses the arcs. `MouseDrag` reports the axis, `relativeAngle` in radians from the start of the drag, and `deltaRadius`, the change in the cursor's distance from the center.

## Links
[[BoxHandleAdornment]] · [[SelectionBox]] · [[Building and Physics]]
