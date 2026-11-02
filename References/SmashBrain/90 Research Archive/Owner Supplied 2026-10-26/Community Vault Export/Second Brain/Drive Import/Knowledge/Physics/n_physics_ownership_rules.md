> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Physics and Network Ownership Rules
Skills: [[skill_physics]] (+ [[skill_optimization]])
Source: `nonlooped/roblox-suite/roblox-physics/SKILL.md`, `roblox-testing/references/common-bugs-and-fixes.md`
- Use constraints (AlignPosition, AlignOrientation, LinearVelocity, VectorForce) not deprecated BodyMovers.
- Don't set CFrame every frame on unanchored parts; drive with forces/constraints.
- Anchor only what must be static; anchoring parts inside an assembly splits it.
- Vehicles/held items: `SetNetworkOwner(driver)` for responsive input; avoid ownership churn.
- `Touched` from client-owned parts is not trustworthy for damage; confirm on server (distance, raycast).
- Jitter = fighting constraints or wrong owner; visualize both in Studio (Physics settings: show constraints/owners).
- Actuated joints can sleep early; nudge or wake when needed.
Related: [[e_assemblies_constraints_collisions]] · [[f_constraints_doors_elevators]] · [[g_physics_props_constraints]]
Linked from: [[n_npc_pathfinding_state_rules]]
