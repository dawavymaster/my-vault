---
title: Sky, skybox and celestial bodies
tags: [roblox, lighting, sky, skybox, moderation, research, track-n]
date: 2026-10-25
---
# Sky, skybox and celestial bodies

## Purpose
Choose and build skies for each SMASH map. The sky is the farthest layer, the compass (sun or moon) and a big part of the mood, and it must pass moderation.

## Mechanism (own words)
**Skybox construction**
- A `Sky` object in `Lighting` holds six images (Bk, Dn, Ft, Lf, Rt, Up) that fold into a seamless cube.
- Newer Content-type equivalents also exist, e.g. `SkyboxBackContent`.
- Every edge must line up with its neighbours, or the cube shows.

**Celestial bodies**
- The sun, moon and stars rise and set with ClockTime.
- `SunTextureId` sets the sun image and `SunAngularSize` its size.
- `MoonTextureId` sets the moon image and `MoonAngularSize` its size (default 11, clamped to 0 to 60).
- `StarCount` sets how many stars show.
- `CelestialBodiesShown` toggles all of them. Setting a sun or moon size to 0 hides just that body.

**Orientation**
- `SkyboxOrientation` rotates the cube, applied Y, then X, then Z. The docs show a slow spin around Y with a fixed tilt.

**Other uses**
- The Sky also acts as the reflection cubemap in ViewportFrames.
- The sky's brightness feeds environment lighting when EnvironmentDiffuse and Specular scales are up ([46](46%20Environment%20diffuse%20and%20specular%20scale.md)).

## Application to Smash Universe
| Map | Sky choice (proposal) | Celestial | Orientation |
|---|---|---|---|
| Metropolis | bright blue with scattered cumulus (skybox or default sky plus dynamic Clouds) | sun shown, default size | rotate so the sun sits behind and to the side of the Daily Planet from the main approach |
| Gotham | dark blue-violet, overcast, faint city glow at the horizon | moon shown, MoonAngularSize 14 to 18 (bigger, stylised), StarCount 0 (city glow hides stars) | moon placed so it backlights the skyline, not straight above |
| Kahndaq | warm dusk gradient, sun low in the west | sun shown, SunAngularSize 21 to 25 (larger reads as "sunset") | aligned with the Sphinx facing west |
| Watchtower | custom space skybox with the Earth and stars | sun shown, StarCount high (3000 or more) or stars baked into the skybox | Earth aligned below the deck horizon |
| Themyscira | clear Mediterranean blue, light haze at the horizon | sun shown | — |

**Rules:**
1. **Moderation:** skybox images are textures and the same rules apply. No text, logos with URLs, hashtags or phone numbers. Even a generated "city skyline" can include billboard text, so inspect at full resolution before upload. Imports upload textures even when they fail.
2. **Seams:** check all 6 faces from a roof looking up and at the horizon.
3. **Horizon:** the skybox's horizon line must sit at or below the barrier backdrop. If geometry ends above the skybox horizon, the void shows ([10](10%20Edges%20boundaries%20and%20out-of-bounds.md)).
4. **Resolution vs memory:** six large images cost texture memory on phones. Use the smallest size that holds up on screen (Duvall's advice on shrinking texture maps applies).
5. **Sun as compass:** keep the sun direction fixed per map ([15](15%20Landmarks%20callouts%20and%20orientation.md)).
6. **Per-map swap:** map zones swap the Sky's textures or parent a different Sky client-side ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)). Keep only one active Sky in Lighting at a time.

## Failure checklist
- [ ] Text or logos visible in a skybox face.
- [ ] Visible cube seams.
- [ ] Skybox horizon above the backdrop geometry, so void shows.
- [ ] Two Sky objects active at once.
- [ ] The sun placed straight down a main lane (glare).
- [ ] Huge skybox textures on every map, wasting mobile memory.

## Sources (what was read)
- Roblox, [Skyboxes](https://create.roblox.com/docs/environment/skybox): read in full.
- Roblox, [Sky API](https://create.roblox.com/docs/reference/engine/classes/Sky): property list and summaries.
- Roblox, [Materialize the world](https://create.roblox.com/docs/resources/the-mystery-of-duvall-drive/materialize-the-world): texture size reduction.
- Vault: [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) (moderation), [Egyptian Village](../../SMASH%20Maps/Egyptian%20Village.md) (sun west at 16.4).

## Evidence limits
- The current skyboxes per map weren't inspected.
- The angular size values are aesthetic proposals.

## Next exercise
List which Sky each map override uses today (read-only), with a screenshot of each face. Run a moderation check on each.

Related: [39 Atmosphere recipes](39%20Atmosphere%20recipes.md) · [41 Dynamic clouds and global wind](41%20Dynamic%20clouds%20and%20global%20wind.md) · [31 Space and orbital art direction](31%20Space%20and%20orbital%20art%20direction.md) · [INDEX](INDEX.md)
