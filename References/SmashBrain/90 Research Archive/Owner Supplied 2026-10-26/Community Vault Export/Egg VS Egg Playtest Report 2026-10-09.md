> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Playtest Report 2026-10-09

Playtester pass on [[Egg VS Egg]], compared with [[Ball VS Ball Research]], the "EVE - BvB" pictures in [[Reference Images]] and [[Design Rules]] "Egg VS Egg".
- **Round 1 (old build):** lobby, gacha, store, 1 full practice match.
- **Round 2 (current build, after the coordinator's restart):** windows, gacha, cosmetics, 2 practice matches (11 rounds in total). Each session was under 5 min, and I stopped every one myself.
- No game files were changed. The console showed **no game errors or warnings** in any session (only plugin and analytics noise).
- Screenshots are in `Playtest Screens/EVE 2026-10-09/`. `V2_xx` = current build, `PTxx` = old build.
- Note: in round 2, Studio captures drew no 3D and no ViewportFrames (black world, grey egg boxes). I checked those parts in code instead: every ViewportFrame had its model (0 empty out of 49 in the inventory and 86 in the gacha), and the board and effects parts were really spawned. **So the grey boxes in the V2 screenshots are a capture problem, not a bug.**

## Coordinator checks
| Check | Result |
|---|---|
| Pick timer ~30 s | **OK**. The server sends endsAt = +30 s and the title counted "CHOOSE YOUR EGG - 29 / 30" (V2_09, V2_13). |
| Exactly 3 picks | **OK**, 3 cards (V2_09). |
| Roulette | It does run (the cards and lines change for about 1 s after the pick opens and after a Reroll), but I could never catch it on screen. While it rolls, the card text is blank (V2_10). |
| Free All Eggs + Reroll 3 gems | **OK**. The first Reroll is free, then it shows "3 gems" (V2_10). Free All Eggs opens "Pick Any Egg" (V2_15). |
| Hidden picks | **OK**. The enemy shows "?" plus "Ready" until both have picked (V2_10). |
| Round end: flyer + heart | **OK**. Every win sends Fx RoundFx with the flyer and crack, about 90 parts and 2 particle emitters spawn, and the loser's corner heart goes dark (V2_13). |
| Effects | **OK in code**. Per fight there are Crack / Hit / Hatch / Power / Yolk / Boom / KO events, about 77 effect parts in 6 s, damage-number billboards and HP numbers on the eggs ("46", "40"). Not seen this time: spikes / lasers / bombs (no egg with those powers came up; Snap `spikes=0`). |
| Egg pictures in windows | **OK in code**: all ViewportFrames are filled (see the note above). |

## 1. BUGS
1. **About 1 in 3 rounds ends in a Draw with zero feedback.**
   - What happened: 3 of 11 rounds came back `Round {winner=Draw}`. Both eggs KO at the same moment (log: `KO,Hit` then Draw). No heart is lost, and because of the "no words" rule nothing on screen says what happened. The next pick screen simply appears again.
   - Why it matters: a kid thinks the round was skipped or broken, and matches drag on. One of my matches went to 7 rounds.
   - Steps: Play, then pick and launch every round. It happened in round 1 of match 2, and rounds 3 and 5 of match 3.
   - Fix: give mutual KOs a tiebreak (who had more HP % a moment before, or the last hitter), or play a visible "both shells crack" animation.
2. **The Egg Gacha window opens scrolled down** (V2_08).
   - What happened: `Incubator.Body.List.CanvasPosition = (0, 94.6)` on open. The "Coins Egg Gacha / Gems Egg Gacha" titles and the Common/Rare odds rows are cut off at the top, and there is empty space under the group-claim strip.
   - Steps: walk to a machine, then hold E.
   - Fix: reset `CanvasPosition` to 0 when the window opens (or don't put it in a scroll frame when it fits).
3. **Your pick is lost if the timer runs out while the "Pick Any Egg" window is open.**
   - What happened: the window covers the "CHOOSE YOUR EGG - n" countdown and shows no timer of its own (PT18, V2_15). In round 1 the timer hit 0 while it was open: the server auto-picked Ghost, and my late click on Fried Egg became the launch click instead. The same thing happened on the normal cards at 0-1 s left.
   - Steps: Pick screen, then Free All Eggs, then wait 20 s, then click an egg.
   - Fix: show the countdown in the Pick Any header. Ignore a pick-click that arrives after the phase changed instead of treating it as Launch (or block launch input for about 0.5 s after Aim starts).
4. **"Free" / "Reroll" labels overlap the buttons on the pick screen** (V2_09, V2_10, V2_14).
   - "Free" sits on the top border of both purple buttons, and "Reroll" hangs under its button across the bottom border. After the first reroll, the gem icon also overlaps the Dino card's bottom-right corner.
   - Fix: put the price/Free tag inside the button (BvB: gem + "9" sits above-left of "All Balls", clear of the border).
5. **Card descriptions go blank after a Reroll during the roulette** (V2_10). For about 1-2 s the 3 cards show only names, and with 7-16 s left that is confusing. Keep the lines, or keep the roulette under 1 s.
6. **Egg Gacha "10% OFF" tag covers the "Open 10" text** on both machines (V2_08).
7. **2V2 portal sits in the middle of the walkway right in front of spawn** (`Portal2v2` at 0,90,90; spawn at z 110; PT03).
   - What happened: it hides the path, arenas and mascot in the first view, and its "2V2" billboard overlaps the mascot egg.
   - BvB has its 2V2 portal in the plaza too, but off the walking line with the path visible behind it.
   - Map round 3 is running, so re-check after it.
8. **Old build, may still apply:**
   - the left portrait's long egg name runs off-screen ("icken Train Egg", PT15);
   - "Streak 0" with a flame on the Rewards card after a win vs the bot (PT21: bot wins don't count for streak, but showing a flame with 0 after a win reads like a bug; hide the row vs the bot);
   - the Steal card timer bar overlaps the middle card and the 3 cards overlap each other (PT20).
9. **Minor:** in the inventory the "Eggs" title stays the same on the Cracks / Flyers / Fusion tabs (V2_03, V2_04). In the Gift dropdown, Codes and Mails use the same gift icon (BvB uses an envelope for Mails) (V2_06). The Fusion tab icon is the same egg as the Eggs tab.

## 2. NOT LIKE BALL VS BALL (most visible first)
1. **Draws and quiet rounds.**
   - BvB: every round ends with the loser's ball shattering, the winner flying out and knocking a heart off, and draws are basically never seen.
   - Ours: about 1/3 of rounds are silent draws (bug 1).
2. **Store button opens Featured / Robux offers, not the gacha.**
   - BvB: Store opens straight onto the Balls gacha (Coins + Diamonds machines) with tabs Events / Balls / Explosions / Flyers (ref "gacha menu").
   - Ours: Store = Featured / Daily Store / Passes / Gems / Cracks / Flyers. The egg gacha is only reachable by walking to the machine, so a kid who taps Store never finds eggs.
   - Fix: add an "Eggs" tab first (the same Incubator panel).
3. **Daily Rewards = static 7-day grid with Receive.**
   - BvB: the reward is a slot-roll strip with "Skip" (ref "daily rewards slot roll").
   - Ours: no roll. We already have the slot-row draw for the gacha, so reuse it.
4. **HUD left column.**
   - BvB: ODDS tile, Store (gumball machine icon), Inventory (box), Emotes [R], plus a top bar with avatar head, Gift and Settings.
   - Ours: no Emotes button, no avatar/profile head in the top bar (profile is only reachable from the Lv reward pill), Store icon is a red basket, and "Eggs" replaces "Inventory".
5. **Pick screen.**
   - BvB: one dark panel behind the cards, the title in it, a single "All Balls" button with gem 9.
   - Ours: no panel (owner rule: no panel background, OK), two buttons (All Eggs + Reroll). The "Free" tags read messy (bug 4).
   - BvB shows the opponent's chosen ball under their portrait once picked, and we do too (portrait VP). Matches.
6. **Aim screen.**
   - BvB: aim arrow + cursor icon + Lock Aim, with both balls big in the box.
   - Ours: matches (Lock Aim, cursor icon). The "Lock Aim" button sits low (y about 768 of 1080), BvB's at about 78% height. Matches closely.
7. **Gacha draw.**
   - BvB: 3 big rows of large tiles.
   - Ours: 10 rows of small tiles for Open 10 (PT08) that fill the screen and cover the top bar. Fine for 1, busy for 10: consider bigger tiles + scroll, or 5 rows.
8. **Lobby stands look.**
   - BvB: low dark-navy pedestals with glow edges (Balls / Explosions / Flyers), arcade-style machine, cardboard crate.
   - Ours (old build): wooden market-stall shops for Cracks / Flyers with striped roofs (PT03). They look cartoon-market, not BvB sleek. Map/art pass running: re-check.
9. **Leaderboards.**
   - BvB: 2 big blue boards (Top Spenders / Weekly) behind spawn with flags and a gold #1.
   - Ours: 4 boards on legs, and the Top Wins board frame rendered pale grey vs the blue ones (PT04). Make all 4 the same style.
10. **Path.**
    - BvB: big glowing white chevrons on a dark path, both lanes.
    - Ours: thin white chevrons on black (OK per owner rule). Under the sunset lighting the path reads brown near spawn (PT03). Lighting is the owner's, so only note it.
11. **Quick Join panel under the quests** (BvB): not seen. It exists in code (EggSocial `QuickJoin`) but only shows when someone waits, so I could not verify it solo.
12. **Window style.** Ours uses a big grey "X" box sticking out of the window corner and overlapping the quests/trade panel (V2_02, V2_07, V2_08). BvB uses the same grey X but inside the top-right corner. Small, but visible on every window.

## 3. QUICK WINS (small fix, big impact)
1. Mutual-KO tiebreak so rounds never end in a silent draw (bug 1).
2. Reset the Gacha window scroll to the top when it opens (bug 2).
3. Countdown in the Pick Any header, and ignore late pick-clicks as launches (bug 3).
4. Move the "Free" / price tags inside the pick buttons (bug 4), and move the "10% OFF" tag off the "Open 10" text (bug 6).
5. Add an "Eggs" gacha tab as the first Store tab (BvB's Store = gacha).
6. Hide "Streak 0" on the Rewards card after bot matches.
7. Pull the window close-X inside the frame so it stops covering the quest panel.
8. Envelope icon for Mails, its own icon for Fusion.

## Not checked / blocked
- 3D look of the current map, arenas, flyer path and spikes/lasers/bombs: captures were black this round, so this was code-checked only. Map round 3 + art pass were running.
- Crate opening from the Cracks/Flyers shop (the Open buttons sat below the fold in the Store tab, PT11). Equip works (V2_03, V2_04).
- 2v2, trading with another player, Quick Join: need a second player.
