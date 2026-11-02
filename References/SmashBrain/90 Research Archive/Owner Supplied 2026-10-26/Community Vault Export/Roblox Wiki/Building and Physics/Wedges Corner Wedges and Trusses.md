> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Wedges Corner Wedges and Trusses

Besides the plain Part, Roblox ships three special primitive classes: WedgePart, CornerWedgePart and TrussPart. They are cheap, easy ramps and ladders.

- **WedgePart:** a ramp. The class page says it can be any size a Part can, and it can be rotated onto the slant. Checked 2026-10-22 on [WedgePart](https://create.roblox.com/docs/reference/engine/classes/WedgePart).
- **CornerWedgePart:** a corner piece. The class page says it has the same properties as a Part and states no extra size rule. Checked 2026-10-22 on [CornerWedgePart](https://create.roblox.com/docs/reference/engine/classes/CornerWedgePart).
- **TrussPart:** a default character can climb it. The size must be 2 by 2 by an even length, and that length maxes at 512. It does not take a Decal or a Texture. `Style` is `AlternatingSupports`, `BridgeStyleSupports`, or `NoSupports`, and that property does not save. Checked 2026-10-22 on [TrussPart](https://create.roblox.com/docs/reference/engine/classes/TrussPart). To texture a climb, set the truss `Transparency` to 1, set `CanCollide` false on the visible part, and line that part's climbable face up with the truss.
- **Gotcha:** wedge collision is a true slope, so characters slide on steep ones; fine for ramps, bad for decoration you want to stand on.
- **Tip:** for complex shapes, model a mesh instead of stacking many wedges.

## Links
[[Building and Physics]] · [[BaseParts]] · [[MeshParts]] · [[Unions and CSG]] · [[Humanoid Basics]] · [[Studio Building Tools and Grid Snap]] · [[Roblox Wiki]]
