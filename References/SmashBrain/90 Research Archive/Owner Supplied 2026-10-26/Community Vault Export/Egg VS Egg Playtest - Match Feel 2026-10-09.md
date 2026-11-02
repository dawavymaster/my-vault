> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Playtest - Match Feel 2026-10-09

Playtester A (match flow + game feel) on [[Egg VS Egg]], compared with [[Ball VS Ball Research]] (sections 5-8, 14), the "EVE - BvB" pick / aim / fight / arena pictures in [[Reference Images]] and [[Design Rules]] "Egg VS Egg". Follows up [[Egg VS Egg Playtest Report 2026-10-09]].
- **4 Studio sessions**, each under 5 minutes, all started and stopped by me with `studio.lock`. **3 full practice matches** (lost 0-3, won 2-0 on hearts with a steal, lost 0-3) plus most of a 4th (stopped at 1-1). That's 14 rounds in total.
- Joined with PLAY (`EggHUD.Frame.Play.PlayButton`) and `EggTest:Invoke("bot")`. I clicked the round-1 picks, Reroll and Lock Aim by hand. After that a small runtime-only client listener picked and launched for me, so I could time the phases. No game files were edited.
- **Headless sim check:** I ran 300 + 300 + 200 `EggSim` fights on the Server datamodel (random eggs, the real config).
- **Console:** no game errors or warnings (only analytics and plugin noise).
- **Screenshots:** `Playtest Screens/EVE 2026-10-09/MF_xx`. Note on captures: the 3D world was always black. ViewportFrames were grey in 3 sessions but rendered in session 3 (MF_12: the voxel egg cards look great). So the fight itself was read from code and the event log.

## Phase timings (measured)
| Phase | Time | Notes |
|---|---|---|
| PLAY -> match | about 10 s alone, then the practice bot joins (instant with `EggTest bot`) | "Waiting for players" first |
| Pick | up to 30 s. The bot picks in 2-5 s, then shows "Ready" | The roulette runs 0.85-1.45 s and only on new cards (match start or Reroll) |
| Hidden picks -> reveal | both eggs appear under the portraits when Aim starts | OK |
| Aim | up to 30 s. After Lock Aim, the fight starts in about 1.5 s | Any click on the screen also launches (with a 0.4 s guard after Pick) |
| Fight | 5-15 s live. Sim average 13.2 s, max 40 s, 5% over 25 s | Anti-stall at 15 s and 35 s, spikes at 25 s |
| Round end -> next pick | **4.5 s**, or **8.1 s when the Extra Heart offer shows** | KO zoom (camera moves about 9.8 studs in 1.1 s) -> crack 0.8 s -> flyer -> heart pops at about 2.5-3 s |
| Last round -> Steal -> End | 4.5 s -> Steal (10 s max) -> End card about 2.2 s after the reveal | "Left" fires together with End: you are already in the lobby behind the Rewards card |
| Whole match (fast picks) | **72-87 s for 3-4 rounds** | With real 10-20 s picks: about 2.5-3 min. No more 7-round drags |

## 1. BUGS
1. **Most rounds end with BOTH eggs dying in the same bump. The tiebreak picks a winner, but on screen it reads as a draw.**
   - Live log: in 8 of the 14 rounds, two `KO` events (one per egg) came in the same snapshot. Very often both eggs `Hatch` at the same moment too.
   - Sim, 300 random fights: **35% KO at the same moment and 43% hatch at the same moment.**
   - Why: `EggSim bump()` hurts both eggs every collision, and the damage is high (`HitScale = 3`, about 16 hits per round). So both shells, then both critters, run out on the same hit. The old silent "Draw" is fixed (hp% tiebreak, `byPct`), so a heart always goes. But the kid sees both eggs shatter, then a flyer comes out of a dead egg and takes a heart off one side. **Who won is unreadable**, and the crack -> hatch beat happens twice at once.
   - Steps: Play, then the bot, then just launch every round and watch the log: `E Hatch, E Hatch` and `E KO, E KO` at the same time.
   - Fix ideas (pick one):
     - only the faster / attacking egg deals bump damage (BvB feel: one ball is "the hitter");
     - or give a short invulnerability (0.3 s) to the egg that dealt more damage;
     - or lower `HitScale` and raise HP so KOs spread out.
     - Also: when both die, let the winner's egg survive at 1 HP (BvB never shows a double pop).
2. **Extra Heart (Robux) offer pops up in practice-bot matches**, and every time it adds 3.6 s of dead time before the next pick (8.1 s instead of 4.5 s). It happened in 2 of 3 matches.
   - Steps: lose 2 rounds to the bot. Phase `Extra` shows at 1 heart.
   - Fix: skip it when `M.bot` (the server only checks `d.Matches > 0`). Or don't wait the full `ExtraTime` when nobody bought.
