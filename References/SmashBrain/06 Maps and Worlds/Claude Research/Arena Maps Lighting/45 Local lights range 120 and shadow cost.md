---
title: Local lights - range 120 and shadow cost
tags: [roblox, lighting, pointlight, spotlight, surfacelight, performance, research, track-n]
date: 2026-10-25
---
# Local lights: range 120 and shadow cost

## Purpose
Choose and configure PointLights, SpotLights and SurfaceLights for SMASH maps using the current engine limits. Roblox doubled the maximum light range in September 2025, which changes how many lights a map needs.

## Mechanism (own words)
**Light types (Roblox light sources guide)**
- **PointLight:** shines in all directions from a point. Use it for bulbs, torches and fireballs. Parenting to an Attachment is recommended.
- **SpotLight:** a cone with `Face` and `Angle` up to 180. Use it for street lamps, flashlights and headlights.
- **SurfaceLight:** emits from a whole part face, with `Angle` from 0 (straight out) to 180. Use it for screens, signs, billboards and fluorescent panels.
- **Shared properties:** `Color`, `Brightness` (strongest at the centre, but it never extends the range), `Shadows`, `Range`.
- Studio's Show Light Guides setting draws each light's cone and reach.

**Range limit**
- On 2025-09-23 Roblox raised the cap for all three types from **60 to 120 studs**.
- Cost rises steeply with range, so 120 was chosen as a balance.
- One 120 light can replace four 60 lights over the same area. Their racing-template example went from 20 lights to 5.
- Breaking change: scripts that set Range above 60 were silently capped before, and now take effect up to 120. Search projects for `.Range`.
- The API notes the old `ExtendLightRangeTo120` property is now unused and Range is always clamped to 120.

**Cost (Roblox's improve-performance guide)**
- Shadow-casting lights, and lots of small parts in shadows, are expensive.
- Disable `Shadows` on lights that don't need them.
- Limit range and angle, and use fewer lights.
- Switch off lights out of range or room by room indoors.
- Shadows degrade with quality level and are off below level 4.
- MicroProfiler scopes `computeLightingPerform`, `LightGridCPU` and `ShadowMapSystem` show the cost.

## Application to Smash Universe
1. **Audit `.Range` in SMASH scripts.** Gotham street lights "range capped at 60" may be set by a script to values above 60, which now actually apply and could double their cost and brightness spill. Search before any lighting work. This is a regression risk the announcement explicitly warns about.
2. **Fewer, bigger lights:** a Gotham pocket lit by 3 to 4 SpotLights at range 80 to 120 instead of 10 to 12 PointLights at 40 to 60.
3. **Shadows budget (proposal):** at most 4 shadow-casting local lights visible from any pocket, and none on decorative signs, windows or neon. Key pocket lamps may cast shadows; everything else is `Shadows = false`.
4. **Type by job:**
   - SpotLight pointed down for floor pools (Gotham lamps, Hall of Justice downlights).
   - SurfaceLight on screens and signs, which may be shadowless (Metropolis ads).
   - PointLight on Attachments for fire and flicker (Kahndaq braziers, range 16 to 24).
5. **Motivated only:** every light sits on a visible fixture mesh ([36](36%20Lighting%20passes%20and%20D6%20strategies%20for%20arenas.md)).
6. **VFX lights:** brief impact PointLights (track D26: range 12 to 18, 0.15 s) add up during 6-player fights. Keep them shadowless and capped at one per effect.

## Failure checklist
- [ ] Scripts setting Range > 60 that now overshoot after the 2025 change.
- [ ] Shadows on decorative or neon lights.
- [ ] More than 4 shadowed lights visible from a pocket.
- [ ] Unmotivated lights floating with no fixture.
- [ ] Night maps unreadable when shadows switch off at low quality.
- [ ] VFX lights casting shadows.

## Sources (what was read)
- Roblox, [Light sources](https://create.roblox.com/docs/effects/light-sources): read in full.
- Roblox DevForum, [Extended Light Ranges: Doubling the Limit to 120](https://devforum.roblox.com/t/extended-light-ranges-doubling-the-limit-to-120/3954367): official, first post read (2025-09-23).
- Roblox, [Lighting API](https://create.roblox.com/docs/reference/engine/classes/Lighting): the ExtendLightRangeTo120 summary.
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): rendering section, shadow mitigation, MicroProfiler scopes.
- Vault: [Gotham City](../../SMASH%20Maps/Gotham%20City.md), [D26](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/26%20Lights%20post-processing%20and%20camera%20effects.md).

## Evidence limits
- Gotham's actual light-range script values weren't read.
- The shadow budget of 4 is a proposal and needs MicroProfiler validation on a phone.

## Next exercise
Read-only script search across the place for `.Range =` and list every hit with its value and map.

Related: [56 Shadow and light budgets](56%20Shadow%20and%20light%20budgets%20across%20quality%20levels.md) · [35 Night lighting that stays readable](35%20Night%20lighting%20that%20stays%20readable.md) · [63 Recipe Gotham](63%20Recipe%20Gotham%20night%20rain%20street.md) · [INDEX](INDEX.md)
