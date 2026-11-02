---
title: Environment diffuse and specular scale
tags: [roblox, lighting, pbr, reflections, environment, research, track-n]
date: 2026-10-25
---
# Environment diffuse and specular scale

## Purpose
Tune the two image-based lighting controls that make PBR materials such as bronze trim, glass, wet asphalt and space-station metal look right in SMASH. Wrong values make metal look like grey plastic, or make whole scenes glow.

## Mechanism (own words)
- **`EnvironmentDiffuseScale`** (default 0 per the API doc) takes ambient light from the environment (sky, time of day). It's like Ambient and OutdoorAmbient, but it changes with the sky. When you raise it, lower Ambient and OutdoorAmbient to compensate. Roblox's example shows a ramen-shop kitchen lit more naturally from outside.
- **`EnvironmentSpecularScale`** (default 0 per the API doc) takes specular reflections from the environment. Near 1, smooth objects reflect their surroundings and metal looks realistic.
- **Metalness.** In PBR, metalness maps mark metal areas, and metals reflect light only in their own colour. That's why metal looks dull and dark when environment specular is 0: nothing gives it something to reflect.
- **Night and wetness.** The Level Design Book notes that what makes a night scene *feel* dark is often contrast plus specular highlights, not low exposure.

## Application to Smash Universe
**Recommended values (proposal; see the table in [38](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md)):**

| Map | Diffuse | Specular | Ambient adjustment | Reason |
|---|---|---|---|---|
| Metropolis | 0.5 | 0.7 | lower Ambient about 15 % vs no-env | bronze trims and teal glass need reflections |
| Gotham | 0.25 | 0.5 | Ambient stays low (20 to 30) | wet street glints sell night; more makes the floor sparkle (the Batcave brief chose 0.5) |
| Kahndaq | 0.45 | 0.4 | warm Ambient slightly lower | mostly matte stone; the little metal (pans, rare gold) still reads |
| Watchtower | 0.3 | 0.9 | cool Ambient | brushed metal deck; space dark reflections |
| Batcave | 0.25 | 0.5 (0.35 at Low) | from the existing brief | |
| Hall of Justice lobby | 0.5 | 0.6 | soft | marble and gold statues |

**Rules:**
1. Raise environment scales first, then lower Ambient until the floor bands ([33](33%20Value%20structure%20fighter%20versus%20background.md)) are met again.
2. Every metal material (MaterialVariant or SurfaceAppearance with a metalness map) is checked with specular at least 0.5. Below that it reads as dark plastic.
3. Glass and polished floors: high specular plus a low-roughness map produces mirror streaks. Keep roughness at least 0.15 on large floors so reflections don't become a second, distracting scene.
4. Space and interiors: env lighting comes from the Sky, so a black space skybox gives dark reflections. That's realistic but can look flat. A few bright panels or SurfaceLights give metal something to catch.
5. The lobby and arena share these global properties, so the client zone override must set them per area ([50](50%20Per-map%20lighting%20zones%20and%20client%20overrides.md)).

## Failure checklist
- [ ] Specular at 0, with bronze and steel looking like plastic.
- [ ] Diffuse raised with Ambient unchanged, so the scene washes out.
- [ ] Mirror-like floors reflecting neon into fight lanes.
- [ ] Env scales differing between the lobby and arenas because the override forgot them.
- [ ] Metal assets judged in Studio with different scales from the live preset.

## Sources (what was read)
- Roblox, [Global lighting](https://create.roblox.com/docs/environment/lighting): EnvironmentDiffuseScale and EnvironmentSpecularScale sections.
- Roblox, [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting): defaults of 0 and the advice to lower Ambient.
- Roblox, [MaterialVariant API](https://create.roblox.com/docs/reference/engine/classes/MaterialVariant) and [SurfaceAppearance API](https://create.roblox.com/docs/reference/engine/classes/SurfaceAppearance): metalness behaviour.
- The Level Design Book, [Lighting for darkness](https://book.leveldesignbook.com/process/lighting/darkness): specular at night.
- Vault: [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md).

## Evidence limits
- The current per-map env scales weren't read.
- The values are proposals.

## Next exercise
On a scratch copy, compare a bronze trim and a glass window at specular 0, 0.5 and 1 under the Metropolis preset, and pick the lowest value where the bronze reads as metal.

Related: [47 SurfaceAppearance PBR emissive and trim sheets](47%20SurfaceAppearance%20PBR%20emissive%20and%20trim%20sheets.md) · [38 Lighting service properties](38%20Lighting%20service%20properties%20with%20SMASH%20ranges.md) · [INDEX](INDEX.md)
