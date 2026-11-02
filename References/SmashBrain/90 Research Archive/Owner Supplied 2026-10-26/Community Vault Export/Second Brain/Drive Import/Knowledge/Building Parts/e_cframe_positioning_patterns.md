> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (brain/building_parts), imported 2026-10-23, scrubbed"
---
# CFrame Positioning Patterns
Skills: [[skill_building_parts]] (+ [[skill_scripting_luau]], [[skill_roblox_api]])
Source: `roblox-docs/modeling/cframes`
- Strict position: `part.CFrame = CFrame.new(x,y,z)` resets rotation; set `part.Position` to move but keep rotation.
- Strict rotation: `CFrame.new(pos) * CFrame.Angles(math.rad(rx), math.rad(ry), math.rad(rz))`.
- Face a target (front face points at it): `CFrame.lookAt(part.Position, target.Position)`; Front = -Z (LookVector).
- Top face pointing: build lookAt, then multiply by `CFrame.Angles(-math.rad(90),0,0)` so +Y aims at the target.
- Offset relative to another part: `other.CFrame * CFrame.new(0,3,0)` = 3 studs above in OTHER's local space (follows its rotation).
- Self offset/rotate in local space: `part.CFrame = part.CFrame * CFrame.new(0,0,-5)` / `* CFrame.Angles(...)`; world-space move = `+ Vector3`.
- Lerp between two CFrames: `a:Lerp(b, 0.5)` gives midpoint position + blended rotation (good for doors, cameras; use TweenService for timed motion).
- HSP: use relative offsets for prop kits (lantern on post, sign on wall) so they stay attached when rotated.
Related: [[lesson_group_scripted_models]] · [[e_assemblies_constraints_collisions]]
Used in: [[lesson_catalog_accessory_as_prop]] · [[lesson_cut_wall_openings]] · [[lesson_string_light_cord]] · [[lesson_upgrade_scripted_models]] · [[lesson_window_needs_hole]]
Linked from: [[e_parts_transform_textures]] · [[i_camera_settings_scripting]] · [[i_models_primarypart_pivot]] · [[n_camera_scripting_rules]]
