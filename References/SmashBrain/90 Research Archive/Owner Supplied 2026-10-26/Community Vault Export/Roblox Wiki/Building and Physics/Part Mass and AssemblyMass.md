> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Part Mass and AssemblyMass

A part's mass comes from its volume times its material density. Mass decides how hard forces, collisions and constraints push it around.

- **Read:** `part:GetMass()` for one part, `part.AssemblyMass` for the whole welded body.
- **Change:** set density via [[CustomPhysicalProperties and Friction|CustomPhysicalProperties]], or change size/material.
- **Massless:** `Massless` adds no mass or inertia only while the part is welded to another part that has mass. If that part is the assembly root, the flag is ignored and it still contributes mass. A massless part should not become the root unless every part in the assembly is massless. Checked 2026-10-22 on [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).
- **Forces:** to accelerate something, scale by mass: `part:ApplyImpulse(dir * part.AssemblyMass * speed)`.
- **Floating:** in [[Terrain Water]], parts with density below water's float.
- **Gotcha:** heavy cosmetic parts on a character slow it or tip it; mark them Massless.

## Links
[[Building and Physics]] · [[Roblox Physics]] · [[Physics Assemblies]] · [[CustomPhysicalProperties and Friction]] · [[LinearVelocity and AngularVelocity]] · [[Roblox Materials]] · [[Roblox Wiki]]