3. **Steal screen** (MF_09):
   - the yellow timer bar keeps counting and overlaps the top edge of the middle card;
   - "STEAL AN EGG!" and "YOU STOLE A MOUSE EGG!" are stacked on screen together;
   - the 2 cards you didn't pick still say "Tap me!" after your pick (they're never revealed, so there's no "what you missed" moment).
   - Fix: hide the bar and the old title after the pick, and flip the other 2 cards face-up, greyed.
4. **Unconfirmed: pick-screen clicks sometimes ignored.** In 2 sessions, 5 clicks on All Eggs / Reroll in round 1 did nothing. Later clicks, and a round-1 card click in session 4, worked. This is probably the MCP mouse tool, but please try by hand once: All Eggs / Reroll right after the cards appear.

## 2. NOT LIKE BALL VS BALL (ranked, most visible first)
1. **Double KOs / unclear winner** (bug 1).
   - BvB: one ball breaks, the other flies out. Every round has an obvious winner.
2. **The box is smaller on screen.**
   - Ours: the box is **75% of screen height**, centred at 47% (box 546-1352 x 110-915 px at 1080p).
   - BvB's aim/fight shot and the owner's rule: about 85%.
   - Egg size vs the box matches BvB (Radius x 1.25 = about 0.19 of the playfield). So it's the camera distance, not the eggs.
3. **Practice bot always fields Common eggs** (`POOL.Common`).
   - BvB opponents use their whole collection, which is where the "wow" abilities show up.
   - Our bot showed Piggy, Frog, Bunny, Mouse, Dino, Hedgehog and Chick. So half of every practice fight is a plain bumper, and a new player rarely sees bombs, trains or lasers on the other side.
   - Let the bot pick from Common + Rare + some Epic (it's practice, the coins are halved anyway).
4. **Sounds.**
   - There's a sound on every hit, crack, KO and round (9 different sounds per round).
   - But wall bounces use Roblox's stock `action_jump_land.mp3` and the boom is the stock `impact_explosion_03.mp3`. These read as "default Roblox".
   - BvB's hits are a crisp "tock". Swap in 2 custom sounds.
5. **Round-end camera.**
   - The zoom only moves the camera about 9.8 studs toward the KO spot, and the FOV stays 51.9. On a 75%-box shot it's subtle.
   - BvB's KO beat is a clearer push-in plus hit-stop. A 0.15 s slow-mo on the KO frame would sell it.
6. **Aim.** Lock Aim sits at about 71% of screen height (BvB about 78%), and any click on the screen launches. This matches the owner's "point and launch" rule, so it's fine. Just noting that BvB uses aim, then Lock.
7. **The roulette shows fake eggs' names and lines while it spins** (MF_06 showed Rotten / Unicorn / Ghost while the real cards were Spider / Hedgehog / Unicorn). That's intended, and it lands in about 1.4 s. OK.

**Matches BvB now:** 30 s timer title, 3 white-outlined cards with big names and one line, "Free" / gem-price tags sitting cleanly above All Eggs / Reroll (MF_02), "?" egg silhouettes and "Ready" under the portraits, the hidden-pick reveal, egg names under the portraits in Aim, hearts in the corners, HP numbers only, no WIN/LOSE words, and 3-heart matches of 3-4 rounds.

**Fun to watch (code + sim):** 16 kinds of lasting board objects appeared in 300 sims: Web, Puddle, Stink, Thorn, Wisp, Star, Track + Train, Bomb, Beam, Spike, Fire, Zap, Frenzy, Stare and Golden Yolk. That's good variety. Once bug 1 is fixed (the fight ends on a clear hit), it should watch well.

## 3. Previous report: status
| Old item | Now |
|---|---|
| 1 silent Draw (about 1/3 of rounds) | **Fixed** (hp% tiebreak, a heart always pops). But see new bug 1: it still looks like a draw. |
| 3 pick lost when Pick Any is open / late click launches | **Fixed in code** (countdown in the Pick Any title, 0.4 s launch guard). I couldn't open the window on screen to see it (bug 4). |
| 4 Free / Reroll tags overlap the buttons | **Fixed** (MF_02, MF_06) |
| 5 card lines blank during the roulette | **Fixed** (the line follows the flicking egg) |
| 8 "Streak 0" flame after a bot win | **Fixed** (MF_10: Rewards shows only Coins + XP) |
| 8 Steal timer bar overlapping cards | **Still there** (bug 3) |
| 2 gacha scroll, 6 "10% OFF", 7 portal, 9 icons | Not in my scope (systems / map testers) |

## 4. QUICK WINS
1. One-sided bump damage, or let the winner survive at 1 HP: no more double pops (bug 1). Biggest feel win.
2. No Extra Heart offer vs the practice bot. Saves 3.6 s per offer (bug 2).
3. Pull the camera in so the box is about 85% of screen height (rule + BvB).
4. Bot picks from Common + Rare + Epic so practice fights show the cool abilities.
5. Steal screen: hide the timer bar and the old title after the pick, and reveal the 2 missed eggs.
6. Replace the stock bounce / explosion sounds with 2 custom ones, and add a 0.15 s hit-stop on the KO frame.
