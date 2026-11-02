---
title: UI handoff - Inked Steel
tags: [ui, handoff]
date: 2026-10-12
---
# UI handoff: Inked Steel (2026-10-12)

Read this first if you're picking up the Smash Universe UI redesign in a new session.

- **Live design canvas** (the owner can open it; it's the source of truth): https://claude.ai/code/artifact/56a45b98-6199-42ca-8a41-25441822f2a8
- **Direction note:** [UI direction - Inked Steel](../UI%20direction%20-%20Inked%20Steel.md). It has the audit table, palette, type and Roblox build recipe.
- **This folder:** `canvas/project/` holds the source of every artboard (`.dc.html`) plus `canvas.json` (layout). `canvas/assets/` holds every image they use. Each file is named `<blob-id>_<what>.png`, and the `.dc.html` files reference it as `/_blob/<blob-id>`.

## What the owner approved / asked for
- **Inked Steel look:** gunmetal panels, bevelled gold trim, 3 px ink outlines (#050608), hard 6–7 px offset shadows, halftone only in shadow areas, cut corners. Oswald Bold caps with black stroke for UI text. Bangers is only for callouts (KO!, ULTIMATE READY!).
- **Rejected:** a rounded, chunky "Comic Pop" version (owner: "too AI-like", reverted). Don't bring it back.
- **Keep the existing font** (Oswald Bold).

## Screens (artboards on the canvas)
1. **Current UI audit** (`Main.dc.html`): the owner's screenshots, with what to keep and what to fix.
2. **Style tile** (`StyleTile.dc.html`): palette, type, buttons, hex medallion, comic layer, do/don't.
3. **Heroes menu** (`Heroes.dc.html`): rarity-coloured hero cards, detail panel with stat bars and moveset cards, bottom hex nav.
4. **Shop** (`Shop.dc.html`): daily skins with rarity tag and price/owned state, Character Pack with odds bar, Get Credits row visible above the fold.
5. **Combat HUD** (`CombatHUD.dc.html`). Latest owner-approved layout:
   - **Bottom-left:** hex head portrait, name, slanted health bar (green over red damage trail), ultimate bar + "[T] ULTIMATE READY!", control hints. Bars are 330 px wide so nothing overlaps.
   - **Bottom-centre:** ability buttons X C V G, then a thin gold divider, then Q. Cards are 100×118 with cut corners, an ink frame and a coloured top band. The type colour at the bottom **fades up into the dark card**. **No icons inside ability cards**, just the move name. There's a raised key tab with a gold ring when ready, and a clock-sweep cooldown overlay with seconds.
   - **Top:** round timer + KO counter, kill feed top-right, KO starburst popup.
6. **Loading screen** (`Loading.dc.html`): uses the owner's key art (`e20b2a6b…_loading-key-art.png`) in the big angled panel. It also has a featured-hero panel (still a placeholder), a cream tip caption box, the SMASH UNIVERSE logo, a slanted progress bar with stage text and %, and SKIP LOADING.

## Bottom nav (hex buttons)
The hex medallion shape stays. Each one now has a real icon in its tab colour: Heroes = two people, Collection = stacked cards, Play = filled triangle, Shop = cart, Profile = bar chart with trend line, Settings = sliders. The selected tab lifts 6 px and gets a gold label.

## Open items
- Ability type colours in the Spider-Man mockup are placeholders. Use each hero's real type (blue ranged, red close, green hold & release).
- Hero/skin/featured-hero art needs real Roblox renders. The owner's notes say no AI-generated art, so check the loading key art against that rule.
- Figma first, then build in Studio (per the UI style guide). Add new image ids to `UI_IDS` in LoadingScreen182.
- Thumbnails were explored and deleted. Claude won't draw Marvel/DC characters itself; thumbnails need the owner's own renders.
