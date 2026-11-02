> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Physics Assemblies

An assembly is a set of parts connected by rigid joints (welds, Motor6Ds, WeldConstraints) that the engine treats as one rigid body.

- **Root part:** `AssemblyRootPart` is nil when the part is not in `Workspace`, and it does not save. Parts that share one root are one assembly. Among unanchored parts with the same `Massless` value, a higher `RootPriority` beats the other sort rules. The range is `-127` to `127`. Checked 2026-10-22 on [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).
- **Which joints count:** `GetConnectedParts` names Weld, Snap, ManualWeld, Motor, Motor6D, and WeldConstraint. A hinge does not. See [[Connected Parts and Joints]].
- **Assembly properties:** `AssemblyMass`, `AssemblyCenterOfMass`, `AssemblyLinearVelocity`, `AssemblyAngularVelocity`. Reading them from any part gives the whole assembly's value. Velocity does not save, and a server-owned part ignores a client write. See [[Assembly Velocity]].
- **Mechanisms:** assemblies joined by non-rigid constraints (hinges, springs) form a mechanism.
- **Anchoring:** any anchored part anchors the entire assembly.
- **Network ownership** is per assembly; call `SetNetworkOwner` on the root.
- **Gotcha:** a single forgotten weld splits a model into two assemblies that fall apart.

## Links
[[Building and Physics]] · [[Connected Parts and Joints]] · [[Assembly Velocity]] · [[Roblox Physics]] · [[Weld and WeldConstraint]] · [[Part Mass and AssemblyMass]] · [[Network Ownership of Parts]] · [[Anchored Property]] · [[Roblox Wiki]]
