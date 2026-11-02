> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags: [second-brain, art-assets, reference]
created: 2026-10-23
---
# Art - Color Theory for Games

**Use this for:** choosing palettes for UI, icons and environments that read clearly and set the mood.

Back to [[Art and Assets Home]] · Related: Skill - Logo and Graphic Design · Skill - Game Design · Extras - Color Theory

## What Roblox's docs say
- **Attention:** bright colors grab attention more than dull ones. Use vivid colors for key text and buttons, and muted ones for less important items.
- **Visual language:** related things share a palette (e.g. a green Health stat everywhere). Gray = unavailable. Write it down in a style guide.
- **Legibility:** headings in colors that contrast well with the background.
- **Icons and mood:** bright, saturated = fantasy or dreamy; muted, low saturation = somber or moody; heavy contrast and color balance = horror.
- **Environment mood tools:** `Lighting.OutdoorAmbient` (warm mornings and evenings, cool nights), `Atmosphere.Color`/`Haze`, `ColorCorrectionEffect` (Saturation, Contrast, TintColor), `ColorGradingEffect` Retro preset.

## General color theory (common art practice, not from Roblox docs)
- **Value first:** make sure things read in grayscale before adding color. Check by setting `ColorCorrectionEffect.Saturation` to -1 (fully desaturated) while you test.
- **Harmonies:** complementary (opposite on the color wheel; strong contrast for "click me"), analogous (neighboring colors; calm scenes), triadic (playful).
- **60-30-10** split (main / secondary / accent) is a common interior and UI rule of thumb. It's a convention, not a Roblox rule.
- **Warm = near and active, cool = far and calm.** Use warm accents for pickups and goals, and cooler backgrounds.
- **Color-blind safety:** don't use color as the *only* signal. Add icons or shapes too (e.g. red/green status).
- `SurfaceAppearance.Color` tinting multiplies the color map, so near-white maps give you cheap color variants (from the PBR docs).

## Sources (checked 2026-10-23)
- https://create.roblox.com/docs/production/game-design/ui-ux-design
- https://create.roblox.com/docs/production/publishing/experience-icons
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/environment/post-processing-effects
- https://create.roblox.com/docs/reference/engine/classes/ColorCorrectionEffect (Saturation -1 = fully desaturated)
- https://create.roblox.com/docs/art/modeling/surface-appearance
- The general color theory section has no Roblox or Blender docs source, so treat it as common practice.
