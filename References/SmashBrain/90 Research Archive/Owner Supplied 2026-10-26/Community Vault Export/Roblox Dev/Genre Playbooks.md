> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Genre Playbooks

How each big Roblox genre works, what the hits do, and how to pick the next game idea. Checked 2026-10-02.
See also Game Dev Playbook, Getting Players, [[Monetization Systems]], Reference Game, Analytics Guide.

## How to read this note
- Each genre has: **core loop**, **what top games do**, **retention hooks**, **money fit**, **first 5 minutes**, **mistakes**, **example hits**.
- Player counts are snapshots (CCU = players online at once). They change weekly; re-check before deciding.
- Our games are for young kids: honest numbers, simple words, nothing scary or violent beyond cartoon level unless the game is rated for it (see [[Policies, Safety and Age Ratings]]).

## Rules that apply to every genre
- The algorithm rewards **retention first** (D1, D7, D30), then playtime and spend together. See Getting Players.
- The first 60 seconds decide D1: the player must understand the goal and get a reward before the first minute ends.
- 3-4 loops that refresh at different speeds (seconds, minutes, hours, days) beat one deep loop.
- Something "I want that" visible at spawn (rarest pet, biggest character, top player on a podium).
- Co-play counts: friends joining, server events and trading all raise ranking.
- Updates on a fixed weekly day (many hits update Saturday) train players to come back.

## Simulators (+1 per second, +1 power, clicker, pet sims)

### Core loop
- Gain a number (power, speed, strength, size) → spend it or use it to go further → rebirth to reset for a multiplier → repeat.
- **"+1 every second" / "+1 power" style:** the number goes up by itself every second, faster with pets/items; players walk a long route where each area needs a higher number. Very low effort, very readable for kids.
- **Clicker:** tap to gain; auto-clickers are a paid perk.
- **Pet sim:** the number buys eggs; pets multiply the number; rarity tiers (Common → Secret) and huge/shiny variants.

### What top games do
- A long straight route with clear gates ("needs 10K power") and a win pad at the end of each stage.
- Rebirth multipliers that feel big (1x → 2x → 3x), shown as real numbers.
- Eggs at every new area with better pets; an "equip best" button.
- Server-wide events: bosses, 2x luck hours, admin-abuse style events.
- Themed escapes: 2026's "+1 Speed ... Escape" games (keyboard, candy, monkey) combine +1 speed with an obby-style escape route.

### Retention hooks
- Daily rewards, playtime gifts, daily spin, quests (0.2-0.5x of current best reward, see Lessons Learned).
- Offline earnings, limited-time eggs, index/collection book with a reward for completing a set.
- Next-goal bar always on screen.

### Money fit
- Excellent. 2x power/wins passes, auto-train, extra pet slots, luck potions, premium eggs, VIP.
- Cheap hooks: +2x Power for ~4 R$, Starter Pack ~19 R$ (see [[Monetization Systems]]).

### First 5 minutes
- Spawn → number starts going up at once → first gate within 30 s → first egg within 2 min → first rebirth tease (bar visible) by minute 5.

### Common mistakes
- Big jumps between stages or rebirths (6x-28x) make half the players quit; keep steps 4-10x.
- Quest rewards too big skip the whole game.
- Huge unreadable numbers; use one number formatter (1.2K, 3.4M).
- Pets so detailed they lag with 24+ following players.

### Example hits
- Pet Simulator 99, +1 Speed Keyboard Escape (top 5 in Sept 2026), Muscle Legends, Speed Legends, +1 Super Hero Evolution (our Reference Game), Arm Wrestle Simulator.

## Tycoons

### Core loop
- Claim a plot → droppers make money → buy buttons build the base → better droppers → rebirth for multiplier.

### What top games do
- Fast first buttons (every 5-10 s at start), then slower.
- Visual growth: the base gets bigger and cooler for everyone to see.
- Theme hooks: restaurant, zoo, military base, theme park.
- 2025-26 "Steal a..." games are tycoons with stealing on top (see below).

### Retention hooks
- Offline income, collect button, timed upgrades, new floors/areas unlocking.

### Money fit
- Good. 2x cash, auto-collect, VIP buttons, special droppers, plot skins.

### First 5 minutes
- Claim plot in under 10 s (auto-claim is better), first purchase in 15 s, first visible build in 1 min.

### Common mistakes
- Walking too far between buttons; long waits with nothing to do.
- Plots so big they lag the server (8+ players x 300 parts each).
- No reason to come back after the base is "done".

