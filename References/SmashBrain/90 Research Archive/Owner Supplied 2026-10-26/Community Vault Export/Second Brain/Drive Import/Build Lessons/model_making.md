> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - lesson
  - topic-building-parts
source: "Google Drive folder 'aihivemind' (AI Inbox), imported 2026-10-23, scrubbed"
---
# Model Making (Roblox)

Back to [[Drive Import Home]] · see user_preferences (not imported) · roblox_studio_setup (not imported) · project: hollow_state_pines (not imported)

## User preferences (from feedback so far)
- Wants models that look **actually good**, not flat placeholder blocks. A plain slab + 1 brace + a yellow square = "bad".
- Likes detail: trim, frames, hardware (hinges, rivets, handles), glass with warm light, small props.
- Props should tell the story: notes with real text, posters with art, signs that fit the horror/ranger theme.
- Seasonal or themed touches are welcome (e.g. Christmas lights on the cabin).
- Everything original. Never copy models, characters or art from other games, even if the files say "open source".
- Fix things straight from a screenshot. Keep replies short and token use low.

## How to build (what worked)
- Find the old parts first: `GetPartBoundsInBox` around the spot, skip wall pieces (`Log`, `Chink`, `Deck`).
- Read the wall plane + facing (`LookVector`) before placing, so new parts sit flush and don't clip.
- Build in **one** `execute_luau` call with a small helper `P(parent, name, size, cframe, color, material, collide, shape)`.
- Group new parts in a named Model (e.g. `FrontDoor`, `PorchLantern`). Delete only the old parts that were replaced.
- Reuse existing Lights (move the old PointLight into the new flame) instead of making new ones.
- Wrap it all in a ChangeHistoryService recording so Ctrl+Z works.
- Grep scripts for old part names before deleting them.
- Set `CanCollide = false` on small detail parts, and keep it on only for the main body (door planks).

## Detail recipe
- **Wood**: split big slabs into planks with 2–3 close tones (e.g. RGB 118–134, 71–84, 40–48). Trim is darker (58, 38, 24).
- **Iron**: color (30, 28, 27), Metal material. Brass is (150, 110, 50).
- **Glass**: Glass material, warm amber (255, 196–214, 110–150), Transparency 0.35–0.45.
- **Glow**: a Neon part + PointLight (255, 180, 100). Tiny glow parts need a BillboardGui dot to show from far.
- **Text on props**: SurfaceGui with `PixelsPerStud` ~160. `SpecialElite` font for typed titles, `PatrickHand` for handwriting. Use red for warnings.
- Rotate braces with `CFrame.Angles(math.atan2(dz, dy), 0, 0)` for a door in the YZ plane.

## Lessons
- **Windows need a real hole.** Glass placed over a solid slab shows nothing. Split the planks behind it into below / above / side pieces around the opening (clone the plank, resize, reposition). Glass Transparency ~0.8 to see through.
- Plan openings (windows, vents, peepholes) *before* building the slab, so the planks get built with the gap.
- A see-through window shows the room behind it, so the interior needs light or it reads as black.

## To check next time
- Take a `screen_capture` after building to spot pieces that sit off. Not done yet, to save tokens.
- Model generation tools exist (`generate_mesh`, `generate_procedural_model`, `generate_texture`, `generate_material`). Not tried yet. Ask the user before using them.

## Brain links
Skills: [[skill_modeling_blender]] · [[skill_design_general]]
Related: [[e_layered_clothing_cages]] · [[f_modular_kit_trim_sheets]] · [[d_layered_clothing_pipeline]] · [[d_caging_best_practices]] · [[d_uishadow_properties]] · [[e_surface_appearance_pbr_maps]]
Linked from: blender_setup (not imported) · [[c_combat_animation_sets]] · hsp_ranger_maple_model (not imported) · [[lesson_3d_over_clothing]] · [[lesson_catalog_accessory_as_prop]] · [[lesson_ellipsoid_hair]] · [[lesson_parts_vs_blender]] · [[lesson_pavement_rejected]] · [[lesson_screenshot_check]] · [[lesson_trim_ring_overlap]] · [[lesson_window_needs_hole]] · [[o_3d_code_datasets_map]]
