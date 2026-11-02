> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# UIListLayout Flex, Safe Areas and Studio UI Props
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_roblox_api]])
Source: `roblox-docs/engine-api/classes/UIListLayout`, `engine-api/enums/ScreenInsets`, `studio/properties` (GuiObject-*, ScreenGui-*), `studio/explorer` (UI*, Styling-*)
- UIListLayout FillDirection Horizontal/Vertical; Wraps=true flows items to the next line.
- HorizontalFlex / VerticalFlex: None, Fill, SpaceAround, SpaceBetween, SpaceEvenly; ItemLineAlignment Start/Center/End/Stretch on the cross axis.
- Per item UIFlexItem FlexMode: Fill, Grow (takes spare space), Shrink (gives up space) - tabs that stretch with 3 or 6 entries.
- SortOrder LayoutOrder (numbers) beats Name sorting for stable menus.
- ScreenGui.ScreenInsets: DeviceSafeInsets avoids notch/cutout; CoreUISafeInsets/TopbarSafeInsets avoids Roblox top bar; None = full bleed (backgrounds only).
- GuiObject basics: AnchorPoint (0.5,0.5 centers), Size/Position in {scale, offset}, AutomaticSize XY for text boxes, ZIndex for overlap, UICorner CornerRadius (0,8).
- Other layouts: UIGridLayout, UITableLayout (rows of cells), UIPageLayout (swipe pages), UIDragDetector for draggable panels.
- Styling: StyleSheet in ReplicatedStorage with Rules (#ModalFrame, .ButtonPrimary), Tokens and Themes; StyleLink under ScreenGui applies it; Studio warns when a style overrides a prop.
- UIGradient Color/Transparency open sequence editors for gradients.
Related: [[ui_theme_system]] · [[horror_ui_style]] · [[g_engine_api_visual_refs]]
Linked from: [[g_roblox_font_picks]] · [[n_ui_world_gui_gotchas]]
