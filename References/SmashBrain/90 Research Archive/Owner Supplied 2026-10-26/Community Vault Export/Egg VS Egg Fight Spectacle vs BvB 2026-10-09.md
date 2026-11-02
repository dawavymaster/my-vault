> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg Fight Spectacle vs BvB (2026-10-09)

How fun our fights are to WATCH, compared with **Ball VS Ball** (BvB). Builds on [[Ball VS Ball Research]] section 7 and [[Ball VS Ball Gap List 2026-10-09]] section E. Owner rules: [[Design Rules]] "Egg VS Egg". Our side comes from `.tools/EggVsEgg/EggConfig.luau` (C.Eggs, C.Abilities), `EggSim.luau` (what each power does) and `EggBoard.luau` (what it looks like).
No Studio, no game files changed. I only viewed images and video frames, nothing was saved.

**Sources this round:** the fan wiki's ball pages ([MediaWiki API](https://ball-vs-ball.fandom.com/api.php?action=query&list=categorymembers&cmtitle=Category:Balls&cmlimit=200), 46 balls with damage numbers), the [games.gg tier list](https://games.gg/roblox/guides/ball-vs-ball-tier-list/) (progameguides returns 403, but search snippets give its S tier), and fight frames I viewed in YouTube videos: Tyler & Snowi "Unlocking EVERY BALL" ([MvHZX9Vodc4](https://www.youtube.com/watch?v=MvHZX9Vodc4), 998k views), Bax "$1500 ball" ([uVgRbKSF0YE](https://www.youtube.com/watch?v=uVgRbKSF0YE)), "LIGHTWING BALL NEEDS TO BE BANNED" ([sNfOGVKjM_8](https://www.youtube.com/watch?v=sNfOGVKjM_8), 2v2), plus the YouTube search list. The fandom image CDN blocks viewing (403), so ball icons were checked through the video frames instead.

## Top 10 recommendations
1. **Give every "invisible" power a look.** `power()` sends a `Power` event, but `EggBoard` never draws one (the word pop-ups were removed and nothing replaced them). So **Chomp, Bouncy, Magnet, Heal (including its 6-unit damage aura), Gold, Roar and Blizzard show nothing at all** apart from red numbers. They are 21 of our 52 egg slots (counting hatch powers too). This is the biggest gap. See (a).
2. **Green heal numbers.** BvB shows a green "+3" / "+4" for Apple and Vampire heals. We show nothing when an egg heals (Heal, Rainbow, Golden Yolk). Numbers already pass the "numbers only" rule. **OK?**
3. **One "the whole box changes" egg.** BvB's most-clipped moments are when Chess (the box turns into a black-and-white chessboard with red laser rows) and WDC (a 3x3 grid of big white numbers fills the box) take over the whole arena. We have nothing that covers the box. New: **Egg Carton** (b4).
4. **A trailing body: Snake -> Duckling Line** (b1). Snake's fat white tail is the most readable thing in any BvB frame. It reads from across the lobby.
5. **Shell Shards (Glass, S tier, Lv 10 Legendary)** (b2). Eggshell shards are the most on-theme copy we can make, and they fill the box fast.
6. **Hive bees -> Queen Bee** (b3). Our Bee Egg uses Spikes, the same as Hedgehog. Bees that circle and home in are a clear "wow" for kids. BvB's Hive is A tier and Legendary.
7. **Mood Egg (Verity)** (b7). YouTube thumbnails are full of Verity's trollface ("Verity Ball needs to be BANNED", 169k views). A face that suddenly changes is the strongest thumbnail hook in the game.
8. **Fix samey kits:** Dash is the hatch power on 8 eggs and Bouncy is the shell power on 5 (Bunny, Kitty, Dodo, Phoenix, Owl). Move Bee, Phoenix, Dodo and Mouse onto the new powers below so each egg in a 3-pick looks different.
9. **Make short bolts bigger and longer:** Zap, Thunder, Rainbow and Stone Stare are flat strips that last 0.25-0.35 s. Make them jagged 4-segment bolts with a white core, a coloured glow and a star where they hit, lasting 0.45 s.
10. **Keep the good stuff:** Chick Train, wall Thorns, Webs, numbered Bombs, Sizzle puddles, Stink clouds, Frenzy water, Spirit Fire, Star Fall and the Crack / Hatch / KO effects already match BvB's "things stay in the box" style. Only raise Web `Max` (4 -> 8). BvB's Spider webs are unlimited and fill the whole box by mid-round, which is what makes it look like S tier.

