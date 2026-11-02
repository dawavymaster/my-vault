> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Path2D Lines and Curves in UI
Skills: [[skill_ui_gui]]
Source: `roblox-docs/ui/2D-paths/`
- Path2D draws vector lines/curves inside a GuiObject; editor widget has Select, Add Point, Add Tangent, Done.
- Control points are stored relative to the parent (scale %), so the path rescales with the frame.
- Add Point clicks extend from the end; clicking on a segment inserts between points; drag to move.
- Tangent markers (left/right) bend segments into Bezier curves; right-click a point: Break Tangents (sharp corner), Clear Tangents, Delete Tangent, Delete Point.
- Style with Color3 and Thickness (thin grey guide vs thick red route); ZIndex layers several paths.
- Uses: map routes, quest arrows, graph lines, decorative swirls, connection lines in skill trees.
- HSP: thin dashed-looking red path on a ranger map showing a trail.
Related: [[d_udim2_anchor_layout_basics]] · [[horror_ui_extras]]
