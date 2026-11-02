> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Roblox Physics

Roblox runs a rigid-body physics engine that simulates gravity, collisions, friction and constraints for every unanchored part, at about 240 Hz internally.

- **Unit of work:** parts welded together form an [[Physics Assemblies|assembly]], simulated as one body.
- **Who simulates:** the server or a nearby client, via [[Network Ownership of Parts]].
- **Gravity:** `workspace.Gravity` (default 196.2 studs/s²).
- **Mass:** from size and material density, see [[Part Mass and AssemblyMass]].
- **Contact:** friction and bounciness from [[CustomPhysicalProperties and Friction]]; who touches whom from [[Collision Groups]].
- **Sleeping:** resting assemblies "sleep" to save CPU and wake when touched.
- **Debug:** Studio's Physics settings show assemblies, owners and contacts; check `physicsStepped` in the [[MicroProfiler]].
- **Gotcha:** physics is not deterministic between server and clients; keep important logic on the server.

## Links
[[Building and Physics]] · [[Physics Assemblies]] · [[Network Ownership of Parts]] · [[Part Mass and AssemblyMass]] · [[Roblox Constraints Overview]] · [[Anchored Property]] · [[Server Authority]] · [[MicroProfiler]] · [[Roblox Wiki]]
