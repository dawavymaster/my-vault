---
title: Safehouse
tags: [maps, safehouse, destructible]
---
# Safehouse (THE SAFEHOUSE)

In-game description: "Close quarters / breachable walls / two floors and a roof".

## Concept and style
A compact brick house for close-quarters fighting. It has two floors and a roof, and almost every wall and window can be broken.

## Placement and size
- `MapOffset` (-6000, 0, -6000).
- Bounding box: centre (-6000, 14, -6000), size 340 x 32 x 300.
- `ArenaCenter` (-6000, 4, -6000), `ArenaRadius` 150.
- `WorldVersion` 153, 1119 parts.

## Layout
| Folder | BaseParts |
|---|---|
| Walls | 506 |
| Props | 225 |
| Glass | 195 |
| Structure | 120 |
| Decor | 42 |
| Lights | 21 |
| Spawns | 10 |

## Spawns
Spawn coordinates are map-local. World position = map-local + (-6000, 0, -6000). Spawns 08 to 10 are on the upper floor.

| Spawn | Map-local |
|---|---|
| Spawn01 | (-88, 3, 0) |
| Spawn02 | (-80, 3, -56) |
| Spawn03 | (-80, 3, 58) |
| Spawn04 | (-20, 3, -78) |
| Spawn05 | (-20, 3, 62) |
| Spawn06 | (34, 4, 19) |
| Spawn07 | (31, 4, -13) |
| Spawn08 | (33, 16, 20) |
| Spawn09 | (33, 16, -13) |
| Spawn10 | (13, 16, 16) |

## Materials
Brick 267, SmoothPlastic 247, Glass 195, Wood 107, WoodPlanks 95, Concrete 88, Metal 48, Neon 28.

## Destruction and loading
- `DestructionEnabled` and `FineDestruction` are both on.
- 926 destructible pieces, the most of any map.
- Matches play on the placed copy, which `resetDirty188` (UniverseRounds) swaps for a pristine clone after the match.

Related: [Map placement and loading](Map%20placement%20and%20loading.md), [Egyptian Village](Egyptian%20Village.md), [Maps](INDEX.md)
