> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Map Check 2026-10-10

First run of the `roblox-map-checker` skill (read-only, Edit mode, nothing in the place was changed). Back to [[Egg VS Egg]].

- **Movement used:** walk 16, jump height 7.2 (counted as 6.9 to be safe), gravity 196.2 -> a flat running jump covers about 8.7 studs.
- **Grid:** one sample every 2 studs over `Workspace.World`: 8,590 spots you can stand on, 8,491 of them reachable from spawn, **0 one-way spots** (nowhere you can fall into and not get out). 1,974 parts.
- **Sight lines:** all 6 prompt spots (2 gacha machines, 2 shops, bundle display, 2V2 portal) are visible from spawn.
- **Overlaps:** 0 z-fighting faces, 0 parts buried inside other parts, 0 props stuck in walls.

## Fix first
1. **Invisible fight stands can be climbed by anyone.** Every board has invisible, solid `StandFloorA/B` (2V2: `A1, A2, B1, B2`) blocks, 4x4 studs, 6.5 studs above the floor and only 3.9 above the join pads - well inside the 7.2 jump. Any player in the lobby can jump onto them and stand in the air where fighters get placed (40 studs^2 per 1V1 board, 88 per 2V2 board). Fix idea: put the stand floors in a collision group only fighting players collide with, or turn `CanCollide` on just while the match places someone there.
2. **Leftover test models in the live map:** `Workspace.MeshCheck` (22 models) sits outside `World`, next to the play area - players can even stand on it (up to 5.3 studs high). It looks like another agent's mesh test from today; it must be deleted before the next publish.
3. **The group sign's top can be stood on** (`World.GroupSign`, 6.8 studs above spawn). Small (4 studs^2), but it's a sign, not a platform. Make the top slanted, or add an invisible non-standable cap.

## All findings (worst first)
| # | Sev | Check | Where | Detail |
|---|---|---|---|---|
| 1 | MED | Reachable high spot | World.Boards.Board1-12 `StandFloor*` | invisible, solid, 6.5 above floor - reachable from the pads (see Fix 1) |
| 2 | MED | Reachable but shouldn't be | World.GroupSign | stand on top, 6.8 above spawn |
| 3 | MED | Leftover parts | Workspace.MeshCheck | 22 models outside World, reachable (see Fix 2) |
| 4 | LOW | Reachable high spot | World.BundleDisplay.Buy | 12 studs^2, 4 above spawn - you can stand on the buy pedestal |
| 5 | LOW | Reachable high spot | World.Shops.Cracks | 36 studs^2, 3 above spawn - shop counter top |
| 6 | LOW | Floating decor | World.BundleDisplay.Item | 3.5 studs above its base |
| 7 | LOW | Floating decor | World.Shops.Flyers.Rocket | 11.8 studs above the counter |
| 8 | LOW | Floating decor | World.Shops.Cracks.Spotlight | 5.3 studs above the counter |
| 9 | LOW | Floating decor | World.Decor.EyeEgg (x4) | 57-126 studs up in the sky |
| 10 | LOW | Short falls | 23 edges, 3,049 spots | Floor -> Step (686), Step -> Path (690), each board's PadArea -> Floor (114-121) |
| 11 | LOW | Top you can't stand on | World.Incubators.Coins/Gems.Base | 32 studs^2 each, inside the glass |
| 12 | LOW | Unreachable ground | Mascot.Column, Incubator glass tops, Wins/Streak/Spenders board tops | 12-22 studs above spawn |

## By design / ignored
- Floating items 6-9: the bundle egg, rocket, spotlight and sky eye-eggs are displays that hover or spin on purpose.
- Short falls (10): the platform -> step -> path and pad-area steps are the designed levels. No seams between floor tiles.
- Unreachable tops (11-12): the mascot column, machine glass and leaderboards *should* be out of reach - good.
- Everything floats in the sky by design (owner rule); falling off is a reset, not a trap.

## How to re-run
Ask Claude to "check the Egg VS Egg map" (skill `roblox-map-checker`, scripts in `C:\Users\<user>\.claude\skills\roblox-map-checker\scripts\`).

## Re-check after fixes (2026-10-10, later)
- Fix 1 done: `StandFloor*` are in collision group `StandFloor` (collides only with `Fighter`; the server puts fighters in `Fighter` while on a stand). Playtested: fighter stands idle (Running); a lobby player dropped on a stand floor falls through. The scan (raycasts use the Default group) no longer lists them.
- Fix 2: `Workspace.MeshCheck` was already removed by the Blender agent.
- Fix 3 done: `GroupSign.Cap` = invisible collidable block over the cabinet head up to 13.4 studs (out of jump reach) - no longer listed.
- Re-scan: 8,829 standable spots, 8,730 reachable, 0 one-way, sight lines 6/6, 0 z-fight pairs. Left: only the LOW by-design items (floating decor, shop counter / BUY box tops, short falls, unreachable board tops).
- Re-scan after the lighting / speed arrows / clean pass (rim bottom bars + posts removed, Path.Lanes added): 8,829 standable, 8,730 reachable, 0 one-way, sight lines 6/6, 0 z-fight pairs; only the same LOW by-design items.
