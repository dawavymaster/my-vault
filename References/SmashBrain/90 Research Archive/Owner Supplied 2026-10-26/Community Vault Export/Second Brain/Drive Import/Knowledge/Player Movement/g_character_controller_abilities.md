> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-player-movement
source: "Google Drive folder 'aihivemind' (brain/player_movement), imported 2026-10-23, scrubbed"
---
# Character Controllers, Abilities and Avatar Settings
Skills: [[skill_player_movement]] (+ [[skill_physics]], [[skill_avatar_characters]])
Source: `roblox-docs/studio/explorer` (Character-Model-*), `studio/general` (Avatar-Settings-*), `studio/properties` (StarterPlayer-*, LinearVelocity-*)
- ControllerManager in the character swaps sub-controllers: GroundController, AirController, ClimbController, SwimController (physics-based, replaces Humanoid states).
- Character Controller Library: AbilityManagerActor + Abilities folder (Climbing, Crouching, Sprinting, Swimming, Jumping, Sliding, Dead...) each as a module you can toggle.
- Avatar Settings window: Preset, Body, Clothing, Accessories, Movement; Collision Default / Single Collider / Legacy; Animation Standard R15 or R6; Player Choice vs Custom clips.
- StarterPlayer camera: CameraMaxZoomDistance (128 default), CameraMinZoomDistance 0.5, CameraMode Classic/LockFirstPerson, DevCameraOcclusionMode Zoom/Invisicam.
- DevComputer/TouchMovementMode Scriptable lets you write your own controls; EnableMouseLockOption off removes shift-lock.
- Movers: LinearVelocity, SpringConstraint need Attachment0 set (Studio warns when unassigned); set MaxForce.
- Tool: RequiresHandle, CanBeDropped, ManualActivationOnly, Grip CFrame offsets.
- HSP: horror usually locks first person (CameraMode LockFirstPerson) and disables mouse lock toggle.
Related: [[g_input_action_system]] · [[g_physics_props_constraints]]
Linked from: [[i_camera_settings_scripting]] · [[k_sprint_stamina_head_look]] · [[l_buffer_replication_actors]]