---

## 1. BvB balls: what they do, what you see, rarity, why players like them
**Seen** = I viewed it in a fight frame. Otherwise it comes from the wiki text or the tier list. Tier = games.gg (S/A/B/C). Most balls have 0 bump damage: damage comes from the ability.

### Leaves things in the box
| Ball | Rarity | Does | What you see | Tier / why liked |
|---|---|---|---|---|
| Spider | Rare | Each wall touch adds a web line from that point to the ball, with no limit. 1 dmg | **Seen:** thick white lines fan out from one wall point. By mid-round 15-20 strands cover the box (red ball with a white web pattern) | S. The box fills up, and it's cheap |
| Poison Spike | Epic | Wall touch leaves a permanent spike: 5 dmg + poison slow | **Seen:** green cones about 1/3 of a ball tall stick out of the walls (green ball) | B. Lv 9 reward |
| Big Spike | Rare | Big wall spikes, 6 dmg | **Seen:** huge pale-blue icicle spikes, about 1 ball long, on every wall (white ball) | B. Very readable |
| Laser | Epic | Wall hits link lasers, 3 dmg | **Seen:** bright purple neon lines join small white nodes on the walls, criss-crossing the box (purple ball with a neon ring) | S. "Stacks over the match" |
| Conductor | Epic | Wall hit lays a track, then a train rams along it, 8 dmg | Wiki/tier text only (not caught in a frame) | S. "Most unfair P2W", in the Beginner Pack, Diamonds-only |
| Glass | Legendary | A shard lands on every touch and whenever it's hit, 4 dmg | Translucent faceted ball (wiki) | S. Lv 10 reward |
| Zone | Rare | Slices off a red damage zone, 4 dmg | **Seen:** thin red laser lines cut across the box and the cut-off part is shaded see-through red (red ball) | S |
| Dice | Epic | Dice hazards hurt by their number (1-6) | Wiki text | S. "A lasting hazard field" |
| Apple | Epic | Throws a slice every 1 s. Slices hurt 5 + slow; its own slices heal 3 + speed | **Seen:** small apple-slice icons scattered on the floor, green "+3" over the red apple ball | B. Clear heal numbers |
| Cannon | Epic | Wall-hit turrets fire 1 bullet/s for 1 dmg, last 25 s | **Seen (2v2):** small glowing orange turret dots along a wall (dark grey ball, red cross) | A |
| Acid | Rare | Poison puddles, 2 dmg | Wiki | C |
| Potion | Legendary | Throws potions that make zones for 5.5 s: blue freeze, green poison, red damage | Wiki | C. Day 7 login reward |
| Bomb | Epic | Bomb every 1.25 s, blows up after 4 s: 15 dmg + knockback | **Seen:** dark-purple ball with white triangle eyes, small dark bombs with big white countdown numbers "4" and "3", and an **orange fireball blast about 1/4 of the box wide** | A. Day 3 login |
| Ice Cone | Epic | Bombs burst into ice spikes | Cyan ball with white slice lines (seen in the pick grid) | A |
| Electro King | Rare | Wall nodes that make shock grids | Blue glowing ring ball | B |
| Ray | Rare | Wall turrets fire lasers across the arena | Wiki | C |
| WDC | Epic | Every 9 s a 3x3 grid (numbers 1-100) covers the box for 6 s; the cell it's in sets its bump damage | **Seen:** the box shows big white numbers "83 43 2 / 31 11 26 / 20 20 56" with grid lines, and the blue grid-ball leaves a thick blue blocky trail | C, but a big spectacle |
| Chess | Legendary | Dashes along chess-piece paths without taking damage | **Seen:** the **whole box turns into a black-and-white checkerboard**, the ball turns cyan with a rook or bishop icon, and red laser lines run along the rows and diagonals with a red glow | C (often misses). The biggest spectacle in the game |

