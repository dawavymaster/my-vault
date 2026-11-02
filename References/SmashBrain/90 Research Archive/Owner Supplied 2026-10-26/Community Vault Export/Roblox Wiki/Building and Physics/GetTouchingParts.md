> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# GetTouchingParts

> [!warning] Checked 2026-10-22
> [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart). The method body and the returns line do not say the same thing.

`GetTouchingParts` returns parts that physically intersect this part. Parts that only sit against a face are not included.

If this part's `CanCollide` is false, the method body says the table is empty unless a `TouchInterest` is parented to it, which is what a connection to `Touched` creates. The returns line says the result is parts that intersect and can collide. Do not treat those two sentences as the same rule.

The page says this call is older than `WorldRoot:GetPartsInPart`, and that the overlap query is the one to use. See [[Spatial Queries GetPartBoundsInBox and Radius]].

## Links
[[Spatial Queries GetPartBoundsInBox and Radius]] · [[CanCollide CanTouch and CanQuery]] · [[BaseParts]] · [[Building and Physics]]
