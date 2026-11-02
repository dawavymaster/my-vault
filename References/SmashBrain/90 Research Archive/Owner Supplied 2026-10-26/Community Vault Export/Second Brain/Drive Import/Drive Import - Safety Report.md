> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - safety-report
---
# Drive Import - Safety Report

Source: Google Drive folder `aihivemind` (shared with "Anyone with the link"), downloaded 2026-10-23 without signing in. Nothing downloaded was ever run or opened in an app; it was only read as text.

## Verdict: SAFE. No code injection found.
- **300 files, 1.4 MB.** 290 .md, 5 .txt and 5 .json. Every file is plain UTF-8 text, with no binaries (I checked each file's bytes for NUL bytes and valid UTF-8).
- **No** executables or scripts (.exe .bat .cmd .ps1 .vbs .js .jar .scr .msi .lnk .dll .py .sh), Office files or macros, archives, or .rbxm/.rbxl/.rbxmx place/model files.
- **No** `<script>`, `<iframe>`, `javascript:` links, dataviewjs or Templater code. There are also no community plugins: `.obsidian/` has only core-plugin settings.
- **Roblox code red flags:** no `loadstring`, `require(<number>)`, `HttpGet`, obfuscated strings or base64 blobs. The only `getfenv` is a sentence warning that it disables Luau native code.
- **HTML-looking text** only shows up as Roblox *rich text* examples inside code marks (`<font color=...>`), which Obsidian shows as plain text.
- **Prompt injection:** nothing hostile. `.clinerules/` and the memory-index files are the original owner's own instructions to *their* AI ("use this vault as memory", "don't tell me you made notes"). They aren't attacks, but they're AI instructions, so they're **left out** of your vault so no AI reading your vault follows them.
- **Antivirus:** ClamAV isn't installed on my box, and its virus database is a large download. I skipped it because every file is plain text with nothing that can run, so there's nothing for it to find. The hashes are listed below if you want to check anything.

## Personal info kept out
- The folder belongs to someone else's setup. It has a Windows username that isn't yours, their Roblox place IDs, creator ID and uploaded asset ID, chat transcripts, a session log and their AI preferences. Those files are **not imported**. In imported lesson notes, the username, IDs and file paths were replaced with `<your user folder>`, `<placeId>`, `<creatorId>`, `<assetId>` and `<project folder>`.
- 'HSP' (Hollow State Pines) is the original owner's game. Its project notes stay out. A few knowledge notes mention "HSP idea: ..." as an example; those lines were kept because they're general design tips. Links to the left-out notes were turned into plain text marked "(not imported)".

## Imported vs left out
- Imported: **271** notes (231 knowledge notes in 35 topic folders, 11 visual-reference notes, 29 build lessons). Each one got frontmatter tags `drive-import` + a type tag + a `topic-…` tag.
- Left out: **29** files (listed below with reasons).

## Every file
| File | Bytes | Verdict | Reason | SHA256 |
|---|---|---|---|---|
| `.clinerules/game rule.md` | 74 | SAFE (text) | Not imported. AI-agent instruction files (Cline rules: 'use this vault as memory', 'don't tell me you made notes'). Harmless text with no code, but they're instructions aimed at an AI, so they stay out of the vault. | `53f2097447e68a50…` |
| `.clinerules/markdown rule.txt` | 77 | SAFE (text) | Not imported. AI-agent instruction files (Cline rules: 'use this vault as memory', 'don't tell me you made notes'). Harmless text with no code, but they're instructions aimed at an AI, so they stay out of the vault. | `3c8da8ec4e22e17f…` |
| `.clinerules/memory rule.txt` | 182 | SAFE (text) | Not imported. AI-agent instruction files (Cline rules: 'use this vault as memory', 'don't tell me you made notes'). Harmless text with no code, but they're instructions aimed at an AI, so they stay out of the vault. | `d9c874016e2e0b4d…` |
| `.clinerules/obsidian rule.txt` | 570 | SAFE (text) | Not imported. AI-agent instruction files (Cline rules: 'use this vault as memory', 'don't tell me you made notes'). Harmless text with no code, but they're instructions aimed at an AI, so they stay out of the vault. | `7c4fed26b6673753…` |
| `.clinerules/obsidian rule2.txt` | 607 | SAFE (text) | Not imported. AI-agent instruction files (Cline rules: 'use this vault as memory', 'don't tell me you made notes'). Harmless text with no code, but they're instructions aimed at an AI, so they stay out of the vault. | `fcd989ad7a51c424…` |
| `.obsidian/app.json` | 2 | SAFE (text) | Not imported. Obsidian settings (core plugins only, no community plugins, no JS). Safe, but the vault's own .obsidian is managed separately. | `44136fa355b3678a…` |
| `.obsidian/appearance.json` | 2 | SAFE (text) | Not imported. Obsidian settings (core plugins only, no community plugins, no JS). Safe, but the vault's own .obsidian is managed separately. | `44136fa355b3678a…` |
| `.obsidian/core-plugins.json` | 666 | SAFE (text) | Not imported. Obsidian settings (core plugins only, no community plugins, no JS). Safe, but the vault's own .obsidian is managed separately. | `79985eff638a8a3f…` |
| `.obsidian/graph.json` | 510 | SAFE (text) | Not imported. Obsidian settings (core plugins only, no community plugins, no JS). Safe, but the vault's own .obsidian is managed separately. | `fe8beb73dca40688…` |
| `.obsidian/workspace.json` | 7083 | SAFE (text) | Not imported. Obsidian settings (core plugins only, no community plugins, no JS). Safe, but the vault's own .obsidian is managed separately. | `419576369440d16c…` |
| `AI Inbox/ai_workflow.md` | 1925 | SAFE (text) | Not imported (PERSONAL). Machine-specific AI tool setup with the owner's Windows user path. | `f8f687a78c8a1e60…` |
| `AI Inbox/blender_setup.md` | 1462 | SAFE (text) | Not imported. The owner's Blender MCP tool setup (machine-specific). | `ab59778da0c1c27f…` |
| `AI Inbox/brain/analytics/h_analytics_dashboards_metrics.md` | 1824 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5bb2ca9c947d7e5c…` |
| `AI Inbox/brain/analytics/h_configs_experiments.md` | 1498 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `39234c7fca5497e4…` |
| `AI Inbox/brain/analytics/h_perf_crash_monitoring.md` | 1260 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a1eb140e7a370824…` |
| `AI Inbox/brain/analytics/j_analytics_event_api_limits.md` | 1145 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e7f577a53d63428b…` |
| `AI Inbox/brain/analytics/skill_analytics.md` | 829 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `336e341377754570…` |
| `AI Inbox/brain/animation/a_combat_animation_juice.md` | 1566 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f6c744715cb54f14…` |
| `AI Inbox/brain/animation/c_combat_animation_sets.md` | 1482 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `213f573d96d5939f…` |
| `AI Inbox/brain/animation/e_animation_editor_curves_ik.md` | 1704 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ff6aed3e1c55f776…` |
| `AI Inbox/brain/animation/e_animation_graph_nodes.md` | 1561 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `30f3cf4e4a6767a9…` |
| `AI Inbox/brain/animation/f_animation_editor_publish.md` | 789 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3167f4381aaef9de…` |
| `AI Inbox/brain/animation/i_scripting_animations_defaults.md` | 1494 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3f0743bf8e39d396…` |
| `AI Inbox/brain/animation/k_tween_procedural_effects.md` | 1488 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f64449783a6b5ea7…` |
| `AI Inbox/brain/animation/m_ik_solvers_ikcontrol.md` | 2489 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `72fb156b9bf389de…` |
| `AI Inbox/brain/animation/m_procedural_motion_authoring.md` | 1606 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e68517eba9be9920…` |
| `AI Inbox/brain/animation/n_animation_audio_gotchas.md` | 1351 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `34fcc887f0051330…` |
| `AI Inbox/brain/animation/skill_animation.md` | 1476 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `06cc439726f2cc01…` |
| `AI Inbox/brain/audio_sfx/a_sfx_library_categories.md` | 1230 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a4ff9bdd61760bfe…` |
| `AI Inbox/brain/audio_sfx/c_sfx_library_taxonomy.md` | 1620 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `96fac6926d71d5a4…` |
| `AI Inbox/brain/audio_sfx/f_audio_api_2d_3d.md` | 944 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `06b452c2d5474956…` |
| `AI Inbox/brain/audio_sfx/g_audio_bus_sidechain_mix.md` | 1431 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `848adf231b276b8f…` |
| `AI Inbox/brain/audio_sfx/i_sound_object_rolloff.md` | 1581 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `973914e82d7e04c9…` |
| `AI Inbox/brain/audio_sfx/skill_audio_sfx.md` | 969 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `541c780d54873452…` |
| `AI Inbox/brain/avatar_characters/d_avatar_body_rig_specs.md` | 1678 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7b92bd22c958b2ba…` |
| `AI Inbox/brain/avatar_characters/d_avatar_setup_tool.md` | 1367 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a2f9fb142329e5e8…` |
| `AI Inbox/brain/avatar_characters/d_caging_best_practices.md` | 1280 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5e33212b838e3632…` |
| `AI Inbox/brain/avatar_characters/d_classic_clothing_templates.md` | 1032 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `910e18db79985db9…` |
| `AI Inbox/brain/avatar_characters/d_dynamic_heads_facs.md` | 1512 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `2010f7b9f351a702…` |
| `AI Inbox/brain/avatar_characters/d_humanoid_name_health_display.md` | 887 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ad7cb64b440d4d0d…` |
| `AI Inbox/brain/avatar_characters/d_layered_clothing_pipeline.md` | 1677 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f2342e038bd79d9c…` |
| `AI Inbox/brain/avatar_characters/d_makeup_face_decals.md` | 1415 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b7a19198fda3cef9…` |
| `AI Inbox/brain/avatar_characters/d_rigid_accessory_pipeline.md` | 1845 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1e4348e3c613e622…` |
| `AI Inbox/brain/avatar_characters/d_ugc_validation_checks.md` | 1164 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7d228ebb5b7045d0…` |
| `AI Inbox/brain/avatar_characters/g_layered_clothing_creature_pipeline.md` | 1501 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9bdd748b414a61ce…` |
| `AI Inbox/brain/avatar_characters/skill_avatar_characters.md` | 2503 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `6bd937584e9881f9…` |
| `AI Inbox/brain/bug_fixing/g_script_debugger_tools.md` | 1560 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5ce8a5d95191f89a…` |
| `AI Inbox/brain/bug_fixing/l_datastore_save_gotchas.md` | 1481 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e173b60aa23b2917…` |
| `AI Inbox/brain/bug_fixing/n_symptom_to_fix_table.md` | 1884 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `371ed49eb380d417…` |
| `AI Inbox/brain/bug_fixing/skill_bug_fixing.md` | 1694 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `20677e30b22078e9…` |
| `AI Inbox/brain/building_parts/e_cframe_positioning_patterns.md` | 1543 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1aab2711db96d31a…` |
| `AI Inbox/brain/building_parts/e_material_variants_physical_props.md` | 1738 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b0e0855053be3673…` |
| `AI Inbox/brain/building_parts/e_parts_transform_textures.md` | 1396 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7b203fb0f1b8f7e1…` |
| `AI Inbox/brain/building_parts/e_solid_modeling_csg.md` | 1477 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `92d19003fdcd7665…` |
| `AI Inbox/brain/building_parts/f_import_collision_materials.md` | 1458 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e2ee7e27f7de862e…` |
| `AI Inbox/brain/building_parts/f_modular_kit_trim_sheets.md` | 1670 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ca49c0e303bfab9a…` |
| `AI Inbox/brain/building_parts/i_models_primarypart_pivot.md` | 1301 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4041c769721f1284…` |
| `AI Inbox/brain/building_parts/i_procedural_models.md` | 1450 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `58ca6eec3f167ef0…` |
| `AI Inbox/brain/building_parts/skill_building_parts.md` | 2589 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `99c863a1ddfba5a5…` |
| `AI Inbox/brain/color_theory/b_genre_ui_palettes_hex.md` | 2207 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `6ba23506d8084ad4…` |
| `AI Inbox/brain/color_theory/skill_color_theory.md` | 824 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `cf8bb541d0d5993a…` |
| `AI Inbox/brain/combat/g_weapons_kit_config.md` | 1431 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b7f998f5dd99cca4…` |
| `AI Inbox/brain/combat/skill_combat.md` | 1135 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `db54b68ed21f20b6…` |
| `AI Inbox/brain/cutscenes_camera/a_cutscene_and_dialogue_refs.md` | 1586 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `dd85af452c8e3734…` |
| `AI Inbox/brain/cutscenes_camera/c_intro_title_and_dialogue.md` | 1677 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4431776da2e0aeda…` |
| `AI Inbox/brain/cutscenes_camera/i_camera_settings_scripting.md` | 1433 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `311899ba6e376357…` |
| `AI Inbox/brain/cutscenes_camera/k_custom_camera_rig.md` | 1467 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `2c4828335d559fae…` |
| `AI Inbox/brain/cutscenes_camera/n_camera_scripting_rules.md` | 1156 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `af90c1ee29e0c1fb…` |
| `AI Inbox/brain/cutscenes_camera/skill_cutscenes_camera.md` | 598 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `118611aa8faba2df…` |
| `AI Inbox/brain/design_general/skill_design_general.md` | 1199 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `62f64bff822fffb4…` |
| `AI Inbox/brain/education_tutorials/h_edu_series_map.md` | 1542 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `33608c2c1af80da1…` |
| `AI Inbox/brain/education_tutorials/skill_education_tutorials.md` | 490 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `efe3772fd028d373…` |
| `AI Inbox/brain/game_design/a_classic_genre_layouts.md` | 1475 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `20f71becdbe96048…` |
| `AI Inbox/brain/game_design/f_rounds_teams_loop.md` | 1133 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c0fe0616645d22a4…` |
| `AI Inbox/brain/game_design/h_live_ops_events_updates.md` | 1409 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `90d05e5602cfa138…` |
| `AI Inbox/brain/game_design/h_quest_onboarding_design.md` | 1788 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ce8aa2e9cb6b59d1…` |
| `AI Inbox/brain/game_design/h_round_based_arena_loop.md` | 1438 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a40e5c8efc4e4c13…` |
| `AI Inbox/brain/game_design/h_virtual_economy_balancing.md` | 1781 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c97c932f94f6ba05…` |
| `AI Inbox/brain/game_design/l_round_state_machine_patterns.md` | 2267 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `39df0173c2a4ffe1…` |
| `AI Inbox/brain/game_design/skill_game_design.md` | 2077 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5a88a6d24483dd9b…` |
| `AI Inbox/brain/horror_design/g_duvall_house_production.md` | 1476 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0d3a5bc9dcdfd31c…` |
| `AI Inbox/brain/horror_design/l_campfire_objective_loop.md` | 1975 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ceb1f00b8b897c15…` |
| `AI Inbox/brain/horror_design/l_undead_spawn_ghost_fx.md` | 1433 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `52ed0c9376e07054…` |
| `AI Inbox/brain/horror_design/skill_horror_design.md` | 1956 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1bce0d95fa4c24b8…` |
| `AI Inbox/brain/hud_design/a_simulator_hud_layout.md` | 1741 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `2cbef707559d695a…` |
| `AI Inbox/brain/hud_design/b_input_prompts_platform.md` | 1418 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `06ec4b4e328c0cbd…` |
| `AI Inbox/brain/hud_design/c_bars_combat_log_results.md` | 1629 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b3134e3e477e735d…` |
| `AI Inbox/brain/hud_design/f_hud_meter_build.md` | 1238 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `d625f64cb36e2648…` |
| `AI Inbox/brain/hud_design/skill_hud_design.md` | 2062 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `cb6bcd4aec2d38a4…` |
| `AI Inbox/brain/interior_design/f_indoor_light_props.md` | 1505 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7883f3e477bd3ab1…` |
| `AI Inbox/brain/interior_design/skill_interior_design.md` | 870 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `82cf7197aff6c6e3…` |
| `AI Inbox/brain/lighting_atmosphere/e_clouds_skybox_wind.md` | 1207 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `571cd17d51c8f3b3…` |
| `AI Inbox/brain/lighting_atmosphere/f_sky_sun_dust_motes.md` | 1182 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4d1c5cf153506bbe…` |
| `AI Inbox/brain/lighting_atmosphere/i_light_sources_shadows.md` | 1310 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `eda640d9ca7d496f…` |
| `AI Inbox/brain/lighting_atmosphere/i_lighting_service_props.md` | 1742 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a0c330e4d18ed1ed…` |
| `AI Inbox/brain/lighting_atmosphere/i_post_processing_effects.md` | 1465 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0fd8e8f8d380f4f9…` |
| `AI Inbox/brain/lighting_atmosphere/n_lighting_safe_value_ranges.md` | 1105 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `71c2193570d7da7a…` |
| `AI Inbox/brain/lighting_atmosphere/skill_lighting_atmosphere.md` | 1750 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e4e3ffd84f902fb5…` |
| `AI Inbox/brain/localization/h_localization_workflow.md` | 1158 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9af3223c240657d1…` |
| `AI Inbox/brain/localization/skill_localization.md` | 226 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `381dbed13cbb4b23…` |
| `AI Inbox/brain/logo_branding/a_top_game_logos_and_icons.md` | 1438 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `03a9aff0a5d78866…` |
| `AI Inbox/brain/logo_branding/skill_logo_branding.md` | 370 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b62f75dc6f3445d8…` |
| `AI Inbox/brain/map_building/f_greybox_level_layout.md` | 1551 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e13675a026250763…` |
| `AI Inbox/brain/map_building/f_polish_pass_environment.md` | 1319 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7a00d3e121399058…` |
| `AI Inbox/brain/map_building/l_procedural_tile_maps.md` | 1968 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0a81c76937df7d1c…` |
| `AI Inbox/brain/map_building/skill_map_building.md` | 1787 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c0ba061995f3f1f0…` |
| `AI Inbox/brain/modeling_blender/e_blender_fbx_export_roblox.md` | 1927 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `cc5394a4e7647b5d…` |
| `AI Inbox/brain/modeling_blender/e_layered_clothing_cages.md` | 1696 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f5a5826a5cdeb3b8…` |
| `AI Inbox/brain/modeling_blender/e_mesh_import_fidelity_lod.md` | 1722 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `19146882861b694b…` |
| `AI Inbox/brain/modeling_blender/e_surface_appearance_pbr_maps.md` | 1852 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `040a102102f53ec9…` |
| `AI Inbox/brain/modeling_blender/i_mesh_texture_specs.md` | 1310 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9b3d685e56547bdd…` |
| `AI Inbox/brain/modeling_blender/m_roblox_file_formats_conversion.md` | 1691 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0810f76fe4f1e89a…` |
| `AI Inbox/brain/modeling_blender/o_3d_code_datasets_map.md` | 1621 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b1b84a1676847d14…` |
| `AI Inbox/brain/modeling_blender/o_blocky_prop_proportions.md` | 1798 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f1eb365f64fdca3c…` |
| `AI Inbox/brain/modeling_blender/o_bpy_materials_and_roblox_export.md` | 2234 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ed23eb0e4d75d04d…` |
| `AI Inbox/brain/modeling_blender/o_bpy_modifier_recipes.md` | 2216 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0d8350e9c91a2f81…` |
| `AI Inbox/brain/modeling_blender/o_bpy_primitive_composition.md` | 2109 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `90bdc58818c6115c…` |
| `AI Inbox/brain/modeling_blender/skill_modeling_blender.md` | 2560 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `15b2daa10ac736a5…` |
| `AI Inbox/brain/monetization/h_monetization_store_patterns.md` | 1853 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b40be53747aa9c57…` |
| `AI Inbox/brain/monetization/h_roblox_revenue_products.md` | 1936 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `16be6adaca184d27…` |
| `AI Inbox/brain/monetization/j_receipts_passes_subscriptions_api.md` | 1563 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9179b6ecb566b072…` |
| `AI Inbox/brain/monetization/k_dev_product_receipts.md` | 1091 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ddae79bfb46a3555…` |
| `AI Inbox/brain/monetization/n_receipt_gamepass_rules.md` | 1073 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1a42e00f8f80975c…` |
| `AI Inbox/brain/monetization/skill_monetization.md` | 864 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f86f4041b281b24f…` |
| `AI Inbox/brain/npcs_ai/d_pathfinding_modifiers_links.md` | 1321 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `8203b51e4f340d06…` |
| `AI Inbox/brain/npcs_ai/k_pathfinding_follow_wrapper.md` | 1336 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `23a6c7eaf2b2021f…` |
| `AI Inbox/brain/npcs_ai/l_mob_squad_chase_ai.md` | 1785 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bbb189bc1aa07d30…` |
| `AI Inbox/brain/npcs_ai/n_npc_pathfinding_state_rules.md` | 1357 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `06d21e5b306bc2d8…` |
| `AI Inbox/brain/npcs_ai/skill_npcs_ai.md` | 1168 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f020f6f226838857…` |
| `AI Inbox/brain/optimization/g_microprofiler_workflow.md` | 1519 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `6867622676a40681…` |
| `AI Inbox/brain/optimization/g_perf_case_study_patterns.md` | 1296 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `02ee9300968f8422…` |
| `AI Inbox/brain/optimization/g_streaming_slim_lod.md` | 1537 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0feecbf3da7dae2d…` |
| `AI Inbox/brain/optimization/j_perf_fixes_by_subsystem.md` | 1635 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7e3ac6fead69e88b…` |
| `AI Inbox/brain/optimization/l_buffer_replication_actors.md` | 1656 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ded35c87bf26134c…` |
| `AI Inbox/brain/optimization/skill_optimization.md` | 2041 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ba23fd9f66a08693…` |
| `AI Inbox/brain/physics/e_assemblies_constraints_collisions.md` | 1726 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `fb22b2cd1f851852…` |
| `AI Inbox/brain/physics/f_constraints_doors_elevators.md` | 1516 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9a54897b5e77c0c0…` |
| `AI Inbox/brain/physics/g_physics_props_constraints.md` | 1376 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `daa0b61e927aec1f…` |
| `AI Inbox/brain/physics/j_network_ownership_sleep_units.md` | 1433 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0f3d2eb9af0379cd…` |
| `AI Inbox/brain/physics/m_chassis_engine_tune_model.md` | 1463 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `959c64fb199b4920…` |
| `AI Inbox/brain/physics/m_vehicle_chassis_architecture.md` | 2156 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f42594e85935538e…` |
| `AI Inbox/brain/physics/n_physics_ownership_rules.md` | 1022 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `633e6d5ee05b6a8d…` |
| `AI Inbox/brain/physics/skill_physics.md` | 1205 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f972d0c6af39c190…` |
| `AI Inbox/brain/player_movement/g_character_controller_abilities.md` | 1578 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7b53b56214c626ce…` |
| `AI Inbox/brain/player_movement/k_sprint_stamina_head_look.md` | 1683 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c6715bb624a17809…` |
| `AI Inbox/brain/player_movement/skill_player_movement.md` | 974 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b5fddbba5e59c34e…` |
| `AI Inbox/brain/progression_economy/skill_progression_economy.md` | 1279 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `2e8ca639ca78fb42…` |
| `AI Inbox/brain/publishing_growth/h_icon_thumbnail_rules.md` | 1591 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `608c55dfadcf4bbb…` |
| `AI Inbox/brain/publishing_growth/h_promotion_ads_invites.md` | 1327 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `48d39eda3f8dd911…` |
| `AI Inbox/brain/publishing_growth/h_publishing_flow_reach.md` | 1692 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bbbcb5b79dc00092…` |
| `AI Inbox/brain/publishing_growth/n_release_gate_checklist.md` | 1115 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `8d7912b067c9e645…` |
| `AI Inbox/brain/publishing_growth/skill_publishing_growth.md` | 1223 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1fc369de39f4d65c…` |
| `AI Inbox/brain/roblox_api/d_avatar_editor_context_menu.md` | 971 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `db812a84c5560d24…` |
| `AI Inbox/brain/roblox_api/d_highlight_object_properties.md` | 1026 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `27f8a55fd6a23156…` |
| `AI Inbox/brain/roblox_api/e_text_chat_bubbles_commands.md` | 1430 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `729305fc7075046d…` |
| `AI Inbox/brain/roblox_api/e_tools_and_leaderboards.md` | 1354 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `01bbc0dde3e5b240…` |
| `AI Inbox/brain/roblox_api/g_engine_api_visual_refs.md` | 1430 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `249ec4644fd35fed…` |
| `AI Inbox/brain/roblox_api/g_input_action_system.md` | 1450 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `43ca4c561393d2dc…` |
| `AI Inbox/brain/roblox_api/i_raycasting_params.md` | 1311 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `541e4867adb4b4f8…` |
| `AI Inbox/brain/roblox_api/j_client_input_text_loading.md` | 1417 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `78b88e7237df2ec9…` |
| `AI Inbox/brain/roblox_api/j_memory_stores_messaging_http.md` | 1845 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `041610e5cc30ba0e…` |
| `AI Inbox/brain/roblox_api/j_open_cloud_keys_limits.md` | 1511 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `d05ec6669e6b758a…` |
| `AI Inbox/brain/roblox_api/m_api_dump_client_tracker.md` | 1573 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `777519abe25e481f…` |
| `AI Inbox/brain/roblox_api/n_teleport_gotchas.md` | 1028 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `985f9e3bd81048ae…` |
| `AI Inbox/brain/roblox_api/skill_roblox_api.md` | 1980 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bf20d96aa1fff02c…` |
| `AI Inbox/brain/scripting_luau/f_core_scripting_patterns.md` | 1727 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `cde29bc2ce3efd5d…` |
| `AI Inbox/brain/scripting_luau/j_datastore_limits_session_locking.md` | 2332 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `d496785d77a496da…` |
| `AI Inbox/brain/scripting_luau/j_luau_language_gotchas.md` | 1315 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b86dd86d86208165…` |
| `AI Inbox/brain/scripting_luau/j_remote_events_delivery_rules.md` | 1739 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7f2138684e6186bb…` |
| `AI Inbox/brain/scripting_luau/j_server_security_validation.md` | 2163 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `fd4891921d76fa9b…` |
| `AI Inbox/brain/scripting_luau/j_task_scheduler_parallel_actors.md` | 1707 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7640e96331fd069b…` |
| `AI Inbox/brain/scripting_luau/k_library_picker_map.md` | 2026 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3cc6d672f51b2a43…` |
| `AI Inbox/brain/scripting_luau/k_maid_binder_cleanup.md` | 1708 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `138adeab5e73113b…` |
| `AI Inbox/brain/scripting_luau/k_networking_libs_lessons.md` | 1637 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7fd83f04be86be67…` |
| `AI Inbox/brain/scripting_luau/k_profilestore_player_data.md` | 1540 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `d2c931a54bc425d9…` |
| `AI Inbox/brain/scripting_luau/k_service_lifecycle_patterns.md` | 1763 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b4e9d50fb68f7858…` |
| `AI Inbox/brain/scripting_luau/m_datastore2_backups_utils.md` | 1636 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f38345f8aa7c7e03…` |
| `AI Inbox/brain/scripting_luau/m_emergency_light_patterns.md` | 1526 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3f487d99a835314f…` |
| `AI Inbox/brain/scripting_luau/n_datastore_rules_gotchas.md` | 1761 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `432bad8ce6bfaf49…` |
| `AI Inbox/brain/scripting_luau/skill_scripting_luau.md` | 4433 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `72d77d8375cd1297…` |
| `AI Inbox/brain/skills_index.md` | 1232 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bbfa4e2bc24eb806…` |
| `AI Inbox/brain/studio_workflow/g_collab_drafts_packages.md` | 1802 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `322d5ca10d418f12…` |
| `AI Inbox/brain/studio_workflow/g_developer_modules_setup.md` | 1592 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c1bfa95d2793f352…` |
| `AI Inbox/brain/studio_workflow/g_explorer_properties_tricks.md` | 1805 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `02760b5110614c48…` |
| `AI Inbox/brain/studio_workflow/g_studio_playtest_emulation.md` | 1823 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b1fee054ec165ca7…` |
| `AI Inbox/brain/studio_workflow/h_creator_hub_assets_groups.md` | 1186 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `05af70d2ef26607b…` |
| `AI Inbox/brain/studio_workflow/k_ci_cd_open_cloud_tests.md` | 1540 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `2d7dd967688c6f95…` |
| `AI Inbox/brain/studio_workflow/k_cmdr_admin_console.md` | 1592 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `be3c56643f8ad30c…` |
| `AI Inbox/brain/studio_workflow/k_rojo_wally_project_setup.md` | 1745 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4001c9895ddb84c4…` |
| `AI Inbox/brain/studio_workflow/m_studio_plugin_building.md` | 1866 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f325f5b20aa2e04d…` |
| `AI Inbox/brain/studio_workflow/n_tool_library_catalog_by_job.md` | 2139 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bab94e7625e9c256…` |
| `AI Inbox/brain/studio_workflow/skill_studio_workflow.md` | 2881 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1c4f9332f9006b54…` |
| `AI Inbox/brain/terrain/e_terrain_materials_colormap.md` | 1641 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c4983dfff04e1c88…` |
| `AI Inbox/brain/terrain/f_terrain_editor_tools.md` | 1049 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5c12faa9c4cf05d1…` |
| `AI Inbox/brain/terrain/g_terrain_editor_tools.md` | 1278 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `59d07ba54a733033…` |
| `AI Inbox/brain/terrain/k_procedural_noise_terrain.md` | 1480 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `61242db88ae972e4…` |
| `AI Inbox/brain/terrain/skill_terrain.md` | 834 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `d1dba5a572be3fa8…` |
| `AI Inbox/brain/thumbnails_marketing/a_obby_tower_thumbnail_patterns.md` | 1506 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `53980f347909737b…` |
| `AI Inbox/brain/thumbnails_marketing/a_seasonal_event_marketing.md` | 1396 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `20dbf69582b21247…` |
| `AI Inbox/brain/thumbnails_marketing/a_simulator_thumbnail_formulas.md` | 1810 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7f952bcc2f1ead3b…` |
| `AI Inbox/brain/thumbnails_marketing/h_youtube_video_thumbnail_style.md` | 1169 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `04d0e5679fc1bc00…` |
| `AI Inbox/brain/thumbnails_marketing/skill_thumbnails_marketing.md` | 934 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `99d9a8e4c67510c2…` |
| `AI Inbox/brain/typography/d_rich_text_tags.md` | 1039 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `c20d061551d53aee…` |
| `AI Inbox/brain/typography/g_roblox_font_picks.md` | 1166 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4b4ecfedf8c56a3e…` |
| `AI Inbox/brain/typography/skill_typography.md` | 812 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bebc26c6afa22cd0…` |
| `AI Inbox/brain/ui_gui/a_glossy_outline_icons.md` | 1198 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4a442e6b3c2c96be…` |
| `AI Inbox/brain/ui_gui/a_stud_ui_kit_themes.md` | 1683 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `91f73669952b4773…` |
| `AI Inbox/brain/ui_gui/b_genre_ui_style_catalog.md` | 2439 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `8e1030f2c26fb4b0…` |
| `AI Inbox/brain/ui_gui/b_kenney_cc0_ui_packs.md` | 1825 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `df0a53c2a68bde7f…` |
| `AI Inbox/brain/ui_gui/b_one_layout_many_skins.md` | 2316 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `962ebdf979254910…` |
| `AI Inbox/brain/ui_gui/c_settings_and_notifications_ui.md` | 1404 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4b322b0833cd534c…` |
| `AI Inbox/brain/ui_gui/c_ui_kit_anatomy.md` | 2040 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7fbc5896b5721ee2…` |
| `AI Inbox/brain/ui_gui/c_ui_material_themes.md` | 1871 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `84237cb3574981a2…` |
| `AI Inbox/brain/ui_gui/d_buttons_world_guis_prompts.md` | 1835 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `7977caba98d4c352…` |
| `AI Inbox/brain/ui_gui/d_nine_slice_images.md` | 1081 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e7c65a08ecebeda6…` |
| `AI Inbox/brain/ui_gui/d_path2d_ui_lines.md` | 900 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9e1b5d733a3bbf02…` |
| `AI Inbox/brain/ui_gui/d_style_editor_tokens_themes.md` | 1670 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3e6da9dd3b49fd48…` |
| `AI Inbox/brain/ui_gui/d_udim2_anchor_layout_basics.md` | 1840 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `78a3f88537e2b478…` |
| `AI Inbox/brain/ui_gui/d_ui_layouts_flex_scroll.md` | 1409 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e3f0c99cc5715cd5…` |
| `AI Inbox/brain/ui_gui/d_ui_modifiers_corner_stroke_gradient.md` | 1590 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `bd671ddf9068fc37…` |
| `AI Inbox/brain/ui_gui/d_uishadow_properties.md` | 1089 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `fa2f0a18f94a8245…` |
| `AI Inbox/brain/ui_gui/f_settings_menu_sliders.md` | 1166 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `48b6aaef1b39e4d9…` |
| `AI Inbox/brain/ui_gui/f_ui_design_process_hierarchy.md` | 1145 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `e6180e052d1a87e8…` |
| `AI Inbox/brain/ui_gui/g_ui_flex_layout_safe_areas.md` | 1592 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `6740a65d3938ade5…` |
| `AI Inbox/brain/ui_gui/h_cross_platform_accessible_ui.md` | 1617 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `f94002621214c362…` |
| `AI Inbox/brain/ui_gui/k_reactive_ui_fusion_react.md` | 1782 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b4658a2b1b803f08…` |
| `AI Inbox/brain/ui_gui/k_topbarplus_icons.md` | 1352 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `0073d2b77a7b128a…` |
| `AI Inbox/brain/ui_gui/n_ui_world_gui_gotchas.md` | 1715 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `b6836472c916c3c2…` |
| `AI Inbox/brain/ui_gui/skill_ui_gui.md` | 4028 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `cca7e6b1eac7af32…` |
| `AI Inbox/brain/vfx_particles/a_combat_vfx_pack_catalog.md` | 1926 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a79fde9f10835cb2…` |
| `AI Inbox/brain/vfx_particles/c_hit_impact_vfx.md` | 1653 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `ac2e2692a3f8e2e9…` |
| `AI Inbox/brain/vfx_particles/c_magic_portal_vfx.md` | 1437 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `a68a54fdb971d441…` |
| `AI Inbox/brain/vfx_particles/c_reward_celebration_vfx.md` | 1140 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `5b6ff7734865fdeb…` |
| `AI Inbox/brain/vfx_particles/c_vfx_category_taxonomy.md` | 1536 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3a5602503ad3ecf7…` |
| `AI Inbox/brain/vfx_particles/c_weather_water_vfx.md` | 1570 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `4c6fee072fe22254…` |
| `AI Inbox/brain/vfx_particles/e_beams_and_particle_shapes.md` | 1494 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `88a089c4adb24983…` |
| `AI Inbox/brain/vfx_particles/f_neon_signs_laser_beams.md` | 1036 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `773c9c1cc75ee06c…` |
| `AI Inbox/brain/vfx_particles/f_particle_recipes_volcano_waterfall.md` | 1306 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `17759016a3ccbf79…` |
| `AI Inbox/brain/vfx_particles/h_edu_particle_beam_recipes.md` | 1397 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `8dae524b8fc157c2…` |
| `AI Inbox/brain/vfx_particles/i_trails_setup.md` | 1366 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `9cc61166077fbb92…` |
| `AI Inbox/brain/vfx_particles/k_ui_particles_2d.md` | 1152 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `53701215f1daea86…` |
| `AI Inbox/brain/vfx_particles/n_particle_emitter_rules_perf.md` | 1441 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `3c4df9509398812a…` |
| `AI Inbox/brain/vfx_particles/skill_vfx_particles.md` | 1829 | SAFE, imported | Roblox knowledge note, moved to Knowledge/. | `1713f8c14355ec2c…` |
| `AI Inbox/chat_transcript.md` | 687 | SAFE (text) | Not imported (PERSONAL). Chat logs between the original owner and their AI. | `568a60b7dacc22f5…` |
| `AI Inbox/chat_transcript_2026-10-23.md` | 6394 | SAFE (text) | Not imported (PERSONAL). Chat logs between the original owner and their AI. | `ef93bf6ede0f4c20…` |
| `AI Inbox/hollow_state_pines.md` | 1544 | SAFE (text) | Not imported (PRIVATE PROJECT). Overview of the 'Hollow State Pines' game project. | `ad46c3aa6d827174…` |
| `AI Inbox/hsp_config.md` | 3318 | SAFE (text) | Not imported (PRIVATE PROJECT). Design notes for someone's own game 'Hollow State Pines', with place IDs. | `b7eb9146d76613ac…` |
| `AI Inbox/hsp_forest.md` | 2011 | SAFE (text) | Not imported (PRIVATE PROJECT). Design notes for someone's own game 'Hollow State Pines', with place IDs. | `f97ecaa0626d98b8…` |
| `AI Inbox/hsp_lobby.md` | 3773 | SAFE (text) | Not imported (PRIVATE PROJECT). Design notes for someone's own game 'Hollow State Pines', with place IDs. | `3d1652f4a2f5a304…` |
| `AI Inbox/hsp_ranger_maple_model.md` | 4440 | SAFE (text) | Not imported (PRIVATE PROJECT). Design notes for someone's own game 'Hollow State Pines', with place IDs. | `235620d4868574dc…` |
| `AI Inbox/hsp_world_layout.md` | 1768 | SAFE (text) | Not imported (PRIVATE PROJECT). Design notes for someone's own game 'Hollow State Pines', with place IDs. | `f91125a83483e775…` |
| `AI Inbox/lesson_3d_over_clothing.md` | 1304 | SAFE, imported | Build lesson, moved to Build Lessons/. | `b74cf05a93cb6e49…` |
| `AI Inbox/lesson_blender_blocky_character.md` | 2128 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `83101b5dd81eb2d6…` |
| `AI Inbox/lesson_blender_furniture_set.md` | 2725 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `6ea152a0959c8154…` |
| `AI Inbox/lesson_blender_to_studio_import.md` | 2138 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `a6773cd0aaac7759…` |
| `AI Inbox/lesson_catalog_accessory_as_prop.md` | 1403 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `e9cc1a7eb2ae1a88…` |
| `AI Inbox/lesson_cut_wall_openings.md` | 1604 | SAFE, imported | Build lesson, moved to Build Lessons/. | `ded1bea623736e68…` |
| `AI Inbox/lesson_ellipsoid_hair.md` | 1579 | SAFE, imported | Build lesson, moved to Build Lessons/. | `d47f81dbd57f9192…` |
| `AI Inbox/lesson_flat_detail_layers.md` | 2040 | SAFE, imported | Build lesson, moved to Build Lessons/. | `5b56ac3643919af8…` |
| `AI Inbox/lesson_folders_vs_models.md` | 2109 | SAFE, imported | Build lesson, moved to Build Lessons/. | `60e2f0e92dde8f2b…` |
| `AI Inbox/lesson_group_scripted_models.md` | 1693 | SAFE, imported | Build lesson, moved to Build Lessons/. | `ab37f326100b8e83…` |
| `AI Inbox/lesson_hair_shape_matches_head.md` | 1157 | SAFE, imported | Build lesson, moved to Build Lessons/. | `dd915a28c1ee31b3…` |
| `AI Inbox/lesson_hairline_coverage.md` | 1081 | SAFE, imported | Build lesson, moved to Build Lessons/. | `a6d55718a45168c0…` |
| `AI Inbox/lesson_lift_rebuild.md` | 2072 | SAFE, imported | Build lesson, moved to Build Lessons/. | `d7ca41e7fa657c88…` |
| `AI Inbox/lesson_light_brightness_scale.md` | 987 | SAFE, imported | Build lesson, moved to Build Lessons/. | `50dc780c8e4ef5e5…` |
| `AI Inbox/lesson_lobby_composition_rejected.md` | 1553 | SAFE, imported | Build lesson, moved to Build Lessons/. | `3022f40c29f7d393…` |
| `AI Inbox/lesson_match_log_rows.md` | 873 | SAFE, imported | Build lesson, moved to Build Lessons/. | `2da33310b6f76c15…` |
| `AI Inbox/lesson_mesh_clone_on_many.md` | 1359 | SAFE, imported | Build lesson, moved to Build Lessons/. | `631453af58b16100…` |
| `AI Inbox/lesson_open_cloud_upload.md` | 1905 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `4176492595925623…` |
| `AI Inbox/lesson_parts_vs_blender.md` | 1536 | SAFE, imported | Build lesson, moved to Build Lessons/. | `ec5decd582a71f13…` |
| `AI Inbox/lesson_pavement_rejected.md` | 1173 | SAFE, imported | Build lesson, moved to Build Lessons/. | `49242b1f5c51f2b3…` |
| `AI Inbox/lesson_raise_terrain.md` | 1413 | SAFE, imported | Build lesson, moved to Build Lessons/. | `505e6c8c5bbd6dd9…` |
| `AI Inbox/lesson_roblox_blender_plugin.md` | 1795 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `f5f6530da378b920…` |
| `AI Inbox/lesson_screenshot_check.md` | 1046 | SAFE, imported | Build lesson, moved to Build Lessons/. | `87a66924f5ce5350…` |
| `AI Inbox/lesson_string_light_cord.md` | 1291 | SAFE, imported | Build lesson, moved to Build Lessons/. | `2f3dd1e6dd9cd5bf…` |
| `AI Inbox/lesson_trim_ring_overlap.md` | 995 | SAFE, imported | Build lesson, moved to Build Lessons/. | `17714b4d5e96f09c…` |
| `AI Inbox/lesson_upgrade_scripted_models.md` | 2491 | SAFE, imported | Build lesson, moved to Build Lessons/. | `a7ad2bfd2cfb8a9e…` |
| `AI Inbox/lesson_wall_backing_and_live_edits.md` | 2174 | SAFE, imported | Build lesson, moved to Build Lessons/. | `01d30fa75b446074…` |
| `AI Inbox/lesson_window_needs_hole.md` | 960 | SAFE, imported | Build lesson, moved to Build Lessons/. | `815d184ecde1ca2f…` |
| `AI Inbox/model_making.md` | 3682 | SAFE, imported | Build lesson, moved to Build Lessons/. Scrubbed: Windows username, place/creator/asset IDs and project file paths were replaced with placeholders. | `0e4c60953a15a34f…` |
| `AI Inbox/refs/environment_art/survival_forest_scenes.md` | 1453 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `392ac6ce59d56d97…` |
| `AI Inbox/refs/horror_atmosphere/horror_lighting_moods.md` | 1850 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `b60c17d616910901…` |
| `AI Inbox/refs/refs_index.md` | 956 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `c2a7b8f5408318fe…` |
| `AI Inbox/refs/roblox_lighting/atmosphere_properties_visual.md` | 1387 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `55146a88fd3cbb3c…` |
| `AI Inbox/refs/roblox_lighting/lighting_properties_visual.md` | 2186 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `d9f07d52f2f022d3…` |
| `AI Inbox/refs/thumbnails/thumb_genre_patterns.md` | 3117 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `c0e3f011be0ed9fc…` |
| `AI Inbox/refs/thumbnails/thumb_horror_patterns.md` | 1670 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `0b47242b91d2f31e…` |
| `AI Inbox/refs/ui_design/horror_ui_extras.md` | 1436 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `a903d9d8356da53b…` |
| `AI Inbox/refs/ui_design/horror_ui_style.md` | 2081 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `53403632f9766d67…` |
| `AI Inbox/refs/ui_design/ui_theme_system.md` | 2138 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `cf988a1c478986d3…` |
| `AI Inbox/refs/vfx/particle_texture_basics.md` | 1660 | SAFE, imported | Visual reference note, moved to Visual Refs/. | `729543c9fa571182…` |
| `AI Inbox/roblox_studio_setup.md` | 1741 | SAFE (text) | Not imported (PERSONAL). The owner's Studio MCP setup plus their place IDs. | `2e8d578b4d7a10aa…` |
| `AI Inbox/rule_new_note_per_lesson.md` | 506 | SAFE (text) | Not imported. A note-taking rule for an AI. | `631390bdd5192d40…` |
| `AI Inbox/session_log_2026-10-23.md` | 1441 | SAFE (text) | Not imported (PERSONAL). A work-session log. | `2c9e6bce55fbc1f3…` |
| `AI Inbox/snake_game_notes.md` | 20 | SAFE (text) | Not imported. Just one link (20 bytes), no content. | `36515b51621af048…` |
| `AI Inbox/user_preferences.md` | 992 | SAFE (text) | Not imported (PERSONAL). The owner's AI working preferences. | `bdf83ee20e4f8951…` |
| `AI Memory Index.md` | 1701 | SAFE (text) | Not imported. Index or memory-rule text for the original owner's AI (one file is empty). | `e1126d7a11dbc291…` |
| `AI Memory Index/# AI Memory Index.md` | 184 | SAFE (text) | Not imported. Index or memory-rule text for the original owner's AI (one file is empty). | `6b867cffde3e5f8e…` |
| `AI Memory Index/randomfile_4567.txt` | 0 | SAFE (text) | Not imported. Index or memory-rule text for the original owner's AI (one file is empty). | `e3b0c44298fc1c14…` |
| `Obsidian wikilinks.md` | 0 | SAFE (text) | Not imported. Empty file (0 bytes). | `e3b0c44298fc1c14…` |

Full SHA256 hashes are on the box at /workspace/drive-import/inventory.csv.

Index: [[Drive Import Home]]
