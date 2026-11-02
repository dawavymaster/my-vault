> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-horror-design
source: "Google Drive folder 'aihivemind' (brain/horror_design), imported 2026-10-23, scrubbed"
---
# Undead Spawns, Gibs and Ghost Effect
Skills: [[skill_horror_design]] (+ [[skill_vfx_particles]], [[skill_npcs_ai]], [[skill_audio_sfx]])
Source: `Shedletsky/Open-Source-Levels` Zombie Murder (ZombieMurder script); `JamieFristrom/dungeonlife` GhostModule.lua
- Ring spawn: pick angle `a = rand*2pi`, place at `(cos a * r, 10, sin a * r)` with r = 80 around the arena; one zombie every 0.5 s (too fast for horror; use 20-60 s and spawn outside player view).
- Spawn puff: tiny invisible anchored part 4 studs below, `Fire` Color black + SecondaryColor green, Size 10, Heat 100; disable after 1 s, `Debris:AddItem(part, 2)`.
- Tag the killer with an `ObjectValue` named `creator` on the NPC for kill credit.
- Lifetimes via Debris: zombie 60 s, gib parts 30 s. Always cap so the server does not fill up.
- Death: random sound from an id list, ~10 gib parts flung away from the nearest player plus random spin and +Y velocity.
- Ghostify a dead player (spectator): every MeshPart BrickColor Pearl, Material Neon, TextureID "", transparency multiplied `1-(1-a)*(1-0.8)`; head 0.4; clear Shirt/Pants templates; accessories same; put parts in a "Ghost" collision group that ignores living players.
- HSP: caught players become pale ghost spectators who can drift and watch; keeps them in the round instead of quitting.
Related: [[l_mob_squad_chase_ai]] · [[c_hit_impact_vfx]] · [[horror_ui_style]] · [[l_round_state_machine_patterns]]
