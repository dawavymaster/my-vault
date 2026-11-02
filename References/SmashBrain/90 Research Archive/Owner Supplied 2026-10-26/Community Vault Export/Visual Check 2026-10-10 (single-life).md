> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Visual Check 2026-10-10 (single-life) - Egg VS Egg
Play-mode screenshots after the hatch removal (Reference Images\ "EVE - Single-life QA *.jpg"), compared with the "EVE - BvB*" images in [[Reference Images]]. Practice-bot matches driven through ServerStorage.EggTest (PickAll per round, auto Launch).

## Looks right (BvB-like)
- Egg pop at 0 HP: KO zoom on the spot, white shell chips + puff, the winner egg stays up, then the loser's corner heart greys. Only damage numbers, no words. Matches "BvB fight damage numbers only" / "arena big models". ![[EVE - Single-life QA egg pop at 0 HP (KO zoom, shell chips).jpg]]
- Draw round: Round with winner "Draw" (fired to the client, a real exact tie is too rare to catch) shows NO DRAW/WIN/LOSE/TIE text anywhere in PlayerGui or the world, all hearts kept. Server path checked in code: roundEnd("Draw") takes no heart, Cosmetics plays no flyer. ![[EVE - Single-life QA Draw round (no words, hearts kept).jpg]]
- Harpoon (Narwhal): harpoon lines + drag seen in the first Narwhal round (not caught in a clean frame), Narwhal mesh fine.
- Reforge (Armadillo): yellow forge sparks orbit it while it heals/stacks. ![[EVE - Single-life QA Reforge (Armadillo) vs Bomb.jpg]]
- Cannon (Robot): orange turrets on the walls with trailing bullets, readable. ![[EVE - Single-life QA Cannon (Robot turrets).jpg]]
- Cell (Frog): splits into numbered cells. Console clean during Cell fights: no "Unreliable Event dropped" in ~20 rounds. ![[EVE - Single-life QA Cell fight (Frog splits).jpg]]
- New egg meshes are installed (ReplicatedStorage.EggMeshes, 120): aim screen, board, corner portraits, machines and floating eggs all use them. ![[EVE - Single-life QA aim (new meshes Narwhal vs Frog).jpg]]
- Lobby: two straight rows of 6 boards along the chevron walkway (= "BvB map top down"); Eggs machines full of egg meshes, Cracks / Flyers stands on neon pedestals, floating legendary display eggs with name + rarity and a gold ring. ![[EVE - Single-life QA lobby top (straight boards).jpg]] ![[EVE - Single-life QA lobby spawn view (machines, stands).jpg]] ![[EVE - Single-life QA lobby floating egg (Dragon).jpg]]

## Fixed (EggBoard.luau)
1. Dice had NO number in play: the tag was only built when the Spot's power changed and its root came from the shared part pool; the BillboardGui was missing (checked by scanning Board1 while dice were out). Now the tag is rebuilt whenever it is missing and tag roots are their own parts. Verified live: dice tag "4" present. Note: AlwaysOnTop billboards (dice, bomb numbers) never show in screen_capture, so the number is verified by scan, not by picture. ![[EVE - Single-life QA Dice BEFORE fix (no number) + Cannon.jpg]]
2. Zone read as solid bright red (0.55 transparency + Neon rim under the 2.6 sun + bloom). Now 0.72 + a plain (non-Neon) rim: dark see-through red with the board showing through. ![[EVE - Single-life QA Zone BEFORE fix (opaque red).jpg]] ![[EVE - Single-life QA Zone AFTER fix (see-through red).jpg]]

3. Audit r7 Models rows 15-18 (marked DONE there): Zone (above); bomb number checked (white + black stroke); Blade / Thief shots are now knives - silver metal blade + brown handle ![[EVE - Single-life QA Thief knife (silver blade + handle).jpg]]; Golden eggs get Reflectance 0.15 on top of the Foil gold.

After the fixes: local check PASS, EggBoard installed, selftest PASS 249, console clean (only the selftest's own expected lines), saved.

4. Orbit moons did not show. Traced the whole path: the sim makes them (1 every 2 s, max 3, radius r + 2.4) and the snapshot sends `{k = "Orb", p = "Orbit"}` correctly. The bug was in EggBoard: every frame placeObj took all of a shot/orb's pieces out of the scene (`Parent = nil`) and put the shown piece back, and a piece taken out and put back in the same frame is mostly not drawn (the moon parts sat at the right positions with T = 0 but were invisible; a clone at the same CFrame showed). Now each piece is parented only to where it belongs. Also fixes darts that flickered. ![[EVE - Single-life QA Orbit AFTER fix (3 moons).jpg]] ![[EVE - Single-life QA Orbit moons + KO (no stray chips).jpg]]
5. KO shell chips flew out of the box onto the pad (speed 9-16, gravity -34). Now speed 3-6, drag 4, gravity -6: they travel at most ~1.5 studs and stay inside the box.
6. Harpoon is now clearly a harpoon: silver barbed head, wooden shaft and a rope from the Narwhal while it flies (the shot has no owner in the snapshot, so the rope starts at the nearest Harpoon egg); the existing rope line on a hit is kept. ![[EVE - Single-life QA Harpoon AFTER fix (rope + head).jpg]]

After fixes 4-6: local PASS, EggBoard installed, selftest PASS 255, saved.

## Open (not fixed)
- Bombs (Bomb egg) are dark navy on the navy board - low contrast (numbers are AlwaysOnTop, not visible in captures).
- Phoenix display egg's label overlaps the Flyers rocket from the spawn view (minor).
