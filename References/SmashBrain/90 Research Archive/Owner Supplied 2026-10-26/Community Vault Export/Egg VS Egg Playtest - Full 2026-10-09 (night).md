> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Playtest - Full 2026-10-09 (night)

A full playtest of [[Egg VS Egg]] on tonight's build (after the BvB-damage, money-round and tutorial changes in [[Changelog]]). I compared it with [[Ball VS Ball Research]], [[Ball VS Ball Gap List 2026-10-09]], the "EVE - BvB" pictures in [[Reference Images]] and [[Design Rules]] "Egg VS Egg". It follows up [[Egg VS Egg Playtest Report 2026-10-09]], [[Egg VS Egg Playtest - Systems 2026-10-09]] and [[Egg VS Egg Playtest - Match Feel 2026-10-09]].

**How I tested**
- 7 Studio sessions, each 3-4.5 min, each covered by `studio.lock`. I didn't edit any game files.
- I ran `reset` first and played as a new kid: tutorial, 3-0 win, free roll. Then I played as a returning player: 3 more practice matches (4, 4 and 5 rounds), all the lobby windows, and a crate and a fusion done through `EggTest act`.
- The tutorial match and practice match 1 were clicked by hand. In matches 2 and 3 a read-only listener in the command bar picked and launched for me so I could time things. It was disconnected afterwards.
- The console showed **no game errors** (only analytics and plugin noise).
- The test account **owns all 6 passes**, so coins show x3 (VIP x 2x Coins), luck is x2 and All Eggs is always "Free".
- The Studio viewport was **952 x 341**, very short. Some overlaps below may only show on short landscape screens, such as phones about 390 px tall.
- Screenshots are in `Playtest Screens/EVE 2026-10-09 night/`. 3D and ViewportFrames drew in sessions 3-7, but not in sessions 1-2.
- **My mistake:** at 23:20:30 I started Play while the PROGRESSION agent held the lock (my check read the wrong result). That session was stopped and the lock released about a minute later. Every later session used an atomic `set -C` lock.

## 1. BUGS (most visible first)

1. **Daily Rewards: the "DAILY REWARD!" popup lands on top of the slot roll while it's still spinning, so the result is spoiled.** (S11, S12)
   - Steps: Gift > Daily Rewards > Receive.
   - About 0.7 s in, a gold "DAILY REWARD! Day 1: 400 Coins" card covers the rolling strip. The Skip button is still visible underneath.
   - Cause: `EggServer.luau:1419` fires `Fx "Thanks"` the moment the claim succeeds, while `EggHud` plays its own roll and then shows "You got ...!". So the kid gets two reveals, and the first one comes before the roll.
   - Also: the grid card says "200 Coins" but the popup says "400 Coins" (VIP x2). Nothing explains the jump.
2. **Tutorial "Pick an egg!" text covers the card names and the "CHOOSE YOUR EGG - 30" title.** (N02)
   - Steps: `reset`, then Play.
   - The middle card's name ("Dino Egg") is hidden under "Pick an egg!", and the timer title can't be seen at all during that step.
3. **Tutorial "Tap FREE!" points at a button you can't see on short screens.** (S01, S02)
   - Steps: after the tutorial match, tap Store.
   - The Eggs tab opens at the top. On short screens the green FREE button is about 180 px below the window's bottom edge, and the tutorial text "Tap FREE!" also covers the tab row.
   - The highlight only lines up after you scroll (S02).
   - The changelog says windows jump to the Open buttons when the height is under 600. That works for the machine menu but not for Store > Eggs.
4. **The left HUD column overlaps the coin and gem counters.** (N01, S05, C02)
   - The Emotes button (y 184-213) sits on top of the Money panel (y 196-271).
   - "Invite" and its "Free Egg +1" tag are drawn over the coin number ("20.1K" is half-covered).
   - Seen at 952 x 341, so it's likely on phones in landscape. Give the column a max height, or move Money up so it starts below Invite.
5. **The Gift icon needs two taps when a window is open.** (S08 then S09, L06)
   - The first tap only closes the open window (Store, Codes). The dropdown opens on the second tap.
   - In BvB, one tap opens the menu.
