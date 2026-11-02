> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Minimal UI Demo

Owner 2026-10-05: "make me an example of minimalistic UI in Place1 ... not too vibrant but not too boring. minimalistic same layout, all menus look and match the style". Built in Place1 (an unsaved baseplate) as StarterPlayerScripts.MinimalUIDemo. Source: `.tools/MinimalUI/MinimalUIDemo.luau`. Related: [[Design Rules]], [[Roll a Lumberjack UI Look Prompt]].

- **Layout**: Build A Nest's. 2x3 tiles on the left (Shop, Index, Rebirth, Daily, Codes, Settings), NEXT GOAL bar at the top middle, cash at the bottom left, Roll at the bottom middle, boosts at the bottom right (timer above, effect below).
- **Style**:
  - Chrome: dark slate panels (30,34,48), thin 1.5 px strokes, soft corners (12-18).
  - Colour: comes from the icon-pack icons plus ONE soft accent per menu (apricot shop, sky index/codes, lilac rebirth, mint daily, slate settings).
  - Type: FredokaOne for titles and numbers, Builder Sans Medium/Bold for everything else.
- **Signature**: a short accent line under each tile label (it grows on hover), and the same accent line under every window header.
- **Buttons**: only the main action (Roll), Claim and Redeem are filled with an accent; Robux buttons are apricot. Everything else is raised slate with an accent outline.
- **Menus**: Shop (Featured / Boosts / Passes, 2-column cards), Index (5-column grid, locked = black silhouette), Rebirth (progress first, then the button, then what changes), Daily (7 days, today outlined, claimed = check), Codes (box + Redeem + hint), Settings (sliders + toggle).
- **Behaviour**: demo only. Every buy / claim / redeem shows a toast. Test hook: `PlayerGui.MinimalOpen:Fire("Shop")`.
- **Phones**: same layout, scaled (k = clamp(min(vp.X/1400, vp.Y/860), 0.5, 1.15)); windows fit 92% x 88% of the screen.
- **Lesson**: a UIGridLayout with CellSize (1/n, -pad*(n-1)/n) can wrap the last column from pixel rounding. Subtract 1 px and set FillDirectionMaxCells.

## Touchdown Valley version (2026-10-05)
Owner: "football themed someone says game is called touchdown valley". Built `.tools/MinimalUI/TouchdownValleyUI.luau` from the minimal demo; it's StarterPlayerScripts.TouchdownValleyUI in Place1 (MinimalUIDemo is disabled there).
- **Palette**: night-stadium slate (24,34,38); accents turf green, gold (Robux / shop), jersey red (Promote), sky (Roster / Codes).
- **Signature**: the header line is a yard line in the menu colour, with white hash marks every 40 px.
- **Renamed**: Roll -> Draft (a 🏈 emoji, which renders in Roblox), Index -> Roster (trading-card tiles: the position QB/RB/WR... big in the rarity colour, "Rookie/Pro/Rare/Epic/Legend QB" under it), Rebirth -> Promote (League High School -> Varsity, roster spots 6 -> 8, cash x1 -> x1.5). Code KICKOFF.
- **Window size**: windows fit 74% of the screen height, so the NEXT GOAL bar and the main button stay visible (fixed in both demos).
- "Touchdown Valley" is just a suggested name - it has NOT been checked on Roblox search yet.
