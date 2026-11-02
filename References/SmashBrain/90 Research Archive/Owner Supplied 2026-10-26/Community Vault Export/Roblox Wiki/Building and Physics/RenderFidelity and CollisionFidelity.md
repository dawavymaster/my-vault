> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# RenderFidelity and CollisionFidelity

MeshParts and unions have two level-of-detail settings: how detailed they look at distance (RenderFidelity) and how detailed their physics shape is (CollisionFidelity).

- **RenderFidelity:** Automatic (lower detail when far away, default), Precise (always full detail), Performance (always lowest).
- **CollisionFidelity:** Box (cheapest memory), Hull (convex wrap), Default (approximate decomposition), PreciseConvexDecomposition (most accurate, most memory). The performance guide says Default and Precise cost more memory than Box and Hull, and that cost shows up as `PhysicsParts`.
- Turning off `CanCollide` does not free that shape. The guide says to set `CanCollide`, `CanTouch`, and `CanQuery` false, and still use Box or Hull, because the collision geometry stays in memory.
- Small anchored parts can be Box. A large complicated mesh is cheaper as invisible Box parts than as Precise. Decorations that nobody walks on should not be Precise.
- **Runtime:** the 2026-09-26 engine diff changed `TriangleMeshPart.CollisionFidelity` write security from plugin-only to normal scripts. See [[Engine API Diff September 2026]]. Confirm the property is writable in your Studio before a script depends on it.
- **Model LOD:** [[SLIM Level of Detail]] is what the current performance guide turns on (`Model.LevelOfDetail = SLIM`) together with streaming. `StreamingMesh` is the older mode.
- **Debug:** Visualization Options, Collision fidelity, draws the shapes. An Explorer filter of `CollisionFidelity=PreciseConvexDecomposition` lists every Precise mesh.

## Links
[[Building and Physics]] · [[SLIM Level of Detail]] · [[MeshParts]] · [[Unions and CSG]] · [[Part Count Performance]] · [[CanCollide CanTouch and CanQuery]] · StreamingEnabled · [[Engine API Diff September 2026]] · [[Roblox Wiki]]
