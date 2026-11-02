---
title: Shadow and light budgets across quality levels
tags: [roblox, performance, shadows, quality-levels, mobile, research, track-n]
date: 2026-10-25
---
# Shadow and light budgets across quality levels

## Purpose
Make sure SMASH maps look intentional at every Roblox graphics quality level. Phones and the frame-rate manager lower quality automatically, and some lighting features vanish at low levels.

## Mechanism (own words)
**What happens as quality drops**
- Roblox lowers shadow quality as the client's graphics quality drops, and **turns shadows off entirely below quality level 4**.
- With `PrioritizeLightingQuality` enabled, lighting and shading are kept longer and view distance is cut first. Disabled, lighting degrades first.
- Effects such as SunRays and DepthOfField may not render on low-end devices. Bloom and other post-effects vary with quality.

**Making shadows more likely to stay on (the docs)**
- `CastShadow` off on small or far parts.
- Shadows off on moving objects where possible.
- `Light.Shadows` off where not needed.
- Limited light range and angle; fewer lights.
- Lights switched off out of range or per room.

**Profiling**
- MicroProfiler scopes `computeLightingPerform`, `LightGridCPU` and `ShadowMapSystem`.
- Measure in the real client: Studio inflates numbers.
- For frame-rate checks, set graphics to manual maximum to remove the frame-rate manager's effect, then test at fixed lower levels for the low-end picture.

## Application to Smash Universe
**Three quality tiers to design for (proposal):**

| Tier | Roblox quality | What survives | Map must still provide |
|---|---|---|---|
| High | 8 to 10 | everything: shadows, post, local lights, SunRays | the full art direction |
| Mid | 4 to 7 | shadows (reduced), local lights, most post | readable pockets, landmarks |
| Low | 1 to 3 | **no shadows**, simplified lights, maybe no SunRays or DoF | pockets readable through **light pools, ambient and material value alone** |

**Budgets (proposal):**
- Shadow-casting local lights visible from any pocket: ≤ 4 (note 45).
- Total local lights in view: ≤ 25 on light maps, ≤ 40 on night maps, all shadowless except the ≤ 4.
- CastShadow off on props under about 3 studs and on everything beyond about 150 studs.
- Moving map elements (monorail trains, crane, doors): CastShadow off, or only the large train body casting.
- Hero VFX lights: shadowless, short-lived (D26).

**Low-tier design checks:**
1. Gotham and the Batcave at Low: do black costumes still separate? If not, raise pocket floor value or ambient a little. Never add character glow.
2. Metropolis at Low: losing building shadows flattens depth. Atmosphere haze plus material contrast (stone vs glass) must carry it.
3. A lighting preset (note 69) can include optional low-tier tweaks, such as a slightly higher Ambient when the client detects low quality. The Batcave brief already does this (Ambient raised for Low). Detection uses `UserGameSettings().SavedQualityLevel` on the client; verify the API before relying on it.

**The `PrioritizeLightingQuality` trade-off.** True keeps shadows longer but shortens view distance on weak devices. That may show distant buildings popping, against the owner's complete-world rule. Test on a low-end phone and present both to the owner ([37](37%20Unified%20Lighting%20LightingStyle%20and%20PrioritizeLightingQuality.md)).

## Failure checklist
- [ ] Maps only ever judged at maximum quality.
- [ ] Night maps unreadable when shadows switch off.
- [ ] Shadows on every decorative light.
- [ ] Moving trains and cranes casting shadows.
- [ ] Frame-rate measured in Studio instead of the client.
- [ ] Low-tier tweaks that change gameplay visibility unfairly between players. Keep them small.

## Sources (what was read)
- Roblox, [Improve performance](https://create.roblox.com/docs/performance-optimization/improve): shadow mitigation, quality below 4, MicroProfiler scopes.
- Roblox, [Identify performance issues](https://create.roblox.com/docs/performance-optimization/identify): client compute, quality setting for testing.
- Roblox DevForum, [Unified Lighting announcement](https://devforum.roblox.com/t/let-there-be-unified-light-unified-lighting-is-fully-live/3401512): PrioritizeLightingQuality semantics.
- Roblox, [SunRaysEffect](https://create.roblox.com/docs/reference/engine/classes/SunRaysEffect) and [DepthOfFieldEffect](https://create.roblox.com/docs/reference/engine/classes/DepthOfFieldEffect) APIs: low-end caveats.
- Vault: [Batcave lighting brief](../../SMASH%20Maps/Batcave/07%20Lighting,%20atmosphere,%20colour%20script%20and%20audio.md) (High/Medium vs Low values).

## Evidence limits
- The budgets are proposals.
- The quality-detection API was named from memory and not re-verified in this session. Check it before use.

## Next exercise
Capture the same 8 gameplay views per map at quality 2, 5 and 10. Lay them side by side and mark every pocket that loses readability at quality 2.

Related: [45 Local lights](45%20Local%20lights%20range%20120%20and%20shadow%20cost.md) · [57 Map performance measurement protocol](57%20Map%20performance%20measurement%20protocol.md) · [35 Night lighting](35%20Night%20lighting%20that%20stays%20readable.md) · [INDEX](INDEX.md)
