> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-physics
source: "Google Drive folder 'aihivemind' (brain/physics), imported 2026-10-23, scrubbed"
---
# Network Ownership, Sleep System and Physics Units
Skills: [[skill_physics]] (+ [[skill_scripting_luau]] [[skill_optimization]])
Source: `creator-docs/content/en-us/physics/{network-ownership,sleep-system,units}.md`
- Server owns all anchored parts (cannot change). Unanchored parts near a character auto-transfer to that client.
- Setting owner on one assembly of an unanchored mechanism sets it for the whole mechanism.
- Vehicles: on VehicleSeat.Occupant change, server calls seat:SetNetworkOwner(player); on exit SetNetworkOwnershipAuto(). Give loose cargo on the vehicle the same owner.
- SetNetworkOwner(nil) for critical objects stops client control but adds jitter for nearby players; use sparingly.
- Client-owned parts are unverified: client can teleport them and fire Touched the server never saw.
- Debug: Studio Visualization Options > Network owners shows colored outlines while playtesting.
- Sleep: assembly sleeps below ~0.33 studs/s linear, 0.42 rotational, 0.24 studs/s2 accel; neighbor moving >0.48 wakes it. Very slow actuated movers can fall asleep - push speed above threshold.
- Big assemblies sleep at lower angular speed (threshold measured on bounding sphere).
- Units: 1 stud = 28 cm, 1 RMU (mass) = 21.952 kg, time in seconds. Use these to tune forces/stiffness from real numbers.
Related: [[e_assemblies_constraints_collisions]] · [[f_constraints_doors_elevators]] · [[j_server_security_validation]]