### Orbits or fires things
| Ball | Rarity | Does | What you see | Tier / why liked |
|---|---|---|---|---|
| Blade | Rare | Orbiting blades that multiply, 8 dmg | **Seen:** small steel knives circle the ball. They're thin and hard to see from far away | B |
| Axe | Epic | One orbiting axe, 4 -> 12 dmg as its HP drops | Metal ball, orange stripe, wooden axe (wiki) | B. Lv 7 |
| Orbit | Legendary | Orbiting satellites | **Seen in the store:** grey ball with a pink core | Diamonds-only |
| Shuriken | Epic | Ricocheting shurikens, 6 dmg | **Seen (2v2):** dark grey 4-point stars bouncing around, about 1/3 of a ball wide | Diamonds-only |
| Machine Gun | Rare | Homing bullets that speed up for 10 s, then a 2 s pause, 1 dmg | **Seen:** yellow ball, tiny bullets, a cloud of red "-1" numbers | C |
| Bow | Rare | Heavy bouncing arrows, 9-26 dmg | Orange ball with a bow drawn on it | B |
| Thief | Epic | Knife fans, more at low HP | Wiki | A. Lv 3/4 |
| Hive | Legendary | A bee wave every 4 s (+1 bee per wave, up to 5) that circles in. 2 + 4 poison | Orange-gold honeycomb ball (wiki) | A. Strong in 2v2 |
| Beam | Legendary | Charges 2.5 s, then a 2 s tracking beam, up to 50 dmg | **Seen:** thin cyan line from the ball to its target, cyan ball with a zigzag | B. Easy to dodge |
| Lightwing | Mythic | Stops, charges 1 s, then fires a cone of 1-6 purple lasers that burn | Purple ball with neon rings (799 R$) | "Needs to be banned" videos |
| Cactus | Epic | Bouncing cacti, 6 dmg | **Seen:** small green cactus props bouncing around the box | B |
| Spear | Epic | Speeds up, then spears with knockback | Grey ball with a green spear | B |
| Harpoon / Hook | Leg / Rare | Pulls enemies around / hooks them into walls | Wiki | A / B |
| Shackles | Mythic | Traps enemies in rings, 3 dmg | Red ball with a white chain emblem (1,599 R$ bundle) | S. "Pay to win, worth 1,600" |
| Robux | Legendary | Robux spray, faster at low HP | Weekly top-50 spender reward | - |
| Range | Rare | A damage aura that grows, 3 dmg | **Seen:** a **thin gold see-through ring about 2.5 balls wide** around a yellow ball, very readable | B |
| Frost | Rare | A frost trail that freezes, 4 dmg | Wiki | B |
| Reforge | Rare | Wall hits power up a helper blade | **Seen:** a yellow helper ball with a hammer icon | B |

### Bumpers and special balls
| Ball | Rarity | Does | What you see | Tier / why liked |
|---|---|---|---|---|
| Vampire | Rare | Latches on: 3 x 4 drain + heal | **Seen:** a red ball with 2 white fangs stuck to the target, green "+4" over it and red "-4" over the target | S. Lv 5 |
| Snake | Rare | Every hit grows its tail | **Seen:** **5-8 fat white segments, each nearly a full ball wide**, snaking behind a white ball with a face. The most readable thing in any frame | A |
| Virus | Rare | Bump poisons for 15 ticks | **Seen:** green spiky ball, and the poisoned enemy gets a **green glow** | A |
| Electric | Rare | Bump stuns 3 s + 18 dmg, 8 s recharge | Blue ball with a lightning bolt | A |
| Burst | Rare | Dashes every 5 s: 20 bump + armour | Orange glowing ball | B |
| Charge | Rare | +3 bump every 1.5 s (up to 30) and grows | Cyan ring ball | C |
| Fibonacci | Epic | Bump 1, 2, 3, 5, 8, 13... | Dark blue ball with a gold phi. It has its own "This Ball must be BANNED" video | B |
| Cell | Rare | Grows, then splits into 3 when broken | **Seen:** a translucent green cell | C |
| Verity | Legendary | When hit, ~10% chance to change stage: Happy 5 -> Displeased 10 -> Monster 40 | **Seen:** a yellow smiley that becomes the trollface grin. It's in most YouTube thumbnails | C (luck), but the top **thumbnail and "banned" hook** |
| WDC / Chess | - | see above | - | - |

