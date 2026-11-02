> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Playtest 2026-10-10 (round 10)

Full install (Install.luau, WORLD rebuild at the start), then played as a brand-new kid through the real UI (Studio mouse/keyboard input, play-mode screenshots) on the owner's 1578x642 window. The new kid is a throwaway profile from the Studio-only test hook (`fresh` / `set` / `restore`, never saved), so the owner's Studio save stayed untouched. I compared it with the "EVE - BvB*" pictures in [[Reference Images]] and the round 6-9 audits. At the end: local check PASS, full install, selftest PASS 255, console clean (only the selftest's own expected lines), saved. Not published.

## Worked (BvB-like)
- **Join + tutorial:** I spawned on the plaza and saw "Tap PLAY!" with a spotlight on Play. Pressing [E] Join on a pad started the practice bot right away. Then came "Pick an egg!" over the 3 cards, "Point and click to launch!", "Watch your egg fight!", then "Get a FREE egg here!" with a beam to the Coins machine. The machine prompt [E] Open showed "Tap FREE!", the free roll went through the slot row, and it ended with "Have fun!" + confetti.
- **Play button:** opens Select Mode (party 1/4, 1V1 / 2V2). On the pad there's a waiting card ("Practice bot joins in 10", Invite / Leave).
- **Pick:** CHOOSE YOUR EGG - 30, 3 separate cards with KO badges, and the corners stay "?" until both have picked. With 3 eggs, All Eggs and Reroll are grey ("Get more eggs!"). With 4 eggs they show "Free". Reroll brought in the 4th egg, and the Free tag went away after one use (= BvB pick v2).
- **Aim:** big eggs, a dashed arrow and Lock Aim, with corner portraits, hearts and egg names (= "BvB aim lock big balls").
- **Fight:** only damage numbers on the eggs, single life. Round ends show no words.
- **Quitter:** I died mid-match. I landed back in the lobby with the HUD back, the board was freed, and I got no pay.
- **Round end:** the XP bar "Lv 1 -> Lv 2" showed (50% fill, checked in the GUI tree). Coins counted up: +30 for a 3-round loss vs the bot.
- **Level-up:** the "Lv 2 Reward" pill turns gold when ready and opens the profile + track. The claim gave the Turtle Egg, and the pill moved on to Lv 3 (Unicorn) on the fixed track.
- **Gems machine:** with 2 tickets it showed "Open 1 FREE! x2", and a ticket gave a Yeti Egg (NEW).
- **Bulk opens:** Open 10 (Coins, 6K) shows 10 slot rows with Skip. Open 100 (Gems, 6K) shows a 10x10 grid and "You got 100 eggs! 28 NEW!".
- **Store:**
  - Events: Nova Seraph limited, serial-number line, "Ends in 11d 17h", plus the bundle and its Gift button.
  - Gems: 2 daily deals and 6 packs.
  - Featured: Starter Pack.
  - Cracks / Flyers crates: odds + Prize Preview.
  - Later drops have Id 0, so buying them gives "Coming soon!". The server refuses them and the selftest checks this.
- **Gift menu:** Codes / Daily / Online / Updates / Mails, and the badge count matches.
- **Codes:** "upd3" worked (lower case is fine) and gave 100 coins.
- **Daily:** the slot roll with Skip gave 400 coins.
- **Other lobby panels:**
  - Quests: Duel / Win 3 / Play 10 with Undone / Claim.
  - Profile: Wins / Win Rate / Best Streak, Veteran title chip.
  - Trade: the list opens with Tab or the Trade tab. Your own row only offers Profile. The Lv 10 and other refusals are in the selftest.
- **Speed arrows:** walking along a lane the way its arrows point took WalkSpeed to 28.
- **Leaderboards:** Wins, Streak, Top Spenders and Weekly Top Spenders boards are all there.

## Broken / ugly / unlike BvB
| # | What | Status |
|---|---|---|
| 1 | LEVEL N REWARD pop-up showed a generic star for an egg reward ("Turtle Egg"). CODE REDEEMED showed a gift box for 100 Coins (same for online rewards). | **FIXED**: new `F.rewardPic` (EggServer) puts the egg itself on the pop-up, or a coin / gem picture. Used for level, code and online rewards. Checked: the Turtle Egg pop-up shows the Turtle. |
| 2 | Wins / Streak leaderboards listed players with 0 ("#1 Bla 0"). | **FIXED**: `GetSortedAsync(false, 10, 1)` (min 1). An empty board says "Be the first!". Checked. |
| 3 | The tutorial's "Tap PLAY!" banner + dark shade drew over an open window (round 6 only hid the later steps). | **FIXED**: EggClient hides that step while any window is open. |
| 4 | Test hook could not make a real new kid without wiping the owner's Studio save. | **FIXED**: Studio-only `fresh` / `set` / `restore` commands (throwaway, NoSave). |
| 5 | Live Robux prices don't match EggConfig (BvB ladder): Limited 720 / bundle 1,440 (config 799 / 1,599), daily deals 45 (49), gem packs 90 / 225 / 450 / 900 / **2,250** / 9,000 (config 99 / 399 / 759 / 1,699 / **4,499** / 9,999). BEST VALUE follows live prices, so it sits on 5,500 gems, not 13,000. | OPEN: owner, Creator Hub. Check the product prices / regional pricing. |
| 6 | Updates log stops at "Update 3". Today's big changes (single-life eggs, 33 new powers, v2 meshes, limited drops, titles, lobby rebuild) have no entry and no new code. BvB posts every update with a code. | **FIXED**: "Update 4" + code UPD4 (100 coins, no expiry) in EggConfig, with 7 kid-simple lines. |
| 7 | Rainbow eggs in viewports (Events bundle preview) look muddy olive / grey. The cycling glaze sits over the purple mesh colour (known ceiling, `ponytail:` note in U.varGlaze). | **FIXED**: U.varGlaze gives Rainbow a bright Neon glaze (0.35 see-through). Checked in a viewport: bright cycling colours and the face shows. |
| 8 | Cactus (Dino) shots are plain green balls, with no cactus shape or spikes. | **FIXED**: EggBoard draws a Cactus shot as a green trunk with two arms and white spikes (fight not seen by eye). |
| 9 | Daily slot roll: the coin counter and "+400" jump up as soon as you tap Receive, before the roll lands (match-end coins wait). | **FIXED**: `U.holdCoins` (EggHud) holds the counter and "+N" until the roll lands or you Skip / close. |
| 10 | Lobby gacha machines: a few display eggs poke through the glass walls when seen up close. | **FIXED**: the world builder shrinks or nudges each pile egg to fit inside the glass. Checked: 0 parts outside. |
| 11 | Zoomed out at spawn, the camera sits inside the spender boards behind spawn and their blue panels fill the view. | **FIXED**: the camera goes through the gap between the boards. EggWorld now fades a spender board while the camera is behind it, and the frames are solid so the camera stops at them. Checked at full zoom. |
| 12 | Both machines' Prize Preview show the same first eggs (Basilisk, Crystal, Dragon, Easter), because both pools hold the same eggs at different odds. | **FIXED**: Gems keeps rarest first. Coins now starts with the eggs it is best for (Bee, Bomb, Ghost...). |
| 13 | Coin fly-in at match end: I didn't catch it by eye (the capture came after the 2.5 s window). It works by code and the XP bar was seen in the GUI tree. | Not checked by eye |
| 14 | Draw: no exact tie came up in live bot rounds. The selftest and the single-life visual check cover it (no words, hearts kept). | Covered by tests |

Note for testers: Studio mouse input takes GUI coordinates, which are screen Y minus the 58 px top bar inset. A click at screenshot coordinates lands 58 px low.
