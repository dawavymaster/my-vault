> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# PathfindingModifier

> [!success] Checked 2026-10-22
> [PathfindingModifier](https://create.roblox.com/docs/reference/engine/classes/PathfindingModifier) and [pathfinding](https://create.roblox.com/docs/characters/pathfinding).

`Label` names the navigation area inside or on top of the parts the modifier encloses. Put that same name in the `Costs` table passed to `PathfindingService:CreatePath`. `math.huge` makes the label non-traversable. The guide's region is an anchored part with `CanCollide` false, with the modifier parented to it.

`PassThrough` true makes the enclosed parts traversable even when they would normally be collided with. The guide's ignore-obstacle example also sets that volume's `CanCollide` false.

## Links
[[PathfindingService]] · [[Engine Services]]