### Example hits
- Restaurant Tycoon 2, Retail Tycoon 2, Lumber Tycoon 2, Steal An Egg (plot-based, currently #1).

## Obbies (incl. difficulty charts)

### Core loop
- Jump through stages → checkpoint → next stage. Difficulty charts: stages sorted by colour-coded difficulty (Effortless → Impossible).

### What top games do
- Short stages, auto checkpoints, a stage counter, skip-stage product.
- Tower of Hell: random towers, no checkpoints, timer.
- Trolling/fun obbies: speed boosts, gravity coils, funny traps.

### Retention hooks
- Leaderboards (stage, wins), daily random tower, cosmetic trails for stage milestones.

### Money fit
- Medium. Skip stage (most-bought product in obbies), gravity/speed coils, trails, "troll" products.

### First 5 minutes
- Stage 1 in 5 seconds, 10+ stages cleared in 5 minutes; fall → instant respawn at checkpoint.

### Common mistakes
- Hard first stages; unfair kill parts; laggy moving parts on the server (move them on the client).
- Mobile: jumps tuned only for keyboard; test on phone.

### Example hits
- Tower of Hell, Mega Easy Obby, Escape Running Head, "+1 Speed ... Escape" games (obby + simulator mix).

## Tower defense (TD)

### Core loop
- Place towers on a path → waves of enemies → earn cash mid-match to upgrade → win → summon/unlock more towers.

### What top games do
- Gacha-style unit summoning (banners, rarities), unit evolutions, traits.
- Co-op with friends; story maps, infinite mode, raids, limited events.
- IP-flavoured units (anime, toilets) - see IP risk below.

### Retention hooks
- Daily/weekly challenges, battle pass, new units weekly, trading.

### Money fit
- Very strong but gacha heavy; must show odds (Roblox requires paid random items to show odds).

### First 5 minutes
- One guided match on easy map, a free strong starter unit, a free summon after match 1.

### Common mistakes
- Too much menu before first match; pathing bugs; huge enemy counts lagging clients.
- Balance creep: new units must not make old paid ones worthless overnight.

### Example hits
- Tower Defense Simulator, Toilet Tower Defense, Anime Defenders/Anime Vanguards, All Star Tower Defense.

## RNG / aura rolling

### Core loop
- Press Roll → get an aura/title with a rarity like "1 in 1,000,000" → equip the best → luck boosts increase odds.

### What top games do
- Rare rolls are announced to the whole server (and global chat for very rare).
- Gorgeous aura VFX; cutscene for rare rolls.
- Biomes/weather events change odds for a while.
- Craft rarer auras from duplicates; collection index.

### Retention hooks
- Luck potions, timed events, AFK rolling (idle-friendly), index completion rewards.

### Money fit
- Strong: luck boosts, quick roll, extra auto-roll, inventory space. Show real odds.

### First 5 minutes
- Roll in first 3 seconds, a guaranteed "rare" by roll ~10, explain luck in one line.

### Common mistakes
- VFX lag when 20 players equip giant auras; limit particles and let players hide others' auras.
- Odds not shown or misleading (policy risk with kids).

### Example hits
- Sol's RNG, Aura Craft, Anime RNG-style spinoffs.

## Grow / collect idle games (the Grow a Garden wave)

### Core loop
- Buy seeds/items from a shop that **restocks on a timer** → plant/place → they grow in real time (even offline) → harvest/sell → buy better seeds. Rare mutations (weather events) multiply value.

### What top games do
- Grow a Garden (March 2025) hit a reported 22.3M CCU in Aug 2025. (checked 2026-10, source: https://en.wikipedia.org/wiki/Grow_a_Garden)
- Shared timers: shop restock every few minutes and weather events make the whole server act together.
- Trading and visiting other players' plots.
- Weekly Saturday updates with limited seeds/pets; admin events.

### Retention hooks
- Real-time growth pulls players back ("my plant is ready"), limited restocks create FOMO, mutations make every harvest a lottery.

### Money fit
- Strong: buy restock, buy rare seeds, growth speed, extra plot space. Keep kid-fair; avoid pay-to-skip everything.

### First 5 minutes
- Free seeds, plant in 10 s, first harvest in under 60 s, first rare-looking mutation teased.

### Common mistakes
- Trading scams (kids); use a safe two-step trade window with confirm.
- Economy inflation from dupes; server-authoritative inventory + session locking (see [[Data and Saving]]).

### Example hits
- Grow a Garden, Fish It!, Fisch, Clean all the Leaves (Sept 2026 top 20).

## "Steal a ..." games (Steal a Brainrot, Steal An Egg)

### Core loop
- Own a base with slots → buy/collect units from a conveyor or wild area → units make money per second → **steal units from other players' bases** (carry it home) → defend with a lock timer.

### What top games do
- Steal a Brainrot (2025) passed 25M CCU (Wikipedia; ~25.4M on 7 Oct 2025, checked 2026-10, source: https://www.pocketgamer.biz/robloxs-steal-a-brainrot-becomes-first-game-to-surpass-25m-concurrent-players). Steal An Egg (released 25 Jul 2026) was #1 into early Oct 2026 — trackers showed ~1.2–1.3M CCU late Sept and ~1.6–1.7M on 2026-10-02 (EndGameTools / LiveCounts-style charts; unverified, swings hourly). See Market Snapshot 2026-10-02.
- Social drama: stealing makes chases, revenge and teaming - great for YouTube/TikTok.
- Base lock timer, rebirth to unlock more floors/slots, rare "secret" units at timed spawns.
- Steal An Egg: no codes; free gift for like + favourite + group join; scheduled Saturday updates.

### Retention hooks
- Money per second offline, rarer units on timed spawns, revenge on people who stole from you.

### Money fit
- Very strong: buy units, base protection/lock time, speed coils, stealing tools, slot expansions.

### First 5 minutes
- Get a free unit, place it, watch money tick up, steal a first unit from a bot or an easy base.

### Common mistakes
- Griefing new players kills D1: protect new players for a few minutes; cap how often one base can be robbed.
- Paid weapons that make others' play miserable lower retention for everyone.

### Example hits
- Steal a Brainrot, Steal An Egg, Break and Steal an Egg.

## Horror (Doors-like)

### Core loop
- Progress room to room with friends → monsters with readable rules (hide, look away, stay still) → reach the end/next floor.

### What top games do
- Procedural rooms, each monster has one clear rule, jump scares used sparingly, great audio/lighting.
- Co-op 1-4 players, revive mechanics, shop between runs.
- 2025-26 asymmetrical horror (Forsaken, Violence District, Evade style): killers vs survivors.

### Retention hooks
- New floors, achievements/badges per monster, cosmetics, modifiers (harder runs).

### Money fit
- Medium: revives, cosmetics, lobby boosts. Don't sell power that ruins fear.

### First 5 minutes
- A safe first room, the first monster with a clear hint, a fast group start (matchmaking elevator).

### Common mistakes
- Too dark on phones; audio-only cues fail for deaf/muted players; age rating too low for content.

### Example hits
- DOORS, 99 Nights in the Forest (14.2M peak), Forsaken, Evade, The Mimic.

## Roleplay / hangout (Brookhaven-like)

### Core loop
- Pick a house/job/avatar → act out stories with others → customise (cars, houses, outfits).

### What top games do
- Huge free sandbox, many props and vehicles, private servers, avatar editor, voice chat for eligible users.

### Retention hooks
- Friends, new houses/vehicles each update, seasonal decorations.

### Money fit
- Game passes (premium houses, vehicles, faces), cosmetic items.

### First 5 minutes
- Instantly get a car or house; no tutorial needed.

### Common mistakes
- Needs high CCU to feel alive (hard for a new game); moderation load (chat, behaviour).

### Example hits
- Brookhaven RP (#2 in Sept 2026, ~440K CCU), Adopt Me!, Bloxburg, Dress To Impress (fashion competition variant).

## Fighting / battlegrounds (anime battlegrounds)

### Core loop
- Pick a character/moveset → fight in a free-for-all arena → kills/ultimates → unlock more characters.

### What top games do
- Tight combat: M1 combos, dashes, blocks, 4 moves + ultimate, strong hit effects and camera shake.
- Characters "inspired by" anime heroes with renamed names (see IP risk).
- Frequent new characters; ranked/1v1 modes.

### Retention hooks
- New characters, emotes, kill streaks, ranks.

### Money fit
- Emotes, character unlocks, private servers, cosmetic skins.

### First 5 minutes
- Drop straight into the arena with a full moveset; tooltips for keys/mobile buttons.

### Common mistakes
- Laggy hit detection (do hitboxes on server with client prediction, see [[Scripting and Architecture]]).
- Not tuned for mobile buttons; exploiters with speed/teleport (see [[Security and Anti-Exploit]]).

### Example hits
- The Strongest Battlegrounds, Jujutsu Shenanigans (#10 Sept 2026), Jujutsu: Zero (trending), RIVALS (shooter PvP).

## Survival / story games

### Core loop
- **Survival:** gather → build/defend → survive nights/days (99 Nights, 100 Days At Sea).
- **Story:** chapter-based scripted adventure with friends (Break In, Camping).

### What top games do
- Night/day timer creating tension, team roles, crafting, a clear end goal (survive 99 nights).
- Story games: voice-over-like text, cutscenes, multiple endings, 20-40 min runs.

### Retention hooks
- Classes/kits to unlock, achievements, new chapters.

### Money fit
- Classes, revives, cosmetics. Story games often monetize weaker (one-time play).

### First 5 minutes
- Group lobby fills fast, first threat within 2 minutes, objective on screen.

### Common mistakes
- Requires friends but no matchmaking; one bad player can ruin a team run.

### Example hits
- 99 Nights in the Forest, 100 Days At Sea, Dead Rails, Break In 2.

## Anime games in general (and IP risk)

### What works
- Kids love anime power fantasy: transformations, auras, glowing fists, hair spikes.
- Anime themes stack on any genre: simulator (+1 Anime Awakening), TD (Anime Defenders), battlegrounds (Jujutsu Shenanigans), adventure (Blox Fruits, Anime Expeditions).

### IP risk (important)
- Never use real names, logos, character models, music or art from anime (Naruto, One Piece, Dragon Ball, Jujutsu Kaisen...). Rights holders file DMCA takedowns; Roblox removes the game or assets.
- Safer: original names ("Golden Emperor"), generic archetypes (spiky-hair hero, masked swordsman), original colours and silhouettes.
- Use "inspired" moves, not exact named techniques.
- Thumbnails and icons must not copy official art (see Thumbnails and Icons).
- Roblox has licensed IP via partnerships (rare for small devs). Treat parody as not safe.

### Mistakes
- Using a fan-art decal from the Creator Store (still infringing).
- Naming a game after an anime title (search ranking gain is not worth the takedown).

## What's trending right now (Sept-Oct 2026)

### Top by players (rblxdb snapshot, ~1 Oct 2026, unverified tracker)
| # | Game | CCU | Type |
|---|------|-----|------|
| 1 | Steal An Egg | ~1.2M | Steal/collect tycoon |
| 2 | Brookhaven RP | ~440K | Roleplay |
| 3 | Blox Fruits | ~350K | Anime adventure |
| 4 | +1 Speed Keyboard Escape | ~267K | +1 incremental sim / escape |
| 5 | Murder Mystery 2 | ~256K | Social PvP |
| 6 | RIVALS | ~234K | PvP shooter |
| 7 | 99 Nights in the Forest | ~225K | Survival horror |
| 8 | Adopt Me! | ~150K | Pets roleplay |
| 9 | Fish It! | ~114K | Collect/fishing sim |
| 10 | Jujutsu Shenanigans | ~111K | Anime battlegrounds |
- Also top 30: Steal a Brainrot, Forsaken, Animal Hospital (Anomaly), Jump for Animals!, Violence District, Clean all the Leaves, Dress To Impress, The Strongest Battlegrounds, Fisch, DOORS, +1 Speed Monkey Escape, Pet Simulator 99, Tower of Hell, Sol's RNG, Evade, Drag Drive Simulator, 100 Days At Sea, Anime Expeditions.
- Total Roblox peak ~14M CCU across tracked games (livecounts, late Sept 2026).

### Rising (player-to-visit ratio, levelupplay 1 Oct 2026)
- Driving Simulator, Heavyweight Fishing, Drag Drive Simulator, Sniper Arena, Jujutsu: Zero, Titan/skibidi roleplays, asymmetric horror ("JUST ONE MORE ASYM").

### Roblox's own fall picks (Roblox newsroom, 2 Sept 2026)
- Shooters, horror/survival, football, racing (Octane), action RPG (Starforged), turn-based RPG, cozy farming. Mostly higher-fidelity studio games from Jumpstart/Incubator programs.

### What the winners have in common
- **"+1" incremental + simple goal**: a number that goes up every second plus a route/escape (2 of the top 30 are "+1 Speed ... Escape"). Good sign for our "+1" games.
- **Steal/collect with a plot**: units that earn per second and other players who can take them (social chaos).
- **Collect-and-wait loops**: fishing, gardening, cleaning leaves - timers that bring players back.
- **Weekly scheduled updates + admin events**, no codes, free gift for like/favourite/group.
- **Driving/racing sims rising** (Drag Drive, Driving Simulator).
- **Anime combat stays strong** (Jujutsu Shenanigans, Jujutsu: Zero, TSB, Blox Fruits).
- **Asymmetric horror** keeps growing (Forsaken, Violence District, Evade).

## How to pick the next game idea

### 1. Trend + twist
- Take a genre that is in the top 50 **now** and growing (check rotrends/rblxdb trending, Roblox Charts "Top Trending").
- Add one twist kids can say in one sentence: "+1 Speed but you are a monkey escaping a zoo".
- Answer the 3 questions in Getting Players: one-sentence fantasy, "I want that" at spawn, why this over the genre leader.

### 2. Build fast (1-2 weeks)
- Studios like Meta Heights reportedly ship small games in under 7 days and keep only winners (unverified, industry talk).
- Reuse our systems: data saving, number formatter, pets, eggs, daily rewards, spin wheel, shop, HUD style (see Game Dev Playbook).
- MVP = core loop + 1 area + eggs/upgrades + 1 rebirth + 3-5 products + thumbnail/icon. No second world before data says yes.

### 3. Test with ads
- Run a small Sponsored/Ads Manager campaign (e.g. a few thousand Robux over 2-3 days, see Getting Players).
- Read: CTR on the thumbnail, qPTR (players who stay), D1, average session, payer conversion (Analytics Guide).

### 4. Kill or scale
- Rough bars (check Analytics Guide for current benchmarks): D1 above ~25%, D7 above ~8%, session above ~15 min → scale (more content, more ads).
  - Note (checked 2026-10): GameAnalytics 2026 puts top-1% D1 at 22.2% and D7 at 9.1% for 1M+ MAU Roblox games (median 10.3% / 1.6%), so D1 25% is a very high bar; genre averages (sims ~32% D1, bloxg) disagree with it. Source: https://www.gameanalytics.com/reports/2026-roblox-report
- Below that after 2 fixes → kill it and move on; keep reusable systems.
- Scale = weekly updates, events, bigger ad budget, YouTuber outreach.

## Checklist
- [ ] Genre is in the current top charts and not fading (check 2 trackers).
- [ ] One-sentence fantasy with a twist.
- [ ] Reward in the first 30 s; clear next goal always visible.
- [ ] 3-4 loops (seconds / minutes / hours / days).
- [ ] Something rare and visible at spawn.
- [ ] Social hook (co-op, events, trading, stealing, leaderboards).
- [ ] Cheap first products + passes that fit the genre; odds shown for random items.
- [ ] No anime/brand IP names or art.
- [ ] Works on phone (most players are mobile).
- [ ] Plan for weekly updates on a fixed day.

## Mistakes we've made / common mistakes
- Big difficulty jumps between stages/rebirths (we lost 50-60% at Stage 3, Stage 6 and rebirth 2). See Lessons Learned.
- Quest rewards so big they cut a 4-hour game to 1 hour.
- Building for a genre that already peaked (copying last year's hit without a twist).
- Building a second world before checking retention of the first.
- Using real anime names or art.
- Making menus look different from the rest of the game.
- Forgetting phone testing (joystick steals taps, scrolling lists).

## Sources
- [rblxdb - Most played Roblox games (Oct 2026)](https://rblxdb.com/charts/most-played)
- [livecounts.nl - Most played Roblox games (Sept 2026)](https://livecounts.nl/roblox-charts/)
- [levelupplay - Trending Roblox games](https://levelupplay.my/charts/trending)
- [RoTrends - Top trending](https://www.rotrends.com/games/TopTrending)
- [Roblox newsroom - Fall games preview (Sept 2026)](https://about.roblox.com/newsroom/2026/09/roblox-fall-games-preview)
- [Wikipedia - List of Roblox games](https://en.wikipedia.org/wiki/List_of_Roblox_games)
- [Wikipedia - Steal a Brainrot](https://en.wikipedia.org/wiki/Steal_a_Brainrot)
- [Wikipedia - Grow a Garden](https://en.wikipedia.org/wiki/Grow_a_Garden)
- [Roblox wiki - Steal An Egg](https://roblox.fandom.com/wiki/And_Collect_Rare_Pets/Steal_An_Egg)
- [PCGamesN - Steal An Egg codes](https://www.pcgamesn.com/roblox/steal-an-egg-codes)
- [Roblox wiki - +1 Speed Keyboard Escape](https://roblox.fandom.com/wiki/SecretVerse_Studio/%2B1_Speed_Keyboard_Escape)
- [PC Gamer - +1 Speed Keyboard Escape](https://www.pcgamer.com/roblox/1-speed-keyboard-escape-codes/)

