---
title: Studio building tools for maps
tags: [roblox, tools, studio, plugins, terrain, workflow, research, track-n]
date: 2026-10-25
---
# Studio building tools for maps

## Purpose
A map-focused tool guide: which built-in Studio tools and existing plugin notes to use at each map-building step, and how they fit the owner's required-tools rule (Blender for models, Figma for flat art). It points to track C rather than repeating plugin reviews.

## Mechanism (own words)
**Built-in Studio tools (from Roblox docs read this session)**
- **Transform snapping:** the move/scale increment in studs and the rotate increment in degrees, set in the toolbar. Hold Shift to toggle while dragging. Shift+2 jumps to the move/scale increment field and Alt+R to the rotate increment field. Dragging a part by its pivot soft-snaps to nearby surfaces and edges. T and R rotate 90 degrees while cursor-dragging.
- **Pivot tools:** edit pivots so modular pieces snap predictably (the modular tutorial's key point).
- **Material widget and Material Manager:** apply materials and variants; paint-tool mode.
- **Material Generator:** text-to-material variants ([48](48%20MaterialVariants%20overrides%20and%20Material%20Generator.md)).
- **Terrain Editor:** generate, import heightmap and colormap, select, transform, fill and replace, sea level, and the draw/sculpt/smooth/flatten/paint brushes ([49](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md)). Terrain Materials Manager with Expanded Terrain.
- **Importer:** brings FBX or OBJ in as a Model with MeshParts. SMASH vault gotcha: it rescales and rotates, so apply `truth.json` sizes after import.
- **Packages:** reusable, versioned, auto-updating assets ([61](61%20Packages%20as%20the%20map%20asset%20backbone.md)).
- **Show Light Guides** (Studio setting): see light cones and ranges.
- **Wind Direction widget:** tune global wind.
- **Visualization options:** SLIM tint modes for LOD debugging.
- **Scene Analysis and the MicroProfiler:** cost checks ([57](57%20Map%20performance%20measurement%20protocol.md)).
- **Editor Quality Level:** set it to max to preview post-effects and water accurately.

**Plugin reviews already in the vault (track C)**
- [21 stravant building suite: ResizeAlign, GapFill, Model Reflect, Redupe](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/21%20stravant%20building%20suite%20-%20ResizeAlign%20GapFill%20Model%20Reflect%20Redupe.md)
- [22 Archimedes, F3X, Studio Build Suite and Brushtool](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/22%20Archimedes%20F3X%20Studio%20Build%20Suite%20and%20Brushtool.md)
- [26 Plugin trust: paid clones and fake scanners](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/26%20Plugin%20trust%20-%20paid%20clones%20and%20fake%20anti-backdoor%20scanners.md)

**MCP map tools exposed in this Claude session (exposed, not tested here)**
- The roblox-studio plugin offers `map_create_blockout`, `map_apply_scene_spec`, `map_refine_visuals`, `map_validate`, `map_readiness_check`, `terrain_generate` and `studio_visual_probe`.
- They're listed as available tools. Nothing in this session shows how reliable they are, and track C's rules apply: installed ≠ configured ≠ tested.

## Application to Smash Universe
| Map step | Primary tool | Helpers |
|---|---|---|
| Layout and bubbles | Figma (required flat-art tool) | — |
| Blockout | Studio parts in a **scratch place**, snapping at 2 or 4 studs, grid MaterialVariant | ResizeAlign, GapFill (C21) to close gaps fast; Model Reflect for symmetric layouts |
| Terrain backdrop | Terrain Editor Import (heightmap from Blender) + Smooth and Paint brushes | — |
| Models | **Blender** (required), headless builders per job folder | — |
| Import | Studio Importer, then `truth.json` correction | the vault's import sanity checks (track F 32) |
| Dressing | Studio placement from a layout JSON; Brushtool (C22) for scattering rocks and debris on terrain, with a reviewed density | Redupe for repeating along paths |
| Materials | Material Manager, Material Generator | — |
| Lighting | Lighting service + zone preset data ([69](69%20Lighting%20preset%20as%20data%20and%20audit%20script.md)), Show Light Guides | — |
| QA | Scene Analysis, MicroProfiler, Render stats, SLIM tints | read-only audit scripts |

**Rules:**
- Plugins only from verified authors per C26. Never paid clones.
- Studio work in the live place follows the hard rules: back up scripts, never save or publish (the owner does), don't fight the owner for the mouse.
- MCP map generators may help blockouts in a scratch place. Their output is a draft that still needs the metrics, layout and art pipeline, and Blender for final models.

## Failure checklist
- [ ] Building blockouts directly in the live place.
- [ ] Final map art made with Studio parts instead of Blender meshes (breaks the owner tool rule).
- [ ] An unverified plugin installed.
- [ ] Imported FBX left at the importer's wrong scale or rotation.
- [ ] MCP-generated geometry shipped without review.

## Sources (what was read)
- Roblox docs: [Parts](https://create.roblox.com/docs/parts) (snapping, move/scale/rotate tools), [Assemble modular environments](https://create.roblox.com/docs/tutorials/use-case-tutorials/modeling/assemble-modular-environments) (pivots, snapping), [Environmental terrain](https://create.roblox.com/docs/parts/terrain), [Material Generator](https://create.roblox.com/docs/studio/material-generator), [Light sources](https://create.roblox.com/docs/effects/light-sources) (light guides), [Global wind](https://create.roblox.com/docs/environment/global-wind) (widget), [SLIM](https://create.roblox.com/docs/workspace/streaming/slim) (tint modes).
- Vault: track C notes 21, 22 and 26; [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md); [Required tools per job](../../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md).
- The MCP tool names come from this session's available tool list; they weren't invoked.

## Evidence limits
- No tool was run. The MCP map tools are untested.

## Next exercise
In a scratch place, time one 120×120 blockout built by hand with snapping vs with `map_create_blockout` (if the owner allows the test). Compare the result against note 03 metrics.

Related: [17 Layout process](17%20Layout%20process%20from%20parti%20to%20blockout.md) · [58 Modular kit design](58%20Modular%20kit%20design%20for%20Roblox%20maps.md) · [49 Terrain Editor](49%20Terrain%20Editor%20and%20Expanded%20Terrain.md) · [INDEX](INDEX.md)
