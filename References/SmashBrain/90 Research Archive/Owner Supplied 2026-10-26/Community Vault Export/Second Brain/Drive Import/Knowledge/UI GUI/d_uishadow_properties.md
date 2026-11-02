> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UIShadow Drop Shadows
Skills: [[skill_ui_gui]] (+ [[skill_design_general]])
Source: `roblox-docs/ui/ui-objects/UIShadow-*`
- UIShadow is a modifier child (like UICorner) that draws a soft shadow/glow for its parent; no extra ImageLabel needed.
- BlurRadius (UDim, scale or offset) controls softness; ~0.75 scale = very soft halo.
- Color + Transparency: dark maroon at 0 = heavy shadow; white at 0.6 = faint light glow. A gradient color makes neon glows.
- Offset (UDim2) moves the shadow; e.g. 14px X / 6px Y for a light-from-top-left look, or scale (15%/10%) to keep it proportional.
- Spread grows the shadow before blur (offset px or scale).
- Inset = true puts the shadow inside the shape (pressed/recessed look).
- Mode = Shape (follows the frame) or Text (follows the glyphs).
- ShowBehindParent: false lets the shadow show through a see-through parent; true hides it behind the parent's fill.
- Use for: pressed button state (Inset), selected-card glow, readable floating text.
Related: [[d_ui_modifiers_corner_stroke_gradient]] · [[horror_ui_extras]]
Used in: [[model_making]]
