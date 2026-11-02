---
title: Night lighting that stays readable
tags: [maps, lighting, night, readability, roblox, research, track-n]
date: 2026-10-25
---
# Night lighting that stays readable

## Purpose
A practical method for lighting SMASH night maps (Gotham, the Batcave, any future night variant) so they feel dark and moody while fights stay readable on phones.

## Mechanism (own words)
**The Level Design Book's darkness page**
- Night scenes in film and games are "Hollywood dark": dark in feeling, not in actual exposure.
- Pitch black just frustrates players.
- Moonlight reads as blue-ish in media even though it's really white.
- Fill should come from dim, soft, unshadowed bluish lights.
- Some shadows must still fall to true black to use the full range.
- Rim light keeps silhouettes.
- Avoid darkening with black albedo, since it ruins reuse and forces lights into over-bright ranges.
- Avoid plain blue/orange; add a third hue such as purple or yellow.
- Its Overwatch night example: the scene is actually quite bright, the dark feeling comes from contrast and specular, and characters read as dark shapes against a brighter horizon.

**Roblox controls**
- `OutdoorAmbient` lights sky-visible areas; `Ambient` lights occluded areas.
- `ColorShift_Top` and `ColorShift_Bottom` tint sun-facing and away-facing surfaces.
- `ExposureCompensation` ranges from -5 to 5, where each 1 doubles or halves exposure.
- Local lights reach 120 studs since September 2025.

## Application to Smash Universe
**Night recipe logic (values in [63](63%20Recipe%20Gotham%20night%20rain%20street.md)):**
1. **Sky brighter than the skyline.** A dark blue-violet sky with a moon, plus Atmosphere haze at 25 to 50 luma, so building silhouettes read against it. That's the "brighter horizon".
2. **Ambient low but not zero.** Ambient and OutdoorAmbient around RGB 20 to 35 with a blue bias. Pure black ambient makes unlit faces vanish on phones.
3. **Motivated pools on floors.** Street lamps as SpotLights or PointLights aimed at the ground create 30 to 60 luma floor pools in every pocket. A fighter standing in or in front of a pool gets a silhouette against it.
4. **Cool rim from the moon.** Moon direction (ClockTime near 0 and GeographicLatitude) plus ColorShift_Top in a pale cyan gives a faint edge on characters without making them glow.
5. **Specular sells "night".** EnvironmentSpecularScale about 0.4 to 0.6 and wet-looking streets add glints that read as night while the overall exposure stays watchable.
6. **Third hue.** Amber lamps plus cyan moon, plus muted violet from neon or windows.
7. **Exposure as a trim knob.** Calibrate with ExposureCompensation in steps of 0.1 to 0.2 after fixing the lights; don't use it as the main tool. Gotham currently uses -0.2.
8. **Phone check.** Test at a low graphics quality level, where shadows switch off below level 4 ([56](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md)). Night maps relying on shadows for shape fall apart there; light pools and ambient must carry the read.

## Failure checklist
- [ ] Night achieved with black textures.
- [ ] Ambient at 0, so unlit sides of heroes are invisible.
- [ ] No light pool in a pocket.
- [ ] Sky darker than the skyline, so silhouettes vanish.
- [ ] Glow added to characters.
- [ ] Only checked at maximum quality.

## Sources (what was read)
- The Level Design Book: [Lighting for darkness](https://book.leveldesignbook.com/process/lighting/darkness) (read in full) and [Lighting](https://book.leveldesignbook.com/process/lighting).
- Roblox, [Global lighting](https://create.roblox.com/docs/environment/lighting) and the [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting) (ExposureCompensation range).
- Roblox DevForum, [Extended Light Ranges](https://devforum.roblox.com/t/extended-light-ranges-doubling-the-limit-to-120/3954367).
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): shadows disabled below quality level 4.
- Vault: [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md).

## Evidence limits
- The ranges are proposals. Gotham's current look wasn't re-inspected.

## Next exercise
Screenshot Gotham at graphics quality 1, 4 and 10 from the same camera position. Compare the dummy contrast ([33](33%20Value%20structure%20fighter%20versus%20background.md)) across levels.

Related: [29 Gotham art direction](29%20Gotham%20art%20direction.md) · [45 Local lights range 120 and shadow cost](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) · [Dark-map character separation without glowing avatars](../../../14%20Studio%20Production/Knowledge/Development/World%20design/Dark-map%20character%20separation%20without%20glowing%20avatars.md) · [INDEX](INDEX.md)
