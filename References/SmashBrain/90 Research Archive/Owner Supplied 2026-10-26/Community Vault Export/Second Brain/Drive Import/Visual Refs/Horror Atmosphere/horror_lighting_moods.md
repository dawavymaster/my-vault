> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - visual-ref
  - topic-horror-design
source: "Google Drive folder 'aihivemind' (refs/horror_atmosphere), imported 2026-10-23, scrubbed"
---
# Horror lighting moods (from game thumbnails)
Skills: [[skill_lighting_atmosphere]] [[skill_horror_design]]

Back to [[refs_index]] · source: `game-refs/horror`, `game-refs/survival`

- **Single motivated light.** One street lamp, a flashlight cone or a fluorescent strip; everything else falls to near-black. Several bright lights kill the fear.
- **Flashlight cone in a red or black corridor** = classic tension (mm2-of-the-monsters). On Roblox: SpotLight on the tool, low Ambient, OutdoorAmbient near 0.
- **Fog + desaturation** for forests (Locust, Survive Deep in the Woods): pale grey-blue fog, trees fading into it, the monster as a silhouette. Use `Atmosphere.Density` + low saturation in ColorCorrection.
- **Wrong color temp:** sick yellow-green for backrooms or labs, deep red for danger, cold blue moon for outdoor nights.
- **Night-vision / CCTV grade** (grey + green text) sells the "watching you" idea. Use a ColorCorrection with saturation -1 plus a UI overlay.
- **Warm vs cold contrast:** a warm campfire or window glow inside cold blue night = safe spot vs danger. Good for the lobby cabin vs the forest.

Related: [[atmosphere_properties_visual]] · [[lighting_properties_visual]] · [[survival_forest_scenes]] · [[lesson_light_brightness_scale]] · hsp_forest (not imported)
Used in: [[lesson_string_light_cord]]
Linked from: [[a_cutscene_and_dialogue_refs]] · [[c_intro_title_and_dialogue]] · [[c_magic_portal_vfx]] · [[c_weather_water_vfx]] · [[d_highlight_object_properties]] · [[e_beams_and_particle_shapes]] · [[e_clouds_skybox_wind]] · [[f_indoor_light_props]] · [[g_audio_bus_sidechain_mix]] · [[i_lighting_service_props]] · [[i_post_processing_effects]] · [[k_pathfinding_follow_wrapper]] · [[l_campfire_objective_loop]] · [[n_lighting_safe_value_ranges]] · [[particle_texture_basics]] · [[thumb_horror_patterns]]

Second Brain: Skill - Game Design · Skill - Map Building
