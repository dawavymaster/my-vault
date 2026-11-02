> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Attachments

An Attachment is an invisible point with an orientation, parented to a BasePart (or Terrain). Constraints, Beams, Trails, particles, lights and sounds use it as their anchor point.

- **Local:** `CFrame`, `Position`, `Orientation`, `Axis`, `SecondaryAxis` (relative to the parent part).
- **World:** `WorldCFrame`, `WorldPosition` (read and write).
- **Uses:** constraint pivots, effect emit points, hand grips on characters (e.g. `RightGripAttachment`), sound sources.
- **Axes matter:** hinge rotation uses the attachment's primary axis (X). Turn on "Show constraint details" in Studio to see them.
- **Bones** inherit from Attachment and are moved by skinned mesh animations.
- **Tip:** attachments are far cheaper than extra invisible parts for marking points.

## Links
[[Building and Physics]] · [[Roblox Constraints Overview]] · [[Beams]] · [[Trails]] · [[ParticleEmitters]] · [[HingeConstraint and PrismaticConstraint]] · [[Sound Objects and 3D Audio]] · [[Roblox Wiki]]
