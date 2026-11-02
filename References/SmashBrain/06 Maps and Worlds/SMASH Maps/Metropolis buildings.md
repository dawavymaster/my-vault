---
title: Metropolis buildings
tags: [maps, metropolis, buildings]
---
# Metropolis buildings

From `Blender/Metro186/LAYOUT.md`. Coordinates are Roblox X/Z, before `MapOffset` (which is zero for Metropolis). Footprints are X x Z. Height is to the main roof.

| ID | Building | Quadrant | Centre | Footprint | Height | Entry / notes | Blender folder |
|---|---|---|---|---|---|---|---|
| B1 | Daily Planet | NE | (118, -118) | 53 x 86.7 | ~183 + globe | front faces south onto Planet Square (X 60..176, Z -74..-26) | DailyPlanet |
| B2 | Galaxy Broadcasting (WGBS) | NE | (50, -132) | 40 x 76 | 72 | enterable double-height lobby facing west onto Siegel Ave; carries the GBS news screen | BuildingsEast |
| B3 | Hob's Bay Residences | NW | (-120, -132) | 100 x 60 | 84 | stepped crown, closed shops, balconies; carries the Superman screen | Facades |
| B4 | Planet Krypton Cafe | NW | (-62, -62) | 52 x 52 | 28 | enterable (east and south doors); roof terrace reached by a bronze stair on the west face | Facades |
| B5 | Metro Market | SW | (-62, 66) | 56 x 56 | 30 | enterable (east and north doors); roof stair; Metropolis Transit kiosk beside it | Facades |
| B6 | Kent Tower | SW | (-126, 128) | 70 x 70 | 140 | setbacks and spire, faces east; corner ad screens | Facades |
| B7 | S.T.A.R. Labs annex | SE | (126, 126) | 80 x 80 | 110 | glass and white stone, entrance on the west face; carries the Star ads screen | BuildingsEast |
| B8 | MSCU Precinct | SE | (62, 66) | 56 x 56 | 30 | enterable (west and north doors), roof stair, flag | BuildingsEast |

Other features:
- A pocket park with a fountain between B3 and B4.
- The Superman statue on Centennial Circle at (0, 0).

Gameplay rules:
- Doorways are at least 8 wide x 10 tall.
- Interiors have a ceiling of about 14 and a floor at Y 3.
- Stairs use 2-stud treads with a rise of 1 or less.
- Each building ships a collision JSON (`*_collision.json` in its `out/`) and a manifest (`*_manifest.json`).

Related: [Metropolis](Metropolis.md), [Metropolis ad screens](Metropolis%20ad%20screens.md), [Maps](INDEX.md)
