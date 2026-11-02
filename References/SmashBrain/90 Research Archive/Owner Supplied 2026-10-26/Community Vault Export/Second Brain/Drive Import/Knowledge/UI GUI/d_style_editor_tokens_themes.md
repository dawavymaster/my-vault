> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Style Editor: StyleSheets, Tokens, Themes
Skills: [[skill_ui_gui]] (+ [[skill_design_general]], [[skill_studio_workflow]])
Source: `roblox-docs/ui/ui-styling/`
- Style Editor (UI tab -> Create Design) builds a ReplicatedStorage tree: StyleSheets/StyleSheet, Tokens/TokenSheet, Themes/General/ThemeA, ThemeB.
- Tokens = named values (attributes) on a TokenSheet: colors ($Gold #ffcc00, $Magenta #ff0099), fonts ($Oswald), numbers ($Text32), UDim2 sizes ($SquareL), UDim ($Rad20), tweens.
- Rules use CSS-like selectors. Class rule (e.g. Frame, TextLabel) styles every instance of that class; set properties to tokens via "Link Token".
- Tag rule (`.ButtonPrimary`): apply tag with CollectionService/"Apply Tag" to chosen objects only.
- Modifier rule: a pseudo-instance (`::UICorner`) adds a UICorner/UIStroke to every matched object without inserting them by hand.
- State rule (`:Hover`, `:Press`, `:NonInteractable`) on buttons changes BackgroundColor3/Rotation when hovered/pressed.
- Transition: add a Transition to a property (e.g. `1, Quad, Out, 0` or token $CubicOut = Duration 1.25, Cubic, Out) so state changes tween.
- Queries: `@ViewportDisplaySize` Large/Medium/Small or custom `@StyleQuery` conditions change TextSize per screen size.
- Themes: ThemeA/ThemeB hold the same token names with different values ($BackColor gold vs magenta). Switch the active theme to reskin the whole UI at once.
- Rules + tokens beat per-object property editing: one change updates all UI.
Related: [[ui_theme_system]] · [[b_one_layout_many_skins]] · [[d_ui_modifiers_corner_stroke_gradient]]
Used in: [[lesson_screenshot_check]]
Linked from: [[m_studio_plugin_building]]