**What makes BvB fun to watch** (from the frames):
- Most of the box fills up: webs, lasers, spikes, a tail, a board.
- Each effect has one strong colour (white web, purple laser, red zone, green spike).
- Everything is big. Snake segments are nearly ball-sized, Range's ring is 2.5 balls wide, the blast is 1/4 of the box.
- Heals show as green numbers. Poison shows as a green glow on the ball.
- 2-3 balls take over the whole board (Chess, WDC).
- Small orbiting things (Blade knives, Axe) are the hardest to read, and they sit in B tier.

## 2. Our eggs: what you see today
52 entries in `C.Eggs` (47 can be rolled + Panda, Owl, Nova Seraph, Robux Egg as exclusives). Shell powers: Bouncy 5, Shield 4, Ghost 4, Chomp 4, Magnet 3, Heal 3, Burn 3, then 1-2 each. Hatch powers: **Dash 8**, Swarm 5, Roar 5, Laser 5, Fireball 5, Stomp 4.

| Look | Powers | What `EggBoard` draws |
|---|---|---|
| **Strong (leave as is)** | Train, Spikes, Web, Bombs, Sizzle, Stink, Frenzy, Wisps, Stars, Laser (Beam), Fireball | Lasting objects with their own colours, a light, particles and a spawn burst. This matches BvB |
| OK | Shield (ForceField bubble), Burn (Fire on the target), Freeze / Stare (ice / stone tint), Split / Swarm (mini eggs), Dash (gold trail), Stomp (Boom ring) | Readable, but small or short |
| **Weak** | Zap / Thunder / Rainbow / Stare lines (flat strips for 0.25-0.35 s), SpikeShot (default green rotated cube) | Too short or too generic |
| **Invisible** | **Chomp, Bouncy, Magnet, Heal, Gold, Roar, Blizzard** (and Ghost is only see-through) | Nothing. `Power` events aren't handled anywhere in `EggBoard` |

The weak and invisible powers are on: Dino, Shark, Sabertooth, T-Rex (Chomp); Bunny, Kitty, Dodo, Phoenix, Owl (Bouncy); Robot, Kraken, Leviathan (Magnet); Chick, Piggy, Unicorn (Heal); Golden Goose, Robux Egg (Gold); Mouse, Ghost, Alien, Pegasus (Ghost); Storm, Galaxy (Zap); Frost Wyrm (Blizzard); the 5 Roar hatchers; Rainbow / Unicorn hatch (Rainbow).

**BvB mechanics we lack:** Snake tail, board takeover (Chess / WDC), Zone slice, Hive homing bees, Glass shards, Cannon wall turrets, Dice, Apple slices with heal numbers, Potion colour zones, Fibonacci growth, Verity transform, Thief knife fans, Shackles rings, Machine Gun ramp, Orbit / Blade orbiters (our Wisps are close), Shuriken ricochet, Acid puddles (Sizzle / Stink cover this), Vampire latch, Range aura, Charge growth, Lightwing cone. We already match: Poison Spike = Spikes, Spider = Web, Laser = Laser, Conductor = Chick Train, Bomb = Bombs, Electric = Freeze (OnHit stun).

