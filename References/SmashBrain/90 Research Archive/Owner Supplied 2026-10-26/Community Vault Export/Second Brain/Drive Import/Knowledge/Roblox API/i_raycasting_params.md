> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Raycasting with RaycastParams
Skills: [[skill_roblox_api]] (+ [[skill_combat]], [[skill_npcs_ai]])
Source: `creator-docs/content/en-us/workspace/raycasting.md`
- `workspace:Raycast(origin, direction, params?)`; direction length = ray length, max 15,000 studs.
- Between two points: `direction = target - origin` (use `.Unit * range` for fixed range).
- `RaycastParams.new()`: `FilterDescendantsInstances` (list), `FilterType` Exclude or Include, `IgnoreWater`, `CollisionGroup` (string).
- Result is nil on miss; else `.Instance`, `.Position`, `.Distance`, `.Material`, `.Normal`.
- `BasePart.CanQuery = false` hides a part from rays (glass triggers, VFX parts). Needs CanCollide off too to apply.
- Gotcha: with StreamingEnabled, the client may not have far parts, so client rays miss; low-detail imposter terrain/models are not hit.
- Pattern (line of sight): `params.FilterDescendantsInstances = {npcModel}`; ray from NPC head to player head; if `r and r.Instance:IsDescendantOf(playerChar)` then visible.
- Use `.Normal` to align decals/bullet holes; `.Material` for footstep sound choice.
- Do authority checks (hits, damage) on server rays, not client results.
Related: [[e_assemblies_constraints_collisions]] · [[d_pathfinding_modifiers_links]] · [[g_streaming_slim_lod]] · [[g_weapons_kit_config]]
