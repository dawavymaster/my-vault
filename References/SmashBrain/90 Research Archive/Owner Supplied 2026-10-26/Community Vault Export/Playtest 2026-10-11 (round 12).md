> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest 2026-10-11 (round 12)

I played as a brand-new kid through the real UI after the BvB video fixes. Setup: full install, then Play mode with a throwaway `fresh` profile (NoSave, so the owner's save was not touched). I used Studio mouse and keyboard input on the 1578x642 window. For the shop part only, the test hook added 20K coins and 2K gems so I could open 1/10 and the crates.

Every step was compared with `Reference Images/BvB video frames/`. Our shots are saved as `EVE - Round 12 NN *.jpg` (50 shots). Shots marked "(before fix)" show bugs that are now fixed.

End checks: local check PASS, full install, selftest PASS 261, console clean, saved. Not published.

## Timing vs BvB ([[BvB Video Analysis 2026-10-11]])
| step | ours (measured) | BvB |
|---|---|---|
| Pick timer | 30 s countdown that keeps running through rerolls | 30 s |
| Card flip | left to right, about 0.3 s apart | 0.3-0.5 s apart |
| Aim to fight | fight starts the moment you lock (locked about 2 s in) | about 3 s |
| Fight length (vs practice bot) | about 9-17 s per round (2 matches, 8 rounds) | 22-42 s uncut |
| KO to next pick | about 4.5 s | 4-5.4 s |
| Crown screen | 3.4 s, then back in the lobby | 2-4 s |
| Whole 3-heart match (5 rounds) | about 100 s from the first lock to the crown | - |
| Open 1 reel | about 6.5 s, then the result card | 6-6.5 s |
| Welcome gift / Open 3 | 3 stacked reels, about 3.5 s, then one card per prize with Receive All | same |

## Worked (BvB-like)
- **Daily:** the 7-day grid with Day 2 Night Owl Egg and Day 7 Panda Egg. Receive paid 30 coins and the button turned to "Claimed".
- **Welcome gift:** "You received 3 Egg Gacha as a gift! X3" with Claim. It opened 3 stacked reels with Skip, then the result cards came one by one with Receive All.
- **Pick screen:** "CHOOSE YOUR EGG - 30". The "?" cards flip left to right. Reroll cost 3, then 6, then 12 gems, and the counter really went down 20 -> 17 -> 11. All Eggs showed "Free" and kept its lavender colour. Each round dealt new offers. The bot's corner showed "Ready".
- **Aim and fight:**
  - Aim: "ADJUST YOUR AIM - 29" with a dashed arrow and Lock Aim.
  - Fight: HP is printed on the eggs, with damage numbers and hit flashes. There was no round clock, which is correct because no fight reached 60 s.
  - Hearts: each lost round removes one heart.
- **Crown screen:** "YOU WIN!" with coins flying in and the XP bar filling. The first-battle "You got an Egg Gacha..." card shows on top of it, which BvB also does. The level card also shows on the crown screen, the same as BvB. A practice-bot win paid +50, which is half pay on purpose (`half`), and does not count as a Win.
- **First-battle roll:** Claim opened one reel and then the result card (an Armadillo).
- **Level-up:** the "Lv 2 Reward / x2 EXP 15 mins / Receive" card, then the HUD timer "EXPx2 14:58". The Lv 3 chip moved above Play.
- **Store:**
  - Eggs tab: Coins 79/19/2 and Gems 58/33/9, with Tradable on the Gems machine.
  - Open 1 / Open 10 (600 / 6K) and Gems 60 / 600, with the > arrow.
  - Open 10 = a 5-row slot grid with Skip, then the cards one by one. There is no summary screen and no NEW tags.
- **Crates:** the Cracks Crate is 87 / 10 / 2.5 / 0.5 for 300 / 3K. Open 1 gave Cookie Crumble with a Receive card. The Gems crate is Tradable.
- **Codes:** NOTACODE gave red INVALID. UPD4 gave green SUCCESS: the field cleared and coins sprayed, with no toast. upd4 again gave light-blue CLAIMED. All three match the BvB frames.
- **Online rewards:** 10/20/30/45/60 min stops with Claim. The claim showed the top-centre toast pill ("10 Mins Online Reward Claimed / 100 Coins").
- **Quests:** Duel / Win 3 / Play 10, x100 each. Play went up 1/10, then 2/10.
- **Trade tab:** Daily Quests / Trade tab pair, "Trade Requests:" with CLOSE, "Click on a player to trade", and the Player Name / Lv list. This matches the BvB frame.
- **Inventory / Fusion:**
  - Tabs: Eggs / Cracks / Flyers / Fusion.
  - Eggs: "14/61 found", with KO counts on the tiles.
  - Fusion: "6 Classic = 1 SHINY... 6 Shiny = 1 RAINBOW", with x3 counts and copy bars.

## Broken / ugly / unlike BvB
| # | What | Status |
|---|---|---|
| 1 | The tutorial's "Tap PLAY! / Battle another egg" banner, with its arrow and dark shade, drew over the welcome gift card. The tutorial's "Get a FREE egg here! Walk up to the egg machine" drew over the first-battle gacha card on the crown screen. Shots 04 and 18. | **FIXED** (EggClient): lobby tutorial steps hide while EggRewardCard or EggHatch is up, and come back after. Checked: shots 48-49. |
| 2 | During the tutorial pick, "Pick an egg!" replaced the "CHOOSE YOUR EGG - N" title, so a new kid never saw the 30 s running out. My first pick timed out during rerolls and the game picked for me. | **FIXED** (EggClient): the line reads "Pick an egg! - 27" (seconds from the hidden title). Checked: shot 51. |
| 3 | After Receive on the "Lv 2 Reward" card, a second "LEVEL 2 REWARD!" pop-up (star) showed the same prize (shot 28). BvB shows one card. | **FIXED**: the card sends `ClaimLevel "Card"` and the server skips the old pop-up for it (EggHud + EggServer). The profile pill and track still get the pop-up. Checked: shot 50. |
| 4 | Online Rewards: "Pick Any Card x1" and "Coins Egg Gacha" showed a plain coin (shot 43). BvB shows the gacha machine. | **FIXED** (EggUI `U.rewardIcon`): a Roll shows the egg icon and Pick Any shows the cards (Index) icon. This also covers every other place that uses rewardIcon. Code only, not seen by eye. |
| 5 | The Inventory tile opened a window titled "Eggs", and the title changed to "Cracks" / "Flyers" / "Fusion" on each tab. BvB says "Inventory" on every tab. | **FIXED** (EggInventory + EggCosmetics): the title is always "Inventory". Checked in the GUI tree. |
| 6 | Fights vs the practice bot last about 9-17 s per round. BvB's uncut fights last 22-42 s. Practice bot eggs are mostly Common (the tutorial bot is weaker), and the sim table averages 21.6 s. | **FIXED**: aim made no difference in sims (19.5 s median for random, straight-at-bot and PvP aims); the cause was damage per hit (6.3 vs BvB ~5 at ~1.5 hits/s) plus the 0.6x tutorial bot. New `C.Match.DmgScale = 0.7` scales every hit and heal (EggSim hurt/heal, tiny hits carried silently, ticks may show 1); Dice now uses the egg's power; Bee/Dodo/Armadillo/Piggy/Hydra/Frog P retuned. EggSimTest: median 27.3 s (10-90% 19-37) PvP, 27.0 s (22-37) bot, new round-length check; every egg 33-65%; clock 90 s / last 30 s unchanged. Tutorial bot rounds ~19 s (weaker on purpose). |
| 7 | Daily Reward Receive runs a slot reel through the other days' prizes before paying the fixed day reward (shot 02). The BvB frame shows only "Claimed" with a check, and a reel suggests a random prize. Our code comment says "BvB reference". | LEFT AS IS (owner 2026-10-11: unknown), needs footage of a BvB daily claim. |
| 8 | The Daily window has no "1/7" progress bar under the title (BvB has one). At 642 px tall, Days 4-6 sit below the fold and need scrolling. | **FIXED** (EggHud): "N/7" + 7 green/grey segments under the title. Grid fit on short windows not changed. |
| 9 | A practice-bot match starts straight at the pick screen. There is no 3-2-1 VS countdown, which only runs when 2 real players fill the pad. | **FIXED** (EggServer padTick + EggWorld): the bot takes the empty pad first (`Who` B:0 = BOT on the VS screen, Live on), "Starting in 3!" and the 3-2-1, then the match. Code only, pad flow not played. |
| 10 | The welcome gift and first-battle cards show a plain orange egg icon on a sunburst with a green Claim button. BvB shows 3 gacha-machine cards (or 1) on a dark panel with a blue Claim button. | **FIXED** (EggShop `U.machinePic` + EggHud): welcome gift shows 3 Coins machine pictures, first battle shows 1. Code only. |
| 11 | The aim arrow is short and stubby, about half an egg long. BvB's dashed arrow is about 1.5 balls long. | **FIXED** (EggMatch): whole arrow ~6.3 sim units = 1.5 egg widths, and the wall shrink stops at 0.6 so it is never a stub. Code only. |
| 12 | After a roll, the Store comes back scrolled to the top, so the Open buttons need scrolling again on short windows (r11 #16). | **FIXED** (EggShop): the Store/Incubator scroll spot is kept across a roll and restored on reopen. Code only. |
| 13 | The viewport went black twice at match start when the Studio window size changed (1578x642 -> 1914x838). StudioOffscreen.ps1 fixed it each time. | Studio renderer, not the game. |
| 14 | The Gems Cracks Crate shows 60/32/8, but the Gems Flyers crate shows 79/18/3. | As designed: the EggConfig comment says Cracks Rare ~60% per BvB and the Epic/Legendary split is a guess. |

Files changed: EggClient.luau, EggHud.luau, EggServer.luau, EggUI.luau, EggInventory.luau, EggCosmetics.luau (all in `.tools/EggVsEgg/`).
