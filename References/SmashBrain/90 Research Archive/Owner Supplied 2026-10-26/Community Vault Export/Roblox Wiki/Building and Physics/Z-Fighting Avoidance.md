> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Z-Fighting Avoidance

Z-fighting is the flickering stripe pattern when two surfaces sit in exactly the same plane and the GPU can't decide which is in front.

- **Cause:** two parts whose faces are coplanar and overlapping (e.g. a trim strip flush with a wall, duplicated parts).
- **Fix 1:** offset one surface by a small amount, about 0.01-0.05 studs, so it sits clearly in front.
- **Fix 2:** resize so faces don't overlap at all (butt edges together instead).
- **Fix 3:** use a [[Textures and Decals|Decal or Texture]] instead of a thin overlay part; they never fight with their own face.
- **Find duplicates:** accidental Ctrl+D without moving creates stacked twins; select-all of a model and check the count.
- **Far distances:** flicker grows with distance from the camera; offsets that work up close may need to be larger on huge builds.
- **Tip:** grid snap at 0.05 makes consistent offsets easy.

## Links
[[Building and Physics]] · [[Textures and Decals]] · [[Studio Building Tools and Grid Snap]] · [[BaseParts]] · [[Unions and CSG]] · [[Roblox Studio]] · [[Roblox Wiki]]