6. **Every live Robux price shows 10% under the config and [[Egg VS Egg Robux]].** (S06, S07)
   - Gems: 45 / 90 / 225 / 450 / 900 / 2,250 / 4,500 / 9,000 instead of 49 / 99 / 249 / 499 / 999 / 2,499 / 4,999 / 9,999.
   - Daily gem deals: 45 instead of 49.
   - **Nova Seraph: 720 / 1,440 instead of 799 / 1,599.**
   - The Egg Offer shows 45 instead of 49 (the same issue as last report's bug 4).
   - `U.price` reads `GetProductInfoAsync`, so either the Creator Hub prices are different or regional pricing / price optimisation is on. The owner should check the Creator Hub.
7. **The quest bonus row is clipped:** "All 3 done bonu" with the gem icon overlapping the text (N01, S05).
8. **The Rewards card has a large empty gap** between the XP row and the buttons, about where the old Streak row was (N10, F03). Shrink the card when there are only 2 rows.
9. **The Store didn't reopen after the tutorial's free roll from the Store tab** (S04 -> S05). The changelog says a Store-tab hatch reopens the Store, so the tutorial path probably skips it. Minor.
10. **The profile says "Wins 0 / Win Rate 0%" after 3 won practice matches** (P02). Bot wins don't count. For a new kid this reads as broken. Owner's call: count practice wins, or label it "Online Wins".

**Couldn't test solo (checked in code only):**
- Keep Streak (offered only after a *real* loss with streak 2+ (`EggMoneyServer M.offer`), never vs bots).
- The steal screen (no steal vs bots).
- 2V2 bot fill, Quick Join, spender boards / pedestals.
- The Trading Sign purchase. The pass card exists in `EggMoney U.window "TradeSign"`, and Tab > Trade shows a green "Trading Sign" button (P06).
- Sounds (captures have no audio).

## 2. NOT LIKE BALL VS BALL (ranked by how much players will feel it)

1. **The Open 10 draw is 10 thin rows that fill the screen** (P01). The Skip button covers the 5th row, and the HUD and the window behind are hidden. BvB shows a few large rows. Use 5 bigger rows plus scroll, or 2 x 5 big tiles.
2. **The Daily reward reveal is spoiled** (bug 1). BvB's slot roll is the reveal itself, with nothing on top of it.
3. **The Gift dropdown opens at the far left** over ODDS / Store (S09). BvB's opens right under the gift icon in the top bar.
4. **The pick screen's dim is light.** The bright lobby and sunset show through (M01). BvB's pick screen is clearly darkened. The rule says "darkened screen, no panel background", so keep it panel-free but make the dim darker (about 0.55 instead of the current light blur).
5. **Daily day 3 is still 400 coins** (S10). BvB's day 3 is the Bomb Ball (Epic). The level track half of gap A6 is done (Lv 2-10 = Turtle, Spider, Unicorn, Penguin, Octopus, 15 gems, 500 coins, Frog, Griffin, then a Flyers Crate at Lv 10). The daily half isn't.
6. **Golden copies are only a yellow recolour on cards** (P05: a golden Frog x4). BvB's Shiny has blue 4-point sparkles, and Rainbow has a gradient frame and name (gap A7). I couldn't see this in a fight.
7. **The egg under the corner portraits is small** (F01: about 45 px vs a box about 290 px tall). BvB's corner ball is almost as big as the portrait (aim reference picture).
8. **The practice bot's corner shows an orange egg icon and the avatar is a default noob** (F02). BvB has no bots, so this isn't a direct copy problem, but a real-looking avatar and headshot would make practice feel less like a test.
9. **Sun glare** washes out the right half of every fight shot (M04, F01). Lighting belongs to the owner, so this is only a note: the fight camera looks almost straight into the sun on Board1.

**Matches BvB now (seen live):**
- Store opens on Eggs, with Events as the first tab and the limited **Nova Seraph** (serial, "Ends in 12d 17h", a bundle with the Rainbow look + 800 gems + 25,000 coins).
- Gem packs up to 14,000 with BEST VALUE, plus two daily gem deals.
- Pick: 3 white-outlined cards, "Free" and gem-3 tags sitting cleanly above All Eggs / Reroll, hidden picks with "?" grey eggs and "Ready", and the Pick Any countdown ("Pick Any Egg - 5").
- Fight box at **about 84% of screen height** (F01). Eggs about 1/6 of the box.
- **KO beat:** the camera pushes in about 13 studs within 0.5 s, holds, and returns by about 1.9 s. Then crack lines, the flyer (rubber duck) and the heart pop (F02).
- Profile matches the BvB picture almost exactly (Wins / Win Rate / Best Streak plus the Level-Up Rewards track).
- Tab = player list + Trade, the BvB layout.
- Per-egg KO crosshair counter on pick cards and inventory (M08, P03).
- Inventory tabs Eggs / Cracks / Flyers / Fusion, with the title following the tab.
- Online Rewards: 6 stops, last stop x2 coins.
- Codes: UPD1 = 100 coins.
- Emotes button (the wheel opens, `GetEmotesMenuOpen = true`).
- Moving path arrows (292 chevrons, they move), the mascot, two islands, and the 2V2 portal off the path (L01).

**Fight damage (live, matches 2 + 3):**
- Match 2: 40 hits in 4 rounds, average about 37 damage. **89% of damage came from single-egg hits** (abilities, or a bumper's one-sided bump). Only 2 hit batches hurt both eggs at the same instant.
- Rounds last 10-23 s (average about 16 s), and each match took 99-103 s with fast picks. Every round had exactly one heart loss, with no draws or double pops.

## 3. QUICK WINS

1. Send the Daily `Thanks` popup only after the client roll lands, or drop it, since the roll already says "You got ...!" (bug 1). Also show the VIP-doubled number on the grid card.
2. Move the tutorial's pick-step text below the cards (or above the timer title) (bug 2).
3. On the tutorial FREE step, scroll Store > Eggs to the Open buttons, like the machine menu does on short screens (bug 3).
4. Left HUD column: put Money below Invite, or shrink the tiles when the screen is short (bug 4).
5. Gift icon: open the dropdown on the first tap even when a window is open (bug 5), and place it under the icon (BvB).
6. Owner: compare the Creator Hub prices with `C.Products` (all 10% lower, Nova Seraph 720 instead of 799) (bug 6).
7. Widen the "All 3 done bonus" label (bug 7) and shrink the Rewards card to its 2 rows (bug 8).
8. Open 10 draw: 5 big rows plus scroll (not-like-BvB #1).
9. Make the pick-screen dim darker (not-like-BvB #4).
10. Make Daily day 3 an Epic egg (gap A6, the daily half).

## 4. FIXED SINCE THE LAST REPORTS

| Old item (report) | Now |
|---|---|
| Silent draws / double KOs (Report 1, Match Feel 1) | **Fixed.** 13 rounds with one heart each, and only 2 hit batches out of about 78 hurt both eggs |
| Extra Heart offered vs bots, plus the 8 s pause (Systems 10, Match Feel 2) | **Fixed.** I lost 2 rounds in the 5-round match and no `Extra` phase came |
| Bot wins give a steal / egg farm (Systems 1) | **Fixed.** End data `bot=true`, coins + XP only |
| Tutorial ends at an unaffordable machine (Systems 7) | **Fixed.** The free roll worked from Store > Eggs (Turtle, NEW!) |
| Store eggs only next to the machine (Systems 2) | **Fixed.** The free roll hatched from the Store |
| Store had no Eggs tab (Report 1, not-like #2) | **Fixed.** Events / Eggs first |
| Daily was a static grid (Report 1, not-like #3) | **Fixed.** Slot roll with Skip, but see bug 1 |
| No Emotes / avatar head (Report 1, not-like #4) | **Fixed.** Both present and working |
| Pick Any had no timer (Report 1, bug 3) | **Fixed** (M03) |
| Free / Reroll tags overlapped the buttons (Report 1, bug 4) | **Fixed** (M01) |
| Roulette lines went blank (Report 1, bug 5) | **Fixed** (M02) |
| "10% OFF" tag covered Open 10 (Report 1, bug 6) | **Fixed** (S02) |
| 2V2 portal on the walkway (Report 1, bug 7) | **Fixed.** The path is clear from spawn (L01) |
| "Streak 0" after a bot win (Report 1, bug 8) | **Fixed** (F03) |
| Inventory title, Mails and Fusion icons (Report 1, bug 9) | **Fixed** (P04, S09) |
| Window X sticking out (Report 1, not-like #12) | **Fixed.** Now inside the corner (S10) |
| Reroll / All Eggs "Free" with only 3 eggs (Systems 5) | **Fixed.** Grey with "Get more eggs!" (N05) |
| Quest bonus never paid (Systems 6) | **Fixed.** The row exists (its label is clipped, bug 7) |
| Bunny duplicate level reward (Systems 9) | **Fixed.** Lv 2 = Turtle |
| Box 75% of the screen (Match Feel not-like #2) | **Fixed.** About 84% (F01) |
| Bot always fields Commons (Match Feel not-like #3) | **Fixed.** The bot used Octopus, Penguin, Mouse and Chick |
| KO zoom too subtle (Match Feel not-like #5) | **Fixed.** A 13-stud push-in plus hold |
| Egg Offer 45 vs 49 (Systems 4) | **Not fixed.** It's part of bug 6 (every price is 10% off) |
| Steal screen bar / titles (Match Feel 3) | Not testable (no steal vs bots) |
| Pick clicks ignored (Match Feel 4) | Probably the MCP tool: its mouse coordinates are relative to the GUI inset (screen y - 58). After correcting for that, every click worked |
