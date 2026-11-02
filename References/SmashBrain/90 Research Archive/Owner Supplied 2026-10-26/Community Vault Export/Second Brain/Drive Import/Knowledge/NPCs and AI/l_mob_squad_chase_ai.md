> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-npcs-ai
source: "Google Drive folder 'aihivemind' (brain/npcs_ai), imported 2026-10-23, scrubbed"
---
# Mob Squad Chase AI and Spawners (Dungeon Life)
Skills: [[skill_npcs_ai]] (+ [[skill_horror_design]], [[skill_optimization]])
Source: `JamieFristrom/dungeonlife` gamesrc/src/ServerStorage/TS/MobServer.ts
- Mostly stateless AI: each tick re-decides from the world. Only memory = `lastSpottedEnemyPosition`. Fewer bugs than big state machines.
- Tick order: equip weapon if missing -> find closest VISIBLE target within 80 studs (raycast) -> if in weapon range and not on cooldown, stop and attack -> else move toward last seen spot -> else idle anim.
- Squad memory: if I see nobody, ask my spawner crew; any mate's last sighting (or a dead mate's, kept on the spawner) becomes my goal. Mobs hunt as a pack.
- Chase a remembered POINT, not the player's part, so it keeps going after the player breaks line of sight (great for horror "it heard you").
- Stop a bit short of range: `MoveTo(myPos + dir * (dist - range))`, because Humanoids overshoot.
- Anti-clump: add push away from each mob (`(me - other).Unit / dist`), times a push factor; skip moving when total vector < 4 studs to avoid jitter. It is O(n^2), keep mob count small.
- Speed scales with need: `WalkSpeed = math.min(16, totalVec.Magnitude)`, so mobs slow as they arrive.
- Spawner rules: update every 0.5 s; only when >=1 hero; global cap 40; per spawner cap 5; one spawn per 10 s; `OneUse` boss spawner runs only if no human monsters.
- Spawn parts carry config as children (`CharacterClass` StringValue, `OneUse` BoolValue): designers place parts, no code edits.
- HSP: forest creature = 1-2 hunters, 60-80 stud sight with raycast, shared "last heard" point from noise events, slower walk when searching.
Related: [[d_pathfinding_modifiers_links]] · [[l_round_state_machine_patterns]] · [[l_undead_spawn_ghost_fx]]
