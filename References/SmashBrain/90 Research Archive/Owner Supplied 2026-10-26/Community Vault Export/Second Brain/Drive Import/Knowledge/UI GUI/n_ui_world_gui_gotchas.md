> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UI and World-GUI Gotchas
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]])
Source: `nonlooped/roblox-suite/roblox-user-interfaces/SKILL.md`, `sentinelcore/roblox-skills/roblox-gui/SKILL.md`
- ScreenInsets = CoreUISafeInsets for anything tappable (avoids topbar and notches). DisplayOrder orders ScreenGuis; ZIndex orders inside one.
- SurfaceGui/BillboardGui buttons only take input when the gui lives in the player's PlayerGui (use `Adornee` to point at the part) and the part has `CanQuery = true`. BillboardGui also needs `Active = true`.
- SurfaceGui flicker or dark: `LightInfluence = 0`, avoid paper-thin parts; use `ZOffset` when stacking several on one face.
- BillboardGui showing through walls: `AlwaysOnTop = false`. Use `StudsOffset` (camera space) vs `StudsOffsetWorldSpace` (world axes).
- Use `Activated` on buttons (mouse, touch, gamepad) over MouseButton1Click.
- Scale + AnchorPoint + UIAspectRatioConstraint; set AnchorPoint before tweening. `TextScaled` or UITextSizeConstraint for mobile text.
- `Text` is not tweenable; tween Position/Size/Transparency, or tween a NumberValue and write text on change.
- ViewportFrame does not render ParticleEmitter, Beam or Trail; fake with 2D sprites.
- Tween one CanvasGroup instead of dozens of children (fade whole panel).
- Rows/columns: UIListLayout (with flex) + AutomaticSize + UIPadding, not manual positions; survives long translated text.
- Hide default UI with `StarterGui:SetCoreGuiEnabled(Enum.CoreGuiType.X, false)` (client).
- Test with Device Emulator at phone size and lowest graphics.
Related: [[d_buttons_world_guis_prompts]] · [[d_udim2_anchor_layout_basics]] · [[g_ui_flex_layout_safe_areas]] · [[h_cross_platform_accessible_ui]]
