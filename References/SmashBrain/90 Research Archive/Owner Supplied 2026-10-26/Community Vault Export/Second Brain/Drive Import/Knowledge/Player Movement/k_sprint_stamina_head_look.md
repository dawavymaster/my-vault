> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-player-movement
source: "Google Drive folder 'aihivemind' (brain/player_movement), imported 2026-10-23, scrubbed"
---
# Sprint, Stamina, Head Look, State Machine
Skills: [[skill_player_movement]] (+ [[skill_animation]])
Source: `gist ImXirvin/142439248f677f86997c9e1f3286d49f (MovemenController.lua); griffin-lora/rbx-character-controller/src`
- Sprint via `ContextActionService:BindAction("Sprint", fn, true, LeftShift, ButtonX)` -> mobile button + gamepad for free.
- Store state as attribute (`humanoid:SetAttribute("sprinting", true)`); one listener sets WalkSpeed from config. Single source of truth.
- Stamina drain loop while sprinting; at 0 force sprint off. Block jump when stamina too low with `SetStateEnabled(Jumping, false)`.
- Gotcha: stamina/speed on client = exploitable; server should cap WalkSpeed or own stamina for competitive games.
- Head look: each RenderStepped, angle from camera to head; rotate Neck.C0 (and Waist.C0 at ~0.5x) from the ORIGINAL C0 with lerp 0.25. Neck only for R6.
- Gotcha: client Motor6D C0 changes do not replicate; send look angle on UnreliableRemoteEvent at ~10 Hz if others must see it.
- Hook gate pattern: `RegisterHook("sprint", fn)` lets other systems veto (carrying item, injured). Bug in gist: id from `#dict + 1` is always 1 -> hooks overwrite; use a counter.
- Fall damage: on FreeFalling/Landed read `-HumanoidRootPart.AssemblyLinearVelocity.Y` vs threshold.
- State machine (char-controller): states with init/start/stop, `setState(id)` stops old then starts new. Clean way to add slide, crouch, climb.
- Avoid old APIs from that repo: `SetPrimaryPartCFrame` -> `PivotTo`, `tick()` -> `os.clock()`, `.Velocity` -> `AssemblyLinearVelocity`.
Related: [[g_character_controller_abilities]] · [[k_custom_camera_rig]] · [[g_input_action_system]]
