> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# ImageButton States, Billboard/SurfaceGui, ProximityPrompt
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_roblox_api]])
Source: `roblox-docs/ui/button-text-input/`, `ui/in-experience/`, `ui/proximity-prompt/`, `ui/ui-animation/`
- ImageButton has Image, HoverImage, PressedImage: give 3 versions (normal, lighter, darker/shifted) for instant feedback.
- Mobile action button (sprint) sits bottom-right above the jump button; can be made with ContextActionService or an ImageButton.
- Buttons in a ScreenGui = on screen; inside a SurfaceGui on a part = clickable screen in the world (console, keypad).
- BillboardGui (on a part/attachment) always faces camera: name tags, hearts, markers. LightInfluence 0 = full bright in dark; 1 = lit by scene light.
- SurfaceGui Brightness 0-10 makes screens glow (10 = neon monitor in a dark room). LightInfluence 0 keeps it unlit.
- ProximityPrompt: insert under a part or Attachment (e.g. MetalDoor > Attachment > ProximityPrompt). Shows ObjectText (top), ActionText (big), KeyboardKeyCode/GamepadKeyCode.
- MaxActivationDistance sets range; HoldDuration for hold-to-use; RequiresLineOfSight.
- Exclusivity: OnePerButton (one prompt per key), OneGlobally (only nearest), AlwaysShow (all visible).
- Handle `prompt.Triggered:Connect(function(player) ...)` on the server.
- Put shared UI tween code in a ModuleScript in ReplicatedStorage (AnimateUI) and require it from LocalScripts.
- HSP: doors/flashlights use ProximityPrompt with Exclusivity OneGlobally to avoid prompt spam; BillboardGui LightInfluence 1 so tags fade in darkness.
Related: [[d_udim2_anchor_layout_basics]] · [[horror_ui_style]] · [[d_highlight_object_properties]]
Linked from: [[d_avatar_editor_context_menu]] · [[d_humanoid_name_health_display]] · [[k_reactive_ui_fusion_react]] · [[n_ui_world_gui_gotchas]]
