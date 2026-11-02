> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-10 - Map

Compared our lobby in Studio (Edit mode, scriptable camera via screen_capture, camera restored) with every BvB map reference: [[Reference Images]] (`EVE - BvB map top down`, `lobby top view`, `front of spawn`, `back of spawn`, `spawn view`, `arena simple box`), [[Ball VS Ball Map References]], [[Egg VS Egg Map Review 2026-10-09]], [[Egg VS Egg Map Check 2026-10-10]]. A web search found nothing new (BvB's last update is still 2026-10-05, see [[BvB Copy Audit 2026-10-10 - Lobby and HUD]]). Lighting and the 20-stud path were left alone.

Honest summary: the map was already a close copy (two islands with sea gap, 5+5 arenas, V spender boards with pedestals, shops on neon slabs, mascot on column, eye-eggs, chevron lanes). Only two clear differences were left; both fixed.

## Screenshots (vault, `Reference Images/`)
| View | Before | After |
|---|---|---|
| Top down | ![[EVE - Map audit before top.jpg]] | ![[EVE - Map audit after top.jpg]] |
| Spawn, looking at path | ![[EVE - Map audit before spawn front.jpg]] | ![[EVE - Map audit after spawn front.jpg]] |
| Path, looking at spawn back | ![[EVE - Map audit before spawn back.jpg]] | ![[EVE - Map audit after spawn back.jpg]] |
| Angled overview | ![[EVE - Map audit before overview.jpg]] | ![[EVE - Map audit after overview.jpg]] |

## Differences
| # | BvB | Ours (before) | Status |
|---|---|---|---|
| 1 | Plaza and terraces read mid-blue (about 40,100,175) under the cyan rim | Glass floor colour (95,165,235) rendered pale cyan, much brighter than BvB | DONE: glass colour (40,95,185), still Glass 0.35 (owner glass rule kept). EggWorldBuilder `C.Glass` |
| 2 | Explosions spotlight is a short soft cone (about 9 studs) over the machine | Beam attachment was parented after setting WorldPosition, so the beam ran about 300 studs across the whole map and washed out the plaza | DONE: parent first, then WorldPosition (builder l.577 and live place) |
| 3 | Boards lean back 5-10 degrees | Upright (a slight tilt exists) | Not done: board geometry also carries the fight camera and EggBoard, which another agent is editing |
| 4 | Plaza gap to arena island 5-8 studs | 10 studs | Not done: tiny, and moving the island shifts all 12 boards and the checker's tuned layout |
| 5 | Sea 10-20 studs under the platform | Platform about 90 studs up, sea far below | Not done: owner rule "everything floats in the sky" |
| 6 | Big solid chevrons | Thin chevrons | Not done: owner wants thin arrows |
| 7 | Layout, spacing, 20-stud path, slabs, hex buttons, shop slabs, spender V + pedestals, mascot column, eye-eggs, sky, water colour, cyan rims, neck glow bars, plaza panel lines | same | Already matching, no change |

## Map checker
Not re-run: both fixes change only part colour and an attachment position (no collision, size or position), and the last scan today (8,829 standable, 8,730 reachable, 0 one-way, 0 z-fight, no HIGH) still applies.

Files: `.tools/EggVsEgg/EggWorldBuilder.luau` (l.26, l.577). Place saved, not published. Live place already holds both changes (no full rebuild needed).