**Better left as is:** Chick Train, Spikes, Bombs (the numbered countdown is exactly BvB's), Sizzle, Stink, Frenzy, Wisps, Star Fall, Laser, Split / Swarm, Fireball, Shield bubble, and the crack / hatch / KO effects. Don't add more small orbiting things (Blade-style), because BvB's own data shows they read poorly.

## (a) Visual upgrades for our 10 weakest powers
Sizes are given in egg radii (R, about 2 sim units after `SizeScale`) and box widths (the playfield is 22 units). All of these are client-only in `EggBoard`, driven by the existing `Power` event (`{k="Power", u, name}`) or by snapshot state. No sim change. No words.

1. **Chomp** (Dino, Shark, Sabertooth, T-Rex). While `e.chomp` is armed, show 3-4 white triangle teeth (0.35R each) along the egg's front edge. This needs one new snapshot status bit. On the bite, two white jaw wedges (1.3R) snap shut at the contact point in 0.12 s, plus a red ring (0.8R -> 2.5R) and a stronger shake.
2. **Bouncy** (5 eggs). Show the stacks: 1-8 small gold pips in a ring around the egg (0.25R each, needs the stack count in the snapshot). From 4 stacks, add a pink-to-white speed trail. Each wall bounce makes a yellow "boing" star ring (1.5R). When it hits, all pips burst out.
3. **Heal** (Chick, Piggy, Unicorn). On each pulse, a **green ring grows to the real range** (Range 6, about 3R, so players see the damage area) with a soft green glow on the egg. Green "+N" numbers float up (same font as damage). **OK?**
4. **Magnet** (Robot, Kraken, Leviathan). Show a pulsing blue/red ring at Range 12 (about half the box, very faint, 0.85 transparent). Draw a **dashed blue tether** from the magnet egg to every enemy it's pulling, with small ripple rings moving inward along it.
5. **Ghost** (Mouse, Ghost, Alien, Pegasus). While it's see-through, it leaves 3 white wisp afterimages (fading copies of the shell, 0.8 transparent). On a spook hit, a purple ghost-face splash (2R sprite, about 0.4 s) pops off the target.
6. **Gold** (Golden Goose, Robux Egg). A slow gold sparkle all the time. When armour soaks a hit, a gold "ting" ring plus 4-6 gold coin chips burst out (reuse the Chip emitter tinted gold). This is the BvB Robux-ball "coin spray" feel.
7. **Roar** (5 hatchers). 3 orange arc waves (a cone of sound rings) grow from the critter out to Range 8 (4R) over 0.35 s. Every hit target gets the blue slow tint for `Time`.
8. **Blizzard** (Frost Wyrm, Penguin hatch). A white-cyan ring grows from the caster **to the whole box** in 0.4 s, a 1 s snow flurry falls across the box, and frozen eggs get an ice-block shell (a cube 2.2R, see-through cyan) instead of only a tint.
9. **Zap / Thunder / Rainbow bolts** (Storm, Galaxy, 2 Thunder, 2 Rainbow hatchers). Jagged 4-segment bolts, width 0.35 units, white neon core with a yellow (Rainbow: 6-colour) beam glow, lasting 0.45 s, with a star and ring where they hit. Rainbow also sends a rainbow ring over its allies when it heals and shields them.
10. **SpikeShot** (Hedgehog, Spider, Griffin hatch, Robux hatch). Draw real quills: a white-tipped brown wedge pair (like Thorn), 1R long, pointing where it flies, with a short white trail.

Also: give **poisoned** eggs BvB's green glow (a PointLight + a green Highlight-style rim, not only a tint), and make the Dash trail wider (1.2R) with 2 afterimages so 8 Dash hatchers don't all look like the Golden Yolk boost.

## (b) 8 new egg-themed powers (deterministic, using the sim's seeded `s.rng`)
1. **Duckling Line** (Snake) - new *Mama Duck Egg*, **Epic**. Each hit it lands adds one duckling to a tail that follows its last positions (a ring buffer of the path, gap 1.1R, up to 8). An enemy touching a duckling takes 3 + a small push, and that duckling stays. Look: a line of yellow chick balls (0.7R) with orange beaks, bobbing, getting smaller toward the end. It reads from the walkway.
2. **Shell Shards** (Glass) - new *Crystal Egg* (or Dodo), **Legendary**. Each wall touch, each bump and each time it takes damage drops one shell shard where it is (up to 10, the oldest goes). An enemy touching a shard takes 4, and the shard breaks. Look: white / pale-cyan triangle shards (0.5R) lying flat with a glint, that burst into Chip particles when touched.
3. **Queen Bee** (Hive) - give it to *Bee Egg*, or make a new *Queen Bee Egg* at **Legendary**. Every 4 s a wave of 1, 2, 3... (up to 4) bees. Each bee curves toward the nearest enemy at 1.3x egg speed, turning a fixed amount per tick (an arc, not a straight line). On contact: 2 + poison 2 dps for 2 s, then the bee is gone. Look: yellow-black striped mini balls (0.35R) with white wing flickers and a short yellow trail.
4. **Egg Carton** (WDC / Chess board takeover) - new *Carton Egg* (cardboard shell with a printed grid), **Epic**. Every 9 s, for 5 s, the box becomes a 3x3 grid of cardboard cells with a number 1-40 each (from `s.rng`). Its bump damage = the number of the cell it's in. Look: cream carton tiles over the navy floor, each with a big white bold number (BvB font). The whole box changes, which is BvB's top spectacle.
5. **Nest Turrets** (Cannon) - give it to *Pterodactyl* or *Griffin* (shell power), or a new *Cannon Chick Egg*, **Epic**. A wall touch builds a twig nest on the wall (up to 3, each lasting 20 s). Each nest fires a seed at the nearest enemy every 1 s for 1 dmg. Look: a brown twig half-ring (1R) with a chick head popping up as it fires, and yellow seed pellets with a light trail.
6. **Hot Pan** (Zone) - new *Frying Pan Egg* (black pan-shell, yellow yolk pattern), **Rare**. Every 6 s it draws a straight line across the box between itself and the enemy (perpendicular to the line joining them), and the half without it becomes hot for 3 s: 4 dps. Look: a thin red-orange laser line, then that half tinted see-through orange-red with rising steam puffs.
7. **Mood Egg** (Verity) - new *Smiley Egg*, **Legendary**. Each hit it takes has a 12% chance (`s.rng`) to move up a mood: Happy (bump 4) -> Grumpy (10) -> Monster (30). The mood stays for the round. Look: the face changes from a big smile, to angry brows with a red shell, to a jagged monster grin with glowing red eyes and a dark shell. A hatch-style pop marks each change. It's made for thumbnails.
8. **Paint Splash** (Potion) - new *Easter Egg* (striped pastel shell), **Legendary**. Every 4 s it throws a paint blob a fixed distance ahead of the nearest enemy, cycling blue -> green -> red (fixed order, so no luck). The splat (radius 2.4) lasts 5 s: blue = slow 50%, green = poison 3 dps, red = 6 dps. Look: a flat paint splat disc with drips in a strong pastel colour, plus a little arc as it's thrown. It's an Easter look kids recognise.

Backup idea: **Snowball** (Fibonacci). Each bump it lands adds damage 1, 2, 3, 5, 8, 13, and it resets when it's hit. Show gold rings around it, one per step (no words).

Balance: run every new power through `EggSimTest` batches and set `P`, the same as the 2026-10-09 retune. None of them deal bump damage except Mood Egg / Carton / Snowball (bumper eggs, `B` > 0).

## Sources
[BvB wiki API (ball pages)](https://ball-vs-ball.fandom.com/api.php?action=query&list=categorymembers&cmtitle=Category:Balls&cmlimit=200) · [games.gg tier list](https://games.gg/roblox/guides/ball-vs-ball-tier-list/) · [progameguides tier list](https://progameguides.com/roblox/complete-ball-vs-ball-tier-list/) (403, S tier from search snippets: Conductor, Laser, Zone, Shackles, Vampire) · YouTube: [MvHZX9Vodc4](https://www.youtube.com/watch?v=MvHZX9Vodc4), [uVgRbKSF0YE](https://www.youtube.com/watch?v=uVgRbKSF0YE), [sNfOGVKjM_8](https://www.youtube.com/watch?v=sNfOGVKjM_8), [JsCTOtj2NDE](https://www.youtube.com/watch?v=JsCTOtj2NDE) (Verity "banned", title only), [ad8qYs0CBCA](https://www.youtube.com/watch?v=ad8qYs0CBCA) (viral ball-fight shorts that inspired the genre) · Code: `EggConfig.luau` C.Abilities / C.Eggs, `EggSim.luau` `fire` / `wallTouch` / `bump`, `EggBoard.luau` `newObj` / `placeObj` / Fx handler.
