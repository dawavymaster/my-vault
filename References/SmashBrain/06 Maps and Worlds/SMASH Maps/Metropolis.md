---
title: Metropolis
tags: [maps, metropolis, crossroads]
---
# Metropolis (CrossroadsCity)

## Concept and style
Superman's city. A bright, clean, heroic art deco downtown on a sunny afternoon (ClockTime about 15), the opposite of [Gotham City](Gotham%20City.md). References: Superman: The Animated Series, Man of Steel, the Injustice 2 Metropolis stage. Real DC branding is wanted (Daily Planet with its globe, LexCorp, S.T.A.R. Labs, Galaxy Broadcasting, Planet Krypton, Big Belly Burger). No real-world brands.

Palette: limestone `#E6D9BF`, bronze trim `#B4863C`, blue-teal glass `#2C5B7E`, Superman red `#C1121F` and blue `#123E8C`, gold `#E3B23C`, patina roofs `#5FA08A`. No grime, trash or graffiti.

The Workspace model is still named `CrossroadsCity` because scripts look it up by that name.

## Placement
Pre-placed at the world origin, `MapOffset` = (0, 0, 0). The [Hall of Justice Lobby](Hall%20of%20Justice%20Lobby.md) sits just south of it (Z 286..623) on the same X = 0 axis, so the lobby facade is seen down Siegel Avenue.

## Layout
- Playable square X,Z in [-182, 182]. Sidewalk top Y 3.0, road Y 2.4. "North" is -Z.
- Bessolo Boulevard runs east-west along Z = 0. Siegel Avenue runs north-south along X = 0. Each road is 28 wide, with sidewalks out to 26.
- Centennial Circle roundabout at (0, 0): the island has radius 22 and holds the bronze Superman statue. The road ring runs from r 22 to r 36.
- Four 156 x 156 quadrants, each with its own buildings. Full list: [Metropolis buildings](Metropolis%20buildings.md).
- Perimeter (|coord| > 176): back walls and low arcades. The skyline ring sits beyond them.

## Spawns and boundary
- Spawns: (-152, 3, 162) and (163.6, 3, -158). Keep them as open ground. The monorail keeps at least 21 studs away from them.
- The boundary is the old Crossroads square, ±182.

## Lighting and atmosphere
Sunny warm daylight. The ad screens use LightInfluence 0 and Brightness 2.4 so they read in the sun.

## Special systems
- [Metropolis ad screens](Metropolis%20ad%20screens.md): animated Figma ads, news and ticker screens (`MetroScreens188` and `MetroScreenArt188`).
- [Monorail](Monorail.md): 4 trains and 2 stations on a loop at Y 48, about 1458 studs long.
- Building walls carry collision, doors and a destruction system. The visual meshes are CanCollide false, with invisible collision boxes taken from each builder's JSON.

## Asset folders and pipeline
`Blender/Metro186/` is built with headless Blender 4.4. Every builder works in its own subfolder, and the shared rules are in `BRIEF.md` and `LAYOUT.md`.
- `DailyPlanet/` (B1), `BuildingsEast/` (B2, B7, B8), `Facades/` (B3 to B6).
- `Ground/` (roads, plazas, collision), `CityFill/` (kit fill), `Skyline/` (backdrop ring).
- `Props/` (props and the Superman statue), `StreetLife/` (street props and parked vehicles), `Litter/` (light, clean-city dressing).
- `Signs/` and `Ads/` (old 186 ad art), `FlatArt/` (Figma flat art), `Screens188/`, `Monorail188/`.
- `tools/` holds the FBX helpers: split and merge, truth checks, material maps. `import/` holds the FBX files ready for Studio, plus `truth*.json` and `*mats.json`.
- Every FBX is exported in world position with the prefix `M186_` (or `M188_`) and embedded textures. Each object stays under 10k triangles.

## How it loads
- Always loaded. The model uses Persistent streaming (`ModelStreamingMode`), Model `LevelOfDetail` is disabled, and building meshes use RenderFidelity Precise. Owner feedback was that pop-in and blurry buildings were not acceptable.
- Matches use the placed copy in place. Metropolis is not on the dirty-map reset list (see [Map placement and loading](Map%20placement%20and%20loading.md)).

## History and known issues
- 2026-10-08: the owner asked for a COMPLETE rework: a new layout rather than dressing on top of the old Crossroads buildings. The old map is backed up as `ServerStorage.UltimateBackups.CrossroadsCity_pre186`.
- Revision 188: new animated ad screens and the monorail were added.
- 2026-10-09: textures stuck "pending review" in moderation were re-uploaded.
- Moderation: an earlier texture with a phone-number gag caused a ToS warning. Keep all map text free of links, hashtags, phone numbers and similar.

## Notes for future work
- If the map ever moves, re-run `Monorail188Server` because it applies `MapOffset` only once.
- Keep the spawns and the roundabout clear of new props.
- Check every new texture against the moderation rules before upload.

Related: [Metropolis buildings](Metropolis%20buildings.md), [Metropolis ad screens](Metropolis%20ad%20screens.md), [Monorail](Monorail.md), [Hall of Justice Lobby](Hall%20of%20Justice%20Lobby.md), [Map placement and loading](Map%20placement%20and%20loading.md), [Maps](INDEX.md)

- 2026-10-11: Removed automatic training dummy on CrossroadsCity; autonomous filler bots retained. Verified no TrainingArena and five bots before queue.


## Research session 3 — 2026-10-15

[Map detail that supports arena combat](../../90%20Research%20Archive/Campaigns/Intensive%20Research%202026-10-15/Studies/Map%20detail%20that%20supports%20arena%20combat.md) adds a future modeling/readability framework preserving the clean art-deco identity and clear spawn areas. Research only.
