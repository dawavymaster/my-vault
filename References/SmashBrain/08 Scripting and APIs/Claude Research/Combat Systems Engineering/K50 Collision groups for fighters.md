---
title: K50 Collision groups for fighters
tags: [research, combat, physics, collision-groups, roblox]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K50 Collision groups for fighters

**Purpose:** decide what fighters physically collide with during combat, so knockback, dashes and ragdolls do not shove, stack or launch other players by accident, while hit queries still find them.

## Mechanism

Collision groups let parts in one named group ignore parts in another (`WorldRoot:RegisterCollisionGroup`, `CollisionGroupSetCollidable`, `BasePart.CollisionGroup`). Spatial queries take a `CollisionGroup` field too: parts in groups that do not collide with the query's group are skipped. `CanQuery` is separate: a non-colliding part can still be found by queries if `CanQuery` is true.

So physical collision and hit detection are independent controls:
- **Physics:** fighter body versus fighter body, fighter versus map, cosmetics versus everything.
- **Queries:** hurtbox parts are found by hit queries regardless of physical collision, as long as the query's group collides with theirs (or the query uses the Default group and the hurtbox group collides with Default).

## Proposal for Smash Universe

| Group | Collides with | Members |
|---|---|---|
| `Fighters` | Map (Default) | Character body parts |
| `FighterNoBody` | Map only, not Fighters | Bodies during knockback, dashes and ragdoll (temporarily) |
| `Cosmetic` | Nothing | Capes, shells, hair, wings, VFX carriers (also `CanQuery = false`) |
| `Hurtbox` | Nothing physically | Dedicated hurtbox parts ([K10](K10%20Hurtbox%20model%20for%20blocky%20R6.md)); queried through include lists |

Whether fighters should collide with each other at all is a design choice: battleground-style games often let bodies pass through to avoid body-blocking griefing and launched-player pile-ups. The forum knockback thread suggests disabling character-character collision when a pushed target rides or collides with the attacker (lead).

## Luau sketch (server setup)

```lua
local PhysicsService = game:GetService("PhysicsService") -- ponytail: newer WorldRoot methods also exist; use whichever the place already uses
for _, g in { "Fighters", "Cosmetic", "Hurtbox" } do
	if not PhysicsService:IsCollisionGroupRegistered(g) then PhysicsService:RegisterCollisionGroup(g) end
end
PhysicsService:CollisionGroupSetCollidable("Fighters", "Fighters", false)
PhysicsService:CollisionGroupSetCollidable("Cosmetic", "Default", false)
PhysicsService:CollisionGroupSetCollidable("Cosmetic", "Fighters", false)
PhysicsService:CollisionGroupSetCollidable("Cosmetic", "Cosmetic", false)
```

Note: the WorldRoot reference lists `RegisterCollisionGroup` and `CollisionGroupSetCollidable` on `WorldRoot` as well; check which API the place uses before adding a second style.

## Failure checklist
- Hurtbox in a group the query's group ignores (nothing ever hit).
- Cosmetic parts left colliding (capes launching players).
- Fighter-fighter collision on during knockback (pile-ups, flings).
- Ragdoll limbs in the Fighters group colliding with the attacker.

## Sources
- [WorldRoot reference: collision group methods](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) (method list read).
- [OverlapParams.CollisionGroup](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams) and [BasePart.CanQuery](https://create.roblox.com/docs/reference/engine/classes/BasePart) (read).
- [Collisions guide](https://create.roblox.com/docs/workspace/collisions) (skimmed collision filtering).
- DevForum knockback thread (lead).

## Evidence limits
Current collision groups in the live place were not inspected; PhysicsService versus WorldRoot API preference not verified.

## Next exercise
List collision groups in the live place (read-only, in a Studio session the owner runs) and check what `Fighters` collides with.

Related: [K Combat Systems Engineering](INDEX.md) · [K09 Query params configuration](K09%20Query%20params%20configuration.md) · [K49 Ragdoll on blocky R6](K49%20Ragdoll%20on%20blocky%20R6.md)
