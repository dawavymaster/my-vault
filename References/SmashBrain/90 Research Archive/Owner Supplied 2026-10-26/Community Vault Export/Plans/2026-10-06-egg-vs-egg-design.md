> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg - design (2026-10-06, approved by the owner "yes go")

Ball VS Ball's format (Reference Images "EVE -" pictures) + Steal an Egg's egg fantasy. Kid-friendly, one-line pitch:
**"Pick an egg. Launch it. Crack theirs. Steal one!"**

Studio: "Egg VS Egg" (placeId 97016256678872) - currently an empty baseplate. Game note: Egg VS Egg.

## 1. What makes it ours (not a Ball VS Ball copy)
1. **Crack -> Hatch (two lives per egg).** Every egg has a Shell bar. Hits put cracks on it (3 crack stages you can see).
   When the shell breaks the egg **HATCHES**: the critter inside pops out (dino, penguin, dragon...) with a small Heart bar
   and a stronger **Hatch Power**. Beat the critter to win the round. Kids get it instantly: crack the egg, then beat
   what's inside. The hatch reveal is the big "WOW" moment every round.
2. **STEAL!** Win a match -> 3 face-down eggs from the loser's collection appear -> tap one to steal a copy.
   The loser keeps theirs (no crying kids) and gets consolation coins. This is the Steal an Egg crossover and the
   main way to see "what egg is THAT?" and want it.
3. **CHEER button.** While watching you can tap CHEER. It fills a meter; full = your egg gets one Super Bounce
   (speed burst). Young players always have something to press. Server caps it (max taps/sec, one Super Bounce per egg life).
4. **Golden Yolk.** Every 8 s a Golden Yolk appears in the board; the egg that touches it heals a bit. Gives the
   chaos a goal to chase.

## 2. One match (1v1 or 2v2)
- Lobby: walk onto a board's pad (or press **Play** = auto-join the fullest open board). Board fills -> 3-2-1.
- Each side has **3 hearts**. Rounds until one side has 0.
- **Pick (8 s):** 3 random eggs from your collection. 1 free **Pick Any** per match. **Reroll** = 50 coins or 5 R$.
- **Aim (5 s):** an arrow swings on your egg; tap to launch. (Timing = skill, no dragging - easy on phones.)
- **Fight (max 40 s):** eggs bounce in the glass board (2D, like the BvB pictures) and use abilities on their own.
  After 25 s **Sudden Spikes**: the walls grow spikes and the board shrinks so rounds always end.
- Round lost -> that side loses a heart (heart pops off the avatar like the reference).
- Match won -> **STEAL!** screen, coins, XP, win streak flame +1.
- 2v2: both teammates' eggs are in the board at once, shared team hearts.

## 3. Eggs (voxel creature eggs - owner's dino egg example)
Blocky stud-style eggs with the critter's face/features built into the shell (owner example: tan voxel egg with a dino
face and white spikes). ~30 eggs at launch, 6 rarities: Common, Rare, Epic, Legendary, Mythic, Secret.
Stats per egg: Shell, Heart (after hatch), Speed, Hit damage, Egg Power (shell ability), Hatch Power (critter ability).
~14 ability types, data-driven so new eggs are just new rows:

