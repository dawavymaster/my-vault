> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: upgrading scripted builds (elevators) + swapping repeated props (street lamps)

Back to [[Drive Import Home]] · see [[lesson_blender_furniture_set]] · [[lesson_group_scripted_models]] · hsp_lobby (not imported)

## Elevators (Chambers): add, don't replace
- `LobbyService` drives each chamber by name (`Sign` + its Count/Status labels, `Zone` + Rumble, `InsidePoint`, `ExitPoint`, `GateSlam`), and `shakeCage` does `model:PivotTo(...)`. Rebuilding would risk breaking all of that.
- **So:** a `Detail` model **inside each Chamber**, so it shakes with the lift: rivet rows on the front columns + girder, gussets, foot bolt plates, amber neon door/sill strips, roof beacon cage + light, SpotLight on the work light, PointLight in the car bulb, a brass capacity plate, a maker's plate "HOLLOW PINES LIFT CO. · No.n", a floor stencil, yellow bollards. ~160 parts per chamber.
- The chamber pivot has identity rotation and the door is at local **+Z**. Build everything as `pivot * CFrame.new(rel)` and loop over all 4 chambers.

## Street lamps: one Blender model, reused 8×
- Blender `StreetLamp`: wood pole (tapered), guard sleeve, footing, climbing steps, pole tag, crossarm + braces, transformer can, curved arm, sculpted cobra head with fins, photocell and glowing refractor. 7.5k tris.
- Kept the old **Insulators + Wires** by putting the new crossarm at the exact old height (pole base +16.8) and axis (along the arm direction). Moved the old **SpotLight** into the new lens (Face = Bottom) and added a small glow PointLight.
- Old pole = an upright Cylinder (axis X), so base = `pos - (0, Size.X/2, 0)`. Facing = old CobraHead minus pole, flattened.
- Import the template once, then clone it per pole with `T = lookAt(base, base+fwd) * templateBase:Inverse()`.

## Computer-use gotcha
- `computer_open_application("Roblox Studio")` **opened a second Studio window** (start page) instead of focusing lobby. Click the lobby window's title bar instead, and screenshot first to see what is frontmost.
- Stale coordinates: the Station moved, so a screenshot camera at old coords ended up inside the cabin. Read live pivots first.

## Brain links
Skills: [[skill_scripting_luau]] · [[skill_building_parts]]
Related: [[f_core_scripting_patterns]] · [[f_modular_kit_trim_sheets]] · [[e_parts_transform_textures]] · [[e_material_variants_physical_props]] · [[e_cframe_positioning_patterns]] · [[h_configs_experiments]]
Linked from: [[g_developer_modules_setup]] · [[lesson_lift_rebuild]]
