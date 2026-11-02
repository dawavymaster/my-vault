> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Physical Properties, Constraints and Pathfinding Tags
Skills: [[skill_physics]] (+ [[skill_npcs_ai]])
Source: `roblox-docs/studio/properties` (Pathfinding*, SpringConstraint-*, LinearVelocity-*), `studio/material-manager/Physical-Properties`, `resources/mystery-of-duvall-drive` (hingeconstraint-properties)
- CustomPhysicalProperties: Density, Elasticity, Friction, ElasticityWeight, FrictionWeight (ex: Density 0.9, Elasticity 0, Friction 0, FrictionWeight 100 for slippery ice).
- Collision props: CanCollide, CanQuery (raycasts), CanTouch (Touched), CollisionGroup. Invisible trigger zone = Transparency 1, CanCollide off, CanQuery off, CanTouch on.
- HingeConstraint ActuatorType Motor + AngularVelocity + MotorMaxTorque spins doors/fans; Servo for target angles.
- PathfindingModifier (Label e.g. DangerZone, PassThrough) on parts changes NPC path cost; set costs in CreatePath({Costs={DangerZone=math.huge}}).
- PathfindingLink between two attachments (Label UseBoat, IsBidirectional) lets agents use jumps, ladders, boats.
- Endorsed NPC kit models (robots, soldiers, zombie) are a quick start for enemies.
- DragDetector on a model gives click-drag interaction (drawers, doors) without custom scripts.
Related: [[g_character_controller_abilities]] · [[g_explorer_properties_tricks]]
Linked from: [[m_vehicle_chassis_architecture]] · [[n_physics_ownership_rules]]
