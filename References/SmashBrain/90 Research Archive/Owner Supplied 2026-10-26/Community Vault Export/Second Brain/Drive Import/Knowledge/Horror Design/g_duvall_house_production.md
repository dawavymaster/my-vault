> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-horror-design
source: "Google Drive folder 'aihivemind' (brain/horror_design), imported 2026-10-23, scrubbed"
---
# Haunted House Production (Mystery of Duvall Drive)
Skills: [[skill_horror_design]] (+ [[skill_map_building]], [[skill_interior_design]])
Source: `roblox-docs/resources/mystery-of-duvall-drive/*`
- Blueprint each room first: room name, Puzzle (what to do), Clue (where hint is), Gags (scares) list. Ex: foyer door slams, books fall, record player starts.
- Puzzles chain: tokens from each room unlock the basement; every room holds one puzzle + several cheap gags.
- Gray-box the whole house, walk it for scale inside and outside (character next to doors/stairs), then replace with final meshes.
- Track furniture in a spreadsheet (asset, room, status, owner) so art and design stay in sync.
- Reuse trim sheets + packages (e.g. metal SurfaceAppearance package) so one fix updates every copy.
- Moving world: rooms that shift, doors on HingeConstraint motors, joint-animated trees, cloud billboards, fog and leaf particles, lightning bolt textures.
- Storm/sky beats are iterated in passes (storm-iteration) for one big reveal moment.
- Narrative via props: photo album UI, lore statues, notes - story found, not told.
- HSP: write a blueprint for the ranger station: each room 1 clue + 2 gags; gray-box before art.
Related: hsp_lobby (not imported) · [[thumb_horror_patterns]] · [[g_audio_bus_sidechain_mix]] · [[lesson_cut_wall_openings]]
Used in: hollow_state_pines (not imported) · [[lesson_blender_furniture_set]] · [[lesson_pavement_rejected]] · [[lesson_wall_backing_and_live_edits]]
