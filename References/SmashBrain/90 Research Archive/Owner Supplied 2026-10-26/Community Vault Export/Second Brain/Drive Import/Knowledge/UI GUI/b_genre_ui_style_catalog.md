> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
tags:
  - drive-import
  - reference
  - topic-ui-gui
source: "Google Drive folder 'aihivemind' (brain/ui_gui), imported 2026-10-23, scrubbed"
---
# Genre UI Style Catalog (how each look is built)
Skills: [[skill_ui_gui]] (+ [[skill_hud_design]], [[skill_typography]])
Source: `rai/ui-styles/*` (27 style folders)
- Stud wood metal / medieval cartoon: wood plank panels with metal rivets, chunky rounded round buttons (icons only), bold yellow outlined title font with dark stroke.
- Modern cartoon simulator / chunky candy: thick dark outline (UIStroke 3-4px), bright fill, lighter top half (UIGradient) and darker bottom lip for depth; price tags under item icons.
- Glossy bubble: red/pink gradients with a white gloss highlight on the top third; pill buttons; stars over "New score" panels.
- Parchment scroll / modern medieval: torn-edge paper banners, blackletter title, red wax buttons; modern-medieval uses dark round metal slot frames with gold rims for ability/inventory slots over realistic art.
- Neon cyberpunk / holographic HUD: transparent panels, thin cyan/magenta strokes, cut (chamfered) corners, glowing bars; octagon frames. Fake glow = a blurred duplicate image behind, or UIStroke + slight transparency.
- Futuristic racing / racing dashboard: round gauges (speed, rpm, fuel) bottom corners, traffic-light countdown + big GO!, lap timer card with "You Win!" and Continue.
- Glassmorphism / iOS soft: BackgroundTransparency 0.6-0.8 white panels, 1px white stroke, big corners, soft pastel bg; Roblox has no backdrop blur, so fake it with a blurred static image or Lighting BlurEffect when a menu opens.
- Flat material / dark mode pro: no gradients, 4-8px corners, clear grid spacing, +/- steppers and simple bar sliders; color only for state.
- Pixel / 8-bit / 16-bit JRPG: square frames, pixel fonts, digit sprites for numbers, blue-gradient JRPG dialog box with white border; ResampleMode Pixelated.
- Fighting game: split-screen VS character select, huge slanted ROUND/FIGHT/K.O. text, combo "HITS" counter.
- Steampunk brass: brass/copper gears, rivets, pipes framing a yellow-orange panel; heavy serif font.
- Small widgets: Codes box = title, one-line hint, TextBox, green Submit; Settings = icon + label + slider/toggle rows; Damage numbers = pop-up digits with scale tween up then fade, crit in bigger yellow/red; Pet grid = square slots with rarity-colored borders.
Related: [[b_one_layout_many_skins]] · [[b_genre_ui_palettes_hex]] · [[horror_ui_style]] · [[ui_theme_system]]
Linked from: [[c_ui_material_themes]] · [[f_ui_design_process_hierarchy]]
