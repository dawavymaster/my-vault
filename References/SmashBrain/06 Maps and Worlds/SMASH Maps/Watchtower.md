---
title: Watchtower
tags: [maps, watchtower, destructible]
---
# Watchtower (THE WATCHTOWER)

In-game description: "Orbital ring / automatic bulkheads / Earth observation deck".

## Concept and style
The Justice League's orbital command station (revision 097 expanded it). Space is visible outside, and Earth shows through the observation deck. The station also appears in the DC campaign's "Fall of the Watchtower" chapters (`CampaignCatalog162`, `CampaignExpansion163`).

## Placement and size
- `MapOffset` (6000, 0, -6000).
- The deck sits high above the other maps: `DeckElevation` 1800, `ArenaCenter` (6000, 1804, -6000), `ArenaRadius` 210.
- Bounding box about 2472 x 1435 x 2076, including the space vista.
- `WorldVersion` 97. 3089 parts live, 2046 as authored.

## Layout
- A ring deck: inner radius 130.5, outer radius 195, ring width 64.5.
- The main hall is 54 wide, the cross halls are 30 wide, and the ceiling clearance is 43.4.

| Folder | BaseParts |
|---|---|
| Architecture | 1084 |
| CoverAndDetails | 1044 |
| InteriorDetails | 572 |
| Doors | 260 |
| StationExterior | 112 |
| SpaceVista (Model) | 9 |
| Spawns | 8 |

## Spawns
- 8 `OrbitalSpawns` in a ring at map-local Y 1801, at (±61, ±148) and (±148, ±61).
- World position = map-local + (6000, 0, -6000).

## Lighting attributes
- ClockTime 0.
- AmbientTint (0.36, 0.46, 0.57): cool blue.
- FogTint black.
- `WatchtowerEnvironment095` switches to the in-space look based on the player's distance from `ArenaCenter`.

## Special systems
`WatchtowerDoors095` runs the automatic bulkheads (the 260 parts in Doors).

## Materials
Metal 2463, Neon 251, SmoothPlastic 215, Glass 144, DiamondPlate 16.

## Destruction and loading
- `DestructionEnabled` is on, but only 8 pieces are destructible.
- It still resets after a match: `resetDirty188` in UniverseRounds swaps it for a pristine clone.

Related: [Map placement and loading](Map%20placement%20and%20loading.md), [Gotham City](Gotham%20City.md), [Maps](INDEX.md)
