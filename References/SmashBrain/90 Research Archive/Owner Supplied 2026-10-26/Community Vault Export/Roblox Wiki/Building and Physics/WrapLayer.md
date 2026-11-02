> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# WrapLayer

> [!success] Released
> Checked 2026-10-22. [WrapLayer](https://create.roblox.com/docs/reference/engine/classes/WrapLayer).

`WrapLayer` is the cage on a layered clothing accessory. It stores an inner cage and an outer cage. Those surfaces are what other layered items collide with so jackets do not stab through shirts.

The cages' UV layout is how the mesh deforms onto a different body shape and onto the accessories underneath. A missing or mismatched cage is why a jacket clips or floats. Fix the cages in the clothing authoring tool. Do not try to patch it with a script at runtime.

Hidden surface removal, the system that deletes cloth triangles covered by another garment, is an internal service (`HSRDataContentProvider`). There is no developer API for it.

Classic shirts and pants are not WrapLayers. See [[Classic Clothing]]. The description stores those ids on a [[HumanoidDescription]].

## Links
[[HumanoidDescription]] · [[Classic Clothing]] · [[R6 and R15 Rigs]] · [[MeshParts]] · [[Avatar and Asset Ownership]] · [[Building and Physics]]
