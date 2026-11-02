> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-npcs-ai
source: "Google Drive folder 'aihivemind' (brain/npcs_ai), imported 2026-10-23, scrubbed"
---
# NPC Pathfinding and State Rules
Skills: [[skill_npcs_ai]] (+ [[skill_horror_design]] [[skill_optimization]])
Source: `TabooHarmony/roblox-brain/skills/gameplay/roblox-npc-ai`, `nonlooped/roblox-suite/roblox-npcs`
- `CreatePath{AgentRadius, AgentHeight, AgentCanJump, Costs={Water=20, Danger=math.huge}}`; Costs keys = Enum.Material names or PathfindingModifier labels; math.huge = blocked.
- pcall `ComputeAsync`; check `Status == Success`; walk waypoints with MoveTo + MoveToFinished; Jump action -> `humanoid.Jump = true`.
- Listen to `path.Blocked` and recompute with a retry cap. Never compute every frame.
- Max ~3000 studs per path; split long trips into segments.
- Doors: PathfindingModifier `PassThrough = true`; gaps/ladders: PathfindingLink.
- State machine idle -> patrol -> chase -> attack -> (lost) idle; flee on low HP; dead. Transitions own cleanup (stop tracks, cancel paths).
- Detection cheapest first: distance, then FOV via `forward:Dot(dirToTarget) > cos(angle)`, then Raycast LOS last. Hearing is a separate signal.
- AI runs on server; stagger NPC ticks across frames by count. `SetNetworkOwner(nil)` stops client physics control of NPC (not full security).
- HSP monster: chase repath every ~0.3-0.5 s, not per frame; last-seen position when LOS breaks.
Related: [[d_pathfinding_modifiers_links]] · [[n_physics_ownership_rules]]
