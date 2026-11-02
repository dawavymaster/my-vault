> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest 2026-10-10 (round 5)

Full install (Install.luau, WORLD rebuild), then played end to end in Studio (server hook + client GUI inspection; no screenshots in play mode, so look-and-feel checks were by GUI tree). Selftest PASS 224, local check PASS.

## Done
- Board lean copied from BvB (Map audit row 3): the fight box (Screen, shell, glass) now leans back 6 deg, pivot at its foot on the slab. EggWorldBuilder `board()` (`BT`). EggBoard draws from Screen.CFrame so eggs, bars, effects follow; the Cam look-at uses the tilted centre. Edit-mode screenshot checked.

## Worked
- Spawn on the plaza; 34 [Join] prompts on the pads; bot match: pick screen (CHOOSE YOUR EGG), aim screen (ADJUST YOUR AIM), fight to the end; HUD back to the lobby after.
- Gems machine (free-ticket path is selftested), Open 10, Open 100 present, Coins machine; shop: no passes, 6 gem packs; Daily claims; level reward; quests panel (3 fixed quests); profile; code UPD3 (+100 coins, second try refused); speed arrows (walk speed 16 -> 28 on a lane, back to 16 after).

## Broken / ugly / unlike BvB (bigger, not fixed)
1. Gift a player window still says "WHICH PASS?" and lists only "Trading Sign" (passes are gone). Needs a reworked gift picker or removal.
2. "Free Gifts" window (panel Gifts) is empty ("Gifts are coming...") since C.Gifts = {}. Not reachable from the Gift dropdown; delete the leftover panel.
3. Not checked by eye (no play-mode screenshots): coin fly + XP bar animation at round end, power visuals in the fight. Selftest and state only.
4. Stand floors (hidden fighter spots) are still upright while the screen leans (about 0.8 stud difference at the top); invisible, no impact.
