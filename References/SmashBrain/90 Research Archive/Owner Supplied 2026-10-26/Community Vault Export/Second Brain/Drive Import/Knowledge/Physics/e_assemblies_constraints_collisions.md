> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Assemblies, Constraints and Collisions
Skills: [[skill_physics]] (+ [[skill_building_parts]], [[skill_optimization]])
Source: `roblox-docs/physics/assemblies`, `constraints`, `collisions`, `adaptive-timestepping`
- Assembly = parts joined by welds/rigid joints, moves as one; anchoring any part anchors the whole assembly; a broken joint splits it.
- Mechanical constraints link two Attachments: set Attachment0/Attachment1 in Properties (click picker, then the attachment in Explorer).
- Mover constraints: LinearVelocity (MaxForce e.g. 1000), AngularVelocity, AlignPosition, AlignOrientation (can use one attachment + world target).
- Spring/Rope/Hinge/Prismatic need correct attachment orientation: primary axis (yellow arrow) must point along motion; flipped axes = wrong behaviour.
- Rope example: tool Handle + RopeConstraint + hanging Lantern part = swinging lantern (great for HSP).
- Collisions: `CanCollide`, `CanTouch` (Touched events), `CanQuery` (raycasts); CollisionGroups via `PhysicsService:RegisterCollisionGroup` + `CollisionGroupSetCollidable`.
- Workspace `PhysicsSteppingMethod = Adaptive` runs simple parts at 60Hz and hard ones at 120-240Hz; use Fixed only for very stiff mechanisms.
- Check physics cost in MicroProfiler (worldStep, islands, solver time).
- Unanchor only what must move; anchored static map = near-zero physics cost.
Related: [[e_mesh_import_fidelity_lod]] · [[e_cframe_positioning_patterns]] · [[lesson_string_light_cord]]
Used in: [[lesson_catalog_accessory_as_prop]] · [[lesson_trim_ring_overlap]]
Linked from: [[e_tools_and_leaderboards]] · [[i_raycasting_params]] · [[j_network_ownership_sleep_units]] · [[m_vehicle_chassis_architecture]] · [[n_physics_ownership_rules]]
