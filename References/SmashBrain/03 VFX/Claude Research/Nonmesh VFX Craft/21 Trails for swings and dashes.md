---
title: Trails for swings and dashes
tags: [vfx, roblox, trail, motion]
date: 2026-10-25
---
# Trails for swings and dashes

## Purpose
Use Trails to record motion paths (fist arcs, kicks, weapon swings, dashes, flight) with clean starts, tapering tails and no leftover ribbons.

## Mechanism (own words), from the official reference
- A Trail draws a ribbon between the paths of **Attachment0** and **Attachment1** as they move. Their separation sets the width.
- `Lifetime` (0.01-20 s, default 2) is how long each segment lives. Changing it retroactively affects existing segments.
- `Color` and `Transparency` are sequences over each **segment's age** (key 0 = newest, key 1 = about to die).
- `WidthScale` (0-1 multiplier over age) narrows the ribbon toward the tail, centred between the attachments.
- `MinLength`: no new segment until an attachment moves at least that far; the current segment's endpoints follow the attachments. `MaxLength`: oldest segments are erased past that length (0 = unlimited).
- `FaceCamera`, `LightEmission`, `LightInfluence`, `Brightness` and `TextureMode`/`TextureLength` work as on Beams.
- `Enabled` false stops new segments but lets old ones expire. **`Clear()`** removes them instantly; call it before re-enabling at a new location (after a teleport, for example) so the trail doesn't stretch across the map.

## Roblox recipe
| Use | Attachment spacing | Lifetime | WidthScale | Transparency | Other |
|---|---|---|---|---|---|
| Jab smear | 0.5-0.7 across the fist | 0.08 | (0,1) → (1,0.1) | (0,0.1) → (1,1) | enable 0.05 s pre-contact, disable +0.03 s |
| Haymaker arc | 1.0 along the forearm | 0.15 | (0,1) → (1,0) | (0,0) → (0.5,0.4) → (1,1) | LightEmission 0.7, Brightness 2 |
| Dash body wake | 2.5 (shoulder-height pair across the torso) | 0.2-0.3 | (0,1) → (1,0.3) | (0,0.3) → (1,1) | MaxLength 18 |
| Flight contrail | 0.3 at feet or hands | 0.5-0.8 | (0,0.6) → (1,0) | (0,0.4) → (1,1) | MinLength 0.3 |
| Glide air streams (Batman) | 0.15 at the cape tips | 0.35 | (0,1) → (1,0) | (0,0.5) → (1,1) | white, LightEmission 0.3 |

Texture: a soft horizontal gradient strip (bright edge on one side gives a "blade" leading edge); TextureMode Stretch with TextureLength 1 so it doesn't repeat.

## Failure checklist
- Trail left Enabled through idle, drawing a permanent smear.
- No `Clear()` before a teleport or respawn (a ribbon across the map).
- Attachments too close together, so it reads as a thin line; too far apart, so it reads as a sheet.
- Lifetime over 0.2 s on an M1, hiding the next pose.
- FaceCamera false on a horizontal swing seen edge-on from the player camera (the ribbon vanishes). Test both settings.
- Trails on a Flash dash used as avatar copies (owner rule against avatar copies).

## Sources
- Roblox Trail reference, local import `.../reference/engine/classes/Trail.md`: Lifetime range and default, retroactive lifetime, MinLength and MaxLength, WidthScale, Enabled versus Clear. Online: https://create.roblox.com/docs/reference/engine/classes/Trail
- [Game Developer: improving combat impact](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games): read; trails join the frames of fast swings.
- Vault: [Trails preserve history until the lifecycle clears it](../../Non-mesh%20Production/Engine%20and%20Lifecycle/03%20Trails%20preserve%20history%20until%20the%20lifecycle%20clears%20it.md); Batman glide owner line 2026-10-24 in [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
The values are proposals for R6 scale; nothing was tested in Studio in this track.

## Next test
Record a haymaker with trail lifetime 0.1, 0.15 and 0.25 from the player camera and pick the shortest that still shows the full arc.

Related: [Track index](INDEX.md) · [Speed lines and smears](10%20Speed%20lines%20smears%20and%20directional%20streaks.md) · [Speed dash trail recipe](34%20Recipe%20speed%20dash%20trail.md)