| Ability | Example egg -> critter |
|---|---|
| Chomp (extra hit damage) | Dino Egg -> Dino (Stomp quake) |
| Spikes (hurts on touch) | Cactus Egg -> Hedgehog (shoots spikes) |
| Bombs (drop timed bombs) | Bomb Egg -> Bob-omb Chick |
| Bouncy (faster every wall bounce) | Bunny Egg -> Bunny |
| Freeze (hit = freeze 1 s) | Ice Egg -> Penguin |
| Burn (damage over time) | Lava Egg -> Dragon |
| Ghost (can't be hit every 4 s) | Ghost Egg -> Ghost |
| Magnet (pulls the enemy) | Magnet Egg -> Robot |
| Zap (hits at range every 3 s) | Storm Egg -> Thunder Bird |
| Shield (blocks first 3 hits) | Turtle Egg -> Turtle |
| Heal (heals over time) | Chick Egg -> Chick |
| Split (breaks into 2 mini eggs) | Frog Egg -> Frogs |
| Web (webs on walls slow the enemy) | Spider Egg -> Spider |
| Gold (big shell, +coins on win) | Golden Egg -> Golden Goose (Mythic) |

**Duplicates level your egg up** (Lv 1-10, +8% Shell/Heart per level) so every hatch has value.

## 4. Progression
- **Coins:** play 20, win 100 (+streak bonus), daily quests 200, playtime gifts, level rewards.
- **Gems:** premium (Robux), small amounts from daily rewards / level rewards.
- **Player Level** (XP every match) with a reward every level (the "Lv 3 Reward" pill above Play).
- Ways to get eggs: **Incubators** in the lobby (Basic 500 coins, Golden 2,500 coins, Mythic = gems/Robux),
  **Daily Store** (4 eggs, coins or Robux, real 24 h timer), **STEAL** after wins, daily rewards, level rewards.
- Index: every egg + critter, milestones give coins/gems.
- Leaderboards: Wins, Win Streak, Weekly Wins (real reset).

## 5. Lobby + map (owner spec)
- Platform floating **above water** (Terrain water to the horizon), black base, **glass walkway** down the middle with
  white chevron arrows, **blue neon light on every rim**, thin **black outlines** on every piece.
- Boards line both sides of the walkway: 6 x 1v1 + 2 x 2v2. Each = glass board in a dark frame + a pad in front with
  "0/2 PLAYERS - Win 100" sign.
- Incubator stands (Basic / Golden / Mythic) near spawn, Daily Store stand, Limited Bundle display, 2 leaderboards.
- Bright sky, clean blue lighting, no clutter. Spawn at the back, walkway leads to the boards.

## 6. HUD (simple, from the reference)
- Left: **Store**, **Eggs** (inventory/index) square tiles. Bottom-left: coins + gems. Bottom-middle: big green **Play**
  + next level reward pill. Right: Daily Quests (3 quests). Top-left icons (Roblox safe zone): daily rewards, gifts.
- Match: hearts over each avatar, Shell/Heart bars on the board, pick cards, tap-to-launch, CHEER button.
- FredokaOne, square tiles, faint studs, icons from the Free Icon Pack "1st Outline 256px".

## 7. Monetization (heavy, all real odds and timers)
Passes (all giftable): **VIP** 249 (+50% coins, tag, 2x daily), **2x Coins** 149, **Lucky Hatch** 199 (2x luck),
**4 Egg Picks** 149 (pick from 4 instead of 3), **+1 Pick Any** 99, **Fast Hatch** 99.
Products: Reroll 5, Pick Any 9, **Extra Heart** 19 (once per match, while losing - the big impulse buy),
Starter Pack 36 (first 24 h), Daily Deal 15, Gems 49/99/249/499/999, Mythic Incubator 49 / x3 129 / x10 399
(odds shown, blocked for restricted players), Daily Store Robux eggs 99-249, Limited Bundle 449 (real end date),
2x Server Luck 36, win effects (confetti/fireworks when your egg wins) 29-79. Thank-you card after every buy, rainbow
chat line for passes/gifts.

## 8. Retention
Tutorial (spotlight + arrow: Play -> pick -> launch -> cheer -> steal -> hatch an incubator egg -> "Have fun!"),
daily rewards (exclusive egg day 7, slot-roll reveal like the reference), daily quests, playtime gifts to 2 h,
level rewards, win streak flame, Saturday event, What's New. First match vs a **practice bot** if nobody is around so
a new player is never stuck waiting.

## 9. Code layout (`.tools/EggVsEgg/`, installed like Roll a Lumberjack)
- `EggConfig` (RS ModuleScript): eggs, abilities, rarities, prices, quests, rewards, products. Pure data + math.
- `EggSim` (RS ModuleScript): pure 2D board simulation (step(state, dt)) + abilities. Has its own selftest.
- `EggServer` (SSS): data (session lock, _Studio stores), matchmaking pads, match flow, runs EggSim at 30 Hz and sends
  snapshots (UnreliableRemoteEvent ~20 Hz) to players near the board, economy, incubators, store, purchases, admin,
  analytics, Studio test hook.
- `EggClient` + modules: UI kit (from LumberUI), Hud, Match (pick/aim/cheer/steal), Board renderer (interpolates
  snapshots, draws voxel eggs + cracks + hatch), Shop, Rewards, Loading.
- `EggWorldBuilder` (Edit): builds Workspace.World. `Install.luau`.

## 10. Build order
1. Map + lobby. 2. EggConfig + EggSim + selftest. 3. Server match flow + practice bot. 4. Client HUD + match screens +
board renderer. 5. Incubators, store, inventory, levels. 6. Shop + passes/products. 7. Daily rewards/quests, gifts,
tutorial, loading screen, analytics. 8. Admin, reviewer audit, device sweep, publish (Private).
Subagents: map builder, sim + config, client UI run in parallel after this spec is approved.
