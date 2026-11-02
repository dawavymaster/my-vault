> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UICorner, UIStroke and UIGradient Settings
Skills: [[skill_ui_gui]] (+ [[skill_color_theory]], [[skill_typography]])
Source: `roblox-docs/ui/ui-objects/UICorner-*, UIStroke-*, UIGradient-*`
- Modifiers are child objects of a GuiObject; insert them under the Frame/Label/Button they style.
- UICorner.CornerRadius is a UDim: Offset 32/64 px gives fixed round corners; Scale 0.5 gives a full pill/circle (50% of the short side). Scale 0.25 = soft card.
- UIStroke on a TextLabel = text outline (great readability over 3D). On a Frame, or ApplyStrokeMode = Border, it outlines the box instead.
- UIStroke.Thickness in px (e.g. 2-4 for HUD, 12 for chunky title). LineJoinMode: Round (soft), Bevel (cut), Miter (sharp corners).
- UIStroke.Transparency fades the stroke only; a child UIGradient under the UIStroke gives a gradient outline.
- UIGradient.Color = ColorSequence, Transparency = NumberSequence (use for fade-to-clear edges).
- Rotation: 0 = left->right, 90/-90 = vertical, 45 = diagonal. Offset (Vector2) slides the gradient (-0.25 / +0.25 moves the midpoint).
- Newer props: Type = Linear / Radial / Elliptical / Conical; Scale stretches it (0.25 tight band, 1.8 wide); TileMode = Clamp / Repeat / Mirror for stripes.
- Animate gradient Offset with TweenService for shine sweeps on buttons.
- HSP: dark panels with 2px desaturated stroke, small CornerRadius (4-8px) to stay gritty, not bubbly.
Related: [[d_uishadow_properties]] · [[ui_theme_system]] · [[horror_ui_style]]
Linked from: [[d_rich_text_tags]] · [[d_style_editor_tokens_themes]] · [[d_udim2_anchor_layout_basics]]
