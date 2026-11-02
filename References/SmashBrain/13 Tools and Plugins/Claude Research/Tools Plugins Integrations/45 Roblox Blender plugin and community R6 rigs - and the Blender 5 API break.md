---
title: "Roblox Blender plugin and community R6 rigs - and the Blender 5 API break"
tags: [tools, research, campaign-2026-10-25, blender, roblox, export, rig]
date: 2026-10-25
---

# Roblox Blender plugin and community R6 rigs - and the Blender 5 API break

Related: [Track C index](INDEX.md) · [Top 15 candidates](00%20Top%2015%20integration%20candidates.md) · [What not to add](00%20What%20we%20should%20NOT%20add.md) · [Prior tool expansion](../../../90%20Research%20Archive/Campaigns/Tool%20and%20Integration%20Expansion%202026-10-24/INDEX.md)

## What it does
- **Roblox Blender Plugin** (official): uploads selected Blender meshes and models to Roblox through Open Cloud. After about 2.5 years dormant it got **v1.0.5 on 2026-04-20**. It does not export animations or rigs, needs Blender 3.2+, and states no 4.x/5.x support.
- **Community R6 rigs:** RBX Toolbox (free, UGC-focused, v7.10); Roblox Rigs Suite (paid, Gumroad); "R6 IK + FK Blender Rig" (DevForum 3586405, Blender 4.3+). The official Blender extension platform has **no R6 rig extension**.
- **Blender 5.0** removed the legacy `action.fcurves`/groups Python API (slotted actions), so older exporters and scripts may break.

## Source, version and date seen
| Source | Version / state | Date seen |
| --- | --- | --- |
| [Roblox/roblox-blender-plugin](https://github.com/Roblox/roblox-blender-plugin) | v1.0.5 (2026-04-20) | 2026-10-25 |
| [Roblox export requirements](https://create.roblox.com/docs/art/modeling/export-requirements) | docs | 2026-10-25 |
| [R6 IK+FK rig thread](https://devforum.roblox.com/t/3586405) | community | 2026-10-25 |

## Maintenance, license and cost
- Plugin: MIT, free. It needs an Open Cloud key with asset upload permission, which means uploads happen under the owner's account.
- Community rigs: licences unaudited.

## How it plugs into SMASH
1. **Existing route:** the `smash-blender-reference` skill and `Blender/SmashProductionToolkit` already cover FBX export. Roblox's documented FBX settings are Apply Scalings set to "FBX Unit Scale", Add Leaf Bones off, Bake Animation on, Simplify 0.
2. **Upload plugin:** speeds up iteration on props (Blender straight to the asset). Uploading is an owner-approved action each time, and every upload is moderated. Never put text in textures.
3. **R6 IK+FK rig:** a candidate *animation-reference* rig for Blender cutscene blocking, after a licence check. Eclipse remains the authoring tool.

## Risks
- Upload key scope.
- Moderation strikes.
- Unaudited rig licences.
- A Blender 5 upgrade breaking toolkit scripts.

## Verdict
**pilot** the upload plugin (prop iteration only). **skip** paid rig suites.

## Destination witness (prove before adopting)
Upload one disposable prop through the plugin with a key scoped to asset upload only. Pass when it appears as private in the owner's inventory, inserts at correct scale via `insert_asset`, and passes moderation.

Evidence level: primary pages were read on 2026-10-25 through web fetches by this research track (some via the Roblox store/economy APIs that feed listings). Nothing was installed, purchased, signed up for or run in Studio or Blender. Facts marked unverified were not confirmed at a primary source.
