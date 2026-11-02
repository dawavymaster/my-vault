> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# NoCollisionConstraint

> [!success] Checked 2026-10-22
> [NoCollisionConstraint](https://create.roblox.com/docs/reference/engine/classes/NoCollisionConstraint) and [collisions](https://create.roblox.com/docs/workspace/collisions).

This constraint stops one pair of parts from physically colliding. Those parts still collide with everything else. It uses `Part0` and `Part1`. It does not use attachments. The class page's blurbs swap the labels: `Part0` is described as the second part and `Part1` as the first. Set both and do not trust that wording.

The Studio tool links the next two clicks. Clicking the same part twice creates no link. One selected part links to the next click. Two selected parts link to each other.

`Enabled` is described only as determining whether that pair collides. The page does not say which value allows the collision. Confirm the toggle in Studio before a script depends on it.

Use [[Collision Groups]] when many parts share the same rule. Use this constraint for one pair, such as a wheel and the chassis, so the model can be shared without a collision-group script.

## Links
[[Collision Groups]] · [[CanCollide CanTouch and CanQuery]] · [[Weld and WeldConstraint]] · [[Roblox Constraints Overview]] · [[Building and Physics]]
