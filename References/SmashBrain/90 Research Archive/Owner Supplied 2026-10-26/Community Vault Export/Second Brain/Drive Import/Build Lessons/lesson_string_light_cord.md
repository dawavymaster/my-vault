> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Lesson: making props read as a string of lights

Back to [[Drive Import Home]] · see [[lesson_mesh_clone_on_many]] · [[lesson_light_brightness_scale]]

- **What happened:** pumpkins sat on the bulbs, but with no visible cord they looked like floating pumpkins, not string lights.
- **Fix (model `Lamps.PumpkinString`):**
  - A small green **socket** cylinder (0.16 × 0.13) on top of each pumpkin.
  - A black **cord** (0.05 cylinder) linking the sockets in order. Order = start at one end (smallest x+z), then always go to the nearest unused one. Only link if closer than 6 studs, so separate strands don't join.
  - Each link **sags**: two cylinders via a midpoint dropped `min(0.35, dist × 0.12)`.
  - Cylinder from a to b: `CFrame.lookAt(mid, b) * CFrame.Angles(0, rad(90), 0)` with Size `(dist, d, d)` (cylinder axis = X).
- **Next time:** anything "on a string" needs the string + attachment point drawn, not just the items. Screenshot confirmed it.

## Brain links
Skills: [[skill_lighting_atmosphere]] · [[skill_building_parts]]
Related: [[f_indoor_light_props]] · [[horror_lighting_moods]] · [[f_constraints_doors_elevators]] · [[e_cframe_positioning_patterns]] · [[c_magic_portal_vfx]] · [[lighting_properties_visual]]
Linked from: [[e_assemblies_constraints_collisions]]
