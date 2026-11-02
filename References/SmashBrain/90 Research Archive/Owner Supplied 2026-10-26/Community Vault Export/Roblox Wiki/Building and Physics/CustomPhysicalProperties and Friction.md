> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CustomPhysicalProperties and Friction

`BasePart.CustomPhysicalProperties` overrides the material defaults for density, friction and elasticity, letting you make icy floors, bouncy pads or heavy blocks.

- **Constructors.** Checked 2026-10-22 on [PhysicalProperties](https://create.roblox.com/docs/reference/engine/datatypes/PhysicalProperties). `new(material)` copies that material's defaults. The number form is density, friction, and elasticity. The long form adds friction weight, elasticity weight, and an optional acoustic absorption.
- **Clamps:** density is 0.0001 to 100. Friction is 0 to 2. Elasticity is 0 to 1. Both weights are 0 to 100. Acoustic absorption is 0 to 1. Values outside those ranges are clamped.
- **Weights:** the actual friction is the weighted average of the two parts. The same formula is used for elasticity. A much larger weight pulls the result toward that part.
- **Sound:** higher density muffles an occluded emitter more. Absorption changes reverb, not how much sound passes through. See [[Acoustic Simulation]].
- **Uses:** slippery ice paths (low friction), trampolines (high elasticity), heavy push blocks (high density).
- **Gotcha:** Humanoid walking is controlled by the character controller, so floor friction has limited effect on walking players.

```lua
pad.CustomPhysicalProperties = PhysicalProperties.new(1, 0.3, 1, 1, 100)
```

## Links
[[Building and Physics]] · [[Part Mass and AssemblyMass]] · [[Acoustic Simulation]] · [[Roblox Materials]] · [[Roblox Physics]] · [[Humanoid Basics]] · [[Collision Groups]] · [[Roblox Wiki]]
