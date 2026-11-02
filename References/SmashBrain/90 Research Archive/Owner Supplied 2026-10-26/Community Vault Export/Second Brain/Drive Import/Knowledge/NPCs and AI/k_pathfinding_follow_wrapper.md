> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-npcs-ai
source: "Google Drive folder 'aihivemind' (brain/npcs_ai), imported 2026-10-23, scrubbed"
---
# NPC Pathfinding Follow Wrapper
Skills: [[skill_npcs_ai]] (+ [[skill_horror_design]])
Source: `ve1yn/EasyMath/EasyMath/Modules/Pathfinding.lua, README.md`
- `PathfindingService:CreatePath({AgentRadius=2, AgentHeight=5, AgentCanJump=true, AgentJumpHeight, AgentMaxSlope})` once per agent size.
- `pcall(path.ComputeAsync, path, hrp.Position, goal)`; bail if error or `path.Status ~= Success`.
- Copy waypoints to {Pos, Jump = wp.Action == Jump}; walk with `humanoid:MoveTo(pos)`, on `MoveToFinished` go to next, jump when flagged.
- Guard flag (`_movingTo`) so a new compute doesn't start mid-walk; disconnect old MoveToFinished conn before new path.
- Targets: accept player/model/part/Vector3, resolve to a position every repath.
- Two modes: Linear (plain waypoints) vs Advanced (smoothed: skip/curve between waypoints for natural chase).
- Play walk/run anim tracks by state; stop others first so tracks don't stack.
- Gotchas: MoveTo times out after ~8s; repath every 0.5-1s for moving targets; listen to `path.Blocked`; set NPC network owner to server (`SetNetworkOwner(nil)`) to stop jitter.
- Optional touch damage with cooldown per victim.
- HSP monster: repath on interval, direct MoveTo when line-of-sight raycast is clear.
Related: [[d_pathfinding_modifiers_links]] · [[k_maid_binder_cleanup]] · [[horror_lighting_moods]]
