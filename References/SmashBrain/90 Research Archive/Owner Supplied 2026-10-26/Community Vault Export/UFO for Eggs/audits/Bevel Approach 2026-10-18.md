> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animal bevel approach (tech-art seat, 2026-10-18)

Goal (owner + coordinator): every animal block bevelled like TAE, constant rim about 0.15-0.25 studs, stud texture at floor-stud world size, no part dropped except under about 0.4 studs if cost is too high.

## What the code already has
- `UfoModelBuilder.luau` r6/r7: `bevelBodies` swaps each block Part for a MeshPart clone of a bevelled unit cube, in 3 buckets (s / m / l) picked by the smallest side. Capped at min side <= 4 studs (r10: bigger parts stay Parts because the MeshPart UVs tile per face and the studs came out huge).
- r12 turned the pass off entirely (`brickBody` only).
- New (this seat): `BEVEL_ON = false` gate and `BEVEL_ALL = true` (no 4-stud cap). Default OFF, so the shared build is unchanged until VERIFIED.

## Options compared
| Option | How | Pros | Cons | Status |
|---|---|---|---|---|
| (a) Runtime EditableMesh / CreateMeshPartAsync | Generate a bevelled box per part size at runtime with UVs scaled to its Size | Exact constant bevel and exact texture scale per part | Needs EditableMesh APIs in a live server; memory and build time per part; not checked in this seat | ASSUMED, not built |
| (b) Pre-made buckets | Existing s/m/l bevel cubes; UVs are unit-cube 0..1 per face | Already uploaded and tested in r6/r7; one MeshPart per block | Texture scale follows the face size, so big faces get big studs; bevel fraction is the same for each bucket size, so the rim is not constant | Built before, disabled r12; code kept behind BEVEL_ON |
| (c) Frame of edge parts | 12 thin bars per block around a core Part | Constant rim width; core keeps the Part texture | About 13 parts per block: part budget (about 14k parts on the map already) is the blocker | Not built, too many parts |

## Recommendation (to test in Studio)
Option (b) with BEVEL_ALL, measured on the 6 heroes first. It is the only one already proven to load. The texture scale problem remains for big faces: accept it for the test, then judge the shots. If the big faces look wrong, the next step is option (a) for big blocks only.

## Measurements to take (Studio, lock holder only)
- Part count before/after on a hero; MeshPart count; memory via `Stats`; build time of `UfoModelBuilder` build all.
- Shot pair next to the TAE crops (`V23_bevel_*`).

## Honesty
- Every number above is ASSUMED until the Studio run gives VERIFIED evidence.
