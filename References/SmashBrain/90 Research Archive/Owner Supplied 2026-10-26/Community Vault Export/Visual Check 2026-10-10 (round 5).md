> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Visual Check 2026-10-10 (round 5) - Egg VS Egg
Play-mode screenshots (full-res, in Reference Images\ as "EVE - Visual check round 5 *.jpg"), compared with the "EVE - BvB*" images. Selftest PASS 224 afterwards. No code was changed by this round (the hatch removal + the sim/board/match/config rewrite are in progress elsewhere, so fight-visual fixes are listed, not made).

## Seen on screen, looks right (BvB-like)
- Pick screen v2: dark screen, 3 separate cards, names on top, grey picture squares, one line, "Free All Eggs" + "Free Reroll", "?" corner balls. Matches "BvB pick screen 2".
- Leaning board with eggs, hearts, corner portraits + egg names, damage numbers only on the eggs (no word pop-ups). Matches "BvB arena big models / fight damage numbers only".
- Powers mid-fight (6): Vampire (red drain dots), Machine Gun (bullets), Cannon (turrets), Zone (pink discs), Cell (Frog splits into 4 numbered cells), Dice (enemy Dodo, small white cubes). Galaxy Beam was still charging in 2 captures - no beam frame.
- After a round: XP bar (Lv 1 -> Lv 2) with confetti over the lobby, coin counter ticked up. Flying coins were not caught in a frame (fast).
- Lobby HUD, board VS screen (headshot + VS + "?", from a side view), walkway chevrons, Store window (Eggs / Flyers tabs), Gift window.

## Issues (not fixed - files are being rewritten, or need a second player)
1. EggBoard: Cannon turrets and Dice are small and dark/low contrast on the navy board (turrets almost invisible, dice have no readable number at fight distance). BvB dice show big numbers. Fix: dice size ~2.3x radius + bigger number tag; lighter turret colour.
2. EggBoard: Zone discs read as bright opaque pink with a dark ring, not BvB's see-through red circle (transparency 0.72 does not look applied; check the colour/material under Lighting).
3. DONE 2026-10-10 (hidden while a window is open). Egg-machine tutorial banner ("Get a FREE egg here!") draws OVER open windows (Store tabs, Gift window) - hide it while U.openName ~= nil. Goes away with the hatch removal if the step is deleted.
4. Console: "Unreliable Event dropped as its payload is too large (26 bytes over)" x6 during fights - the fight snapshot remote is too big; trim it (EggSim/EggMatch owner).
5. Tutorial banner text overlaps the opponent hearts / corner HUD in the aim and fight screens (tutorial only).
6. Pick screen "Dino Egg" picture rendered as a plain grey square in the first capture (image loading late) - recheck after the egg rewrite.
7. Gift window alone in Studio only shows "Nobody else is here yet" - "GIFT WHAT?" list needs a 2nd player; not seen. Store window opens slightly scrolled, hiding the machine titles until the tutorial auto-scroll settles.

## Not checked
- Gems machine free ticket and Open 10 roll rows: hatch/rolls were removed today (owner), skipped on the coordinator's word.
- [E] Join prompt: the custom prompt exists on the client (key "E" + "Join", BillboardGui "Prompt" on the pad) but AlwaysOnTop billboards do not show in screen_capture, so it was verified in the GUI tree only.
- Board 3-2-1 countdown digits: only the waiting "VS" state was captured (set through the Who attribute); the digits need two real players.
- Studio ignores camera arguments of screen_capture during Play, so no free-camera shots were possible.
