> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-17
seat: HUD/UI (R5)
---
# TAE copy audit R5 - HUD (owner item 1 of OWNER_FEEDBACK_2026-10-17b)
Ours = FB_33 (1907 x 840 capture, before R5). TAE = OVH_01 / 02 / 03 / 21 / 22 / 23 (1920 x 1056). Pixel values are read off the
pictures (ASSUMED +-5 px). Owner orders override TAE where they differ (marked OWNER).

| # | Element | TAE | Ours before (FB_33) | R5 change | Status |
|---|---|---|---|---|---|
| 1 | Left tile plate | black ~3 px rim, near-see-through dark box | olive-brown studded plate | black 3 px rim + black box at 0.87 transparency, no studs (Shop keeps its rainbow rim) | done (OWNER item 2) |
| 2 | Left grid size | 2 x 2, ~125 px tiles, ~18 px gaps | 2 x 3 (UFOs tile made a 3rd row), 125 px | 2 x 2 again (UFO tile removed), 114 design x 1.1 = 125 px, 16 gap | done |
| 3 | Left grid position | rows 390-662 (block centre ~0.50 H) | top at ~310, 3 rows -> dragged down to ~632 | centred in the free band between Roblox's top bar and the stats block | done (OWNER item 3) |
| 4 | UFOs tile | none | 5th left tile "UFOs" | removed; the UFOs window opens from a hub stand circle Menu = "UFOs" (world seat builds the stand) | done (OWNER item 5) |
| 5 | Right column | egg (red) / paw (orange) ~92 px, wheel ~110 px + "Spin (1)" | 88 design (~97 px) | = the left tile size (114 design, 125 px), wheel 126 design | done (OWNER item 4: bigger than TAE on purpose) |
| 6 | Right column x | ends ~45 px from the right | 42 design | unchanged | same |
| 7 | Stats block | 4 lines, ~50 px gradient text, black outline, icon left | 4 lines, 46 design (~51 px) | unchanged | same |
| 8 | Bottom hotbar | 5 tool slots (UNEQUIP + tools) | pet hotbar (UNE + pets + eggs) | removed | done (OWNER item 7) |
| 9 | Event bar | top-right, SLANTED "Gold Event In: 49:21" (also shows the countdown) | slanted, centre, showed upcoming | straight, live events only, shake every 2-3 s, gold moving rim | done (OWNER item 9 overrides TAE) |
| 10 | Event tile | bottom-right gold coin tile "Gold / 0:30" ~90 px | dark olive studded tile | gold plate + sliding gold shine + pulse | done (OWNER item 9) |
| 11 | Top bar row | [backpack][gear][31][UPD 3 pill] | [gear][31][quests][UPD][gift] | unchanged | minor diff kept (our extra buttons are our systems) |
| 12 | Offer (top right) | rainbow 2-line title + render + green R$ price | same pattern | unchanged | same |
| 13 | Offline banner | "You make $X Offline A Day!" top centre | same | unchanged | same |
| 14 | Claim popups | none (claim = money ticks up) | "QUEST DONE! ... Tap to close" cards | removed: claims show a small "+reward" pop + one sound; purchases keep the thank-you card | done (OWNER item 6) |
| 15 | Slow Mode toggle | under the left grid | none | not copied (TAE-only system; not in our spec) | open - IDEAS_BACKLOG if wanted |
| 16 | Growing Eggs ">" tab | flush on the panel's left edge | ran 14 px under the see-through body (FB_36) | tab sits fully outside, rims meet | done (OWNER item 18) |
| 17 | Fonts / outlines | bold rounded, white + thick black outline | same kit (U.txt) | unchanged | same |

Verification: see STATUS line R5 HUD (screenshots V13_hud_*.jpg in `UFO for Eggs\Screenshots\`).

## Owner additions 39-41 (later the same day)
- 39: wheel HUD icon back to the pack's 2nd Outline Wheel (78405795265452); the custom Wheel2 is no longer used.
- 40: UPD pill -> round news icon only; hover / gamepad selection shows a small UPD tip; tap opens the Update Log window (C.UPDATE_LOG).
- 41: no black rim on icon tiles (left grid, egg / paw, event tile; the Shop keeps its rainbow rim); icons sized 0.8 inside their plate so nothing sticks out (row 1 above is superseded for the rim).
