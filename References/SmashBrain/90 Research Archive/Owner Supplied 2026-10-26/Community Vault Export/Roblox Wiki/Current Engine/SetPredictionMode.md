> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# SetPredictionMode

> [!success] Released
> Checked 2026-10-22. [Server authority model](https://create.roblox.com/docs/projects/server-authority).

`RunService:SetPredictionMode()` forces an instance's prediction on or off under [[Server Authority Model]].

- By default, Roblox predicts properties with simulation access on instances near the local character.
- Use the explicit call when a car, tool, or projectile must predict and the automatic rule does not cover it, or when something near the character must not predict.
- Predicted instances sync simulation-access properties on their own. Custom fields go in [[Simulation Attributes]].
- Network ownership stays a separate idea. See [[Network Ownership of Parts]]. Server authority lets gameplay objects stay server-owned while the local client still predicts them.

## Links
[[Server Authority Model]] · [[Client Prediction and Rollback]] · [[Network Ownership of Parts]] · [[Current Engine]]
