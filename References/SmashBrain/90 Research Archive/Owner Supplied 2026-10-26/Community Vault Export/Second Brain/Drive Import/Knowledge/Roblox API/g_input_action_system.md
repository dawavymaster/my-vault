> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-roblox-api
source: "Google Drive folder 'aihivemind' (brain/roblox_api), imported 2026-10-23, scrubbed"
---
# Input Action System (InputContext / InputAction / InputBinding)
Skills: [[skill_roblox_api]] (+ [[skill_player_movement]], [[skill_scripting_luau]])
Source: `roblox-docs/studio/explorer` (ReplicatedStorage-InputContext-*), `studio/properties` (InputBinding-*), `studio/input-action-manager`
- Tree: InputContext (e.g. PlayContext) > InputAction (CharacterSprint, CameraRotate) > InputBinding children (Keyboard, Gamepad, Touch, Mouse).
- InputAction.Type: Bool (sprint, jump), Direction2D (camera/move), etc.
- InputBinding.KeyCode: LeftShift, ButtonY, Thumbstick2, MouseDelta, TouchDelta; directional actions bind Up/Down/Left/Right keys.
- Scale on a binding tunes sensitivity (MouseDelta Scale 0.01); ResponseCurve shapes stick input; Primary/SecondaryModifier for combos.
- Touch: set InputBinding.UIButton to a ScreenGui button (SprintButton) - no custom touch code.
- Scripts listen to action events (OnActivate / Pressed / StateChanged); keep one handler per action, not per device.
- Enable/disable whole contexts to switch control sets (menu vs gameplay vs cutscene).
- Input Action Manager window: add context, add action, add bindings per device in one table.
- Put contexts in ReplicatedStorage/Inputs or StarterGui so each client gets a copy.
Related: [[g_character_controller_abilities]] · [[g_studio_playtest_emulation]]
Linked from: [[g_engine_api_visual_refs]] · [[j_client_input_text_loading]] · [[k_sprint_stamina_head_look]]
