> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Ball VS Ball Damage Reference

What numbers BvB uses for HP, hits, ticks, cooldowns and heals, so we can balance Egg VS Egg the same way.

Date: 2026-10-10 · Links: [[Egg VS Egg]] [[Ball VS Ball Research]]

Most numbers come from the fan wiki's ball infoboxes (`health`, `contact_damage`, `ability_damage`) and page text. The wiki has **no cooldown field**, so cooldowns are only known where the page text says them. "?" = not on the wiki.

## 1. Numbers by type (archetype)

| Type | Example balls | HP | Damage per hit / tick | Cooldown / timing | Heal |
|---|---|---|---|---|---|
| Bumper (hurts on touch) | Burst, Charge, Electric, Virus, Chess, Cell, WDC | 100 (WDC 120) | 5-10 per bump (Burst 20 while dashing) | Burst dash every 5 s for 1.5 s | - |
| Projectile (shoots things) | Machine Gun, Thief, Shuriken, Cactus, Spear, Bow, Robux, Hook | 100 | 1-10 a hit (Machine Gun 1, Thief 3, Shuriken/Cactus 6, Spear 10, Bow 9-26) | Machine Gun: fires 10 s, gets faster, then 2 s pause | - |
| Trap / zone (stuff left in the box) | Poison Spike, Big Spike, Spider, Glass, Cannon, Laser, Zone, Dice, Electro King, Ray, Conductor, Acid, Apple, Bomb | 100 (Big Spike 110) | 1-8 a touch (Spider 1, Cannon 1/s, Electro King 2, Laser 3, Glass/Zone 4, Ray 5, Big Spike 6, Conductor 8, Dice 1-6) | Apple slice every 1 s; Cannon turret lasts 25 s; Potion zone 5.5 s | Apple 3 on own slice |
| DoT (poison / burn) | Virus, Poison Spike, Hive, Lightwing, Electric, Acid | 100 | Ticks of 1-4 (Virus 1 x15, Poison Spike 1 x10, Hive 2 x2, Electric 3 x6, Lightwing 4 x5) | Hive bee every 4 s; Lightwing every 3 s | - |
| Healer / drain | Vampire, Apple | 100 | Vampire 4 x3 = 12 | ? | Vampire heals what it drains (12); Apple 3 |
| Summoner / splitter | Cell, Hive, Blade, Orbit, Reforge, Conductor | Cell 15 per mini | Cell bump 5; bee 2 + 4; blade 8; train 8 | Cell grows 3 s, then splits into 3; bee every 4 s | - |
| Transformer / scaling | Verity, Fibonacci, Charge, Axe, WDC | 100-120 (Axe, Fibonacci, WDC 120) | Verity 5 / 10 / 40; Fibonacci 1, 2, 3, 5, 8, 13...; Charge 10 +3 a charge (to 30); Axe 4 -> 12 as HP drops; WDC 1-100 | Charge +1 every 1.5 s, resets on hit; WDC grid 6 s on, 3 s off | - |
| Beam / laser | Beam, Lightwing, Laser, Ray | 100 | 3-5 a tick | Beam: charge 2.5 s, fire 2 s, 0.6 s rest | - |
| Control (freeze / stun / slow) | Electric, Frost, Shackles, Hook, Harpoon, Potion | 100 | Electric 18 over a 3 s stun; Frost 4; Shackles 3; Hook 3 | Electric 8 s recharge | - |
| Big hitters | Bomb, Bow, Beam, Lightwing, Electric | 100 | Bomb 15; Bow up to 26; Beam up to 50 total; Lightwing up to 28 a volley; Electric 18 total | Bomb dropped every 1.25 s, blows up after 4 s | - |

## 2. Every ball with numbers

Rarity: R Rare, E Epic, L Legendary, M Mythic. Contact = bump damage.

| Ball | Rarity | HP | Contact | Ability damage | Cooldown / timing | Notes |
|---|---|---|---|---|---|---|
| Acid | R | 100 | 0 | 2 | ? | Poison puddles |
| Apple | E | 100 | 0 | 5 + 1 s slow | slice every 1 s | Own slice heals 3 + speed 1 s |
| Axe | E | 120 | 0 | 4 -> 12 | - | Spins faster and hits harder at low HP |
| Beam | L | 100 | 0 | 3 a tick, up to 50 | charge 0.5 + 2.5 s, fire 2 s, rest 0.6 s | Tracking beam |
| Big Spike | R | 110 | 0 | 6 | on wall hit | Big wall spikes |
| Blade | R | 100 | 0 | 8 | ? | Orbiting blades that multiply |
| Bomb | E | 100 | 0 | 15 + knockback | bomb every 1.25 s, fuse 4 s | Day 3 login |
| Bow | R | 100 | 0 | 9-26 | ? | Heavy bouncing arrows |
| Burst | R | 100 | 5 | 20 while dashing | dash every 5 s, lasts 1.5 s | |
| Cactus | E | 100 | 0 | 6 | ? | Bouncing cacti |
| Cannon | E | 100 | 0 | 1 a bullet, 1/s | turret lasts 25 s | Turret on each wall hit |
| Cell | R | 15 (each split) | 5 | 0 | grows 3 s | At 0 HP splits into 3 x 15 HP, they split again |
| Charge | R | 100 | 10 | +3 a charge (to 30) | +1 charge every 1.5 s | Resets on hit |
| Chess | L | 100 | 7 | 7 | ? | Invincible while dashing |
| Conductor | E | 100 | 0 | 8 | ? | Train on track |
| Dice | E | 100 | 0 | 1-6 | ? | Dice hurt by their number |
| Electric | R | 100 | 10 | 3 x 6 = 18 + 3 s stun | 8 s recharge | |
| Electro King | R | 100 | 0 | 2 | ? | Wall nodes make shock grids |
| Fibonacci | E | 120 | grows | 1, 2, 3, 5, 8, 13, 21... | - | Needs ~10 hits to matter |
| Frost | R | 100 | 0 | 4 + freeze | ? | Frost trail |
| Glass | L | 100 | 0 | 4 a shard | on every touch | Lv 10 reward |
| Hive | L | 100 | 0 | 2 + 2 x 2 = 6 a bee | bee every 4 s | Up to 5 bees |
| Hook | R | 100 | 0 | 3 | ? | Hooks into walls |
| Ice Cone | E | 100 | 0 | 5 | ? | Bombs burst into ice spikes |
| Laser | E | 100 | 0 | 3 | on wall hit | Links lasers |
| Lightwing | M | 100 | 0 | 4 x 5 burn = 20 (up to 28) | every 3 s, 1 s charge, 1 s lasers | 799 R$ |
| Machine Gun | R | 100 | 0 | 1 a bullet | fires 10 s (speeds up), 2 s pause | Homing |
| Poison Spike | E | 100 | 0 | 5 + 1 x 10 poison + slow | on wall hit | Spikes stay |
| Potion | L | 100 | 0 | depends on potion | zone lasts 5.5 s | Freeze / poison / damage zones |
| Range | R | 100 | 0 | 3 | - | Aura grows |
| Ray | R | 100 | 0 | 5 | ? | Arena-wide turret lasers |
| Robux | L | 100 | 0 | 3 | faster at low HP | Weekly spender reward |
| Shackles | M | 100 | 0 | 3 | ? | Traps in rings |
| Shuriken | E | 100 | 0 | 6 | ? | Ricochets |
| Spear | E | 100 | 0 | 10 | ? | Speeds up |
| Spider | R | 100 | 0 | 1 | on wall hit | Web lines |
| Thief | E | 100 | 0 | 3 a knife | more at low HP | |
| Vampire | R | 100 | 4 | 4 x 3 = 12 drain | ? | Heals what it drains |
| Verity | L | 100 | by form | 5 / 10 / 40 | - | Transforms when hit |
| Virus | R | 100 | 6 | 1 x 15 poison + slow | - | |
| WDC | E | 120 | 5 | 1-100 (grid cell) | grid 6 s on, 3 s off | |
| Zone | R | 100 | 0 | 4 | ? | Red zone |

No numbers on the wiki: Harpoon, Orbit, Reforge, Snake.

## 3. Key takeaways for balancing

- **HP is 100.** Only 4 balls have more: Big Spike 110, Axe / Fibonacci / WDC 120. Cell's minis have 15.
- **Bumps are small or zero.** 35 of the 46 wiki balls do 0 on touch. Bumpers do 4-10.
- **A normal hit is 3-8.** Most ability hits sit there. Very fast things (Machine Gun, Cannon, Spider) do just 1.
- **Ticks are 1-4.** Poison 1 a tick for 10-15 ticks; burn 4 a tick for 5 ticks. Poison usually also slows.
- **Only slow, big hits reach 15-26** (Bomb 15 with a 4 s fuse, Electric 18 on an 8 s recharge, Bow up to 26). Totals of 40-50 need a long windup (Beam 2.5 s charge, Verity's last form).
- **Heals are small: 3 a pickup**, or drain equal to damage (Vampire 12).
- **Cooldowns are 1-8 s** (Apple 1, Bomb 1.25, Charge 1.5, Lightwing 3, Hive 4, Burst 5, Electric 8).
- On screen: red "-N" damage numbers above the ball (e.g. "-10").

## 4. Sources

- Fan wiki, all ball pages in one API call: https://ball-vs-ball.fandom.com/api.php?action=query&generator=categorymembers&gcmtitle=Category:Balls&gcmlimit=100&prop=revisions&rvprop=content&rvslots=main&format=json&formatversion=2
- Fan wiki ball list: https://ball-vs-ball.fandom.com/wiki/Balls
- games.gg tier list: https://games.gg/roblox/guides/ball-vs-ball-tier-list/
- Red "-10" damage number in a fight frame: https://i.ytimg.com/vi/BKDeGb6NnGI/hq3.jpg
- Earlier notes: [[Egg VS Egg Fight Spectacle vs BvB 2026-10-09]], [[Ball VS Ball Gap List 2026-10-09]]

## Egg VS Egg mapping

Balance pass 2026-10-10 (`EggConfig.luau` C.Abilities `Type` + numbers, `EggSim.luau`). Follows BvB's rules:
- **Same share of HP per hit as BvB.** Ours is two lives (Shell + Heart), about 55-77 HP in total, and a typical hit is 3-12, so the loser takes about 14 hits per round (BvB: 3-8 of 100, 12-30 hits). Rounds average about 17 s.
- **Rarity is not strength.** HP and damage get no bonus from rarity. Rarer eggs only have the showier kit, plus a per-egg fine-tune P (0.8-1.3).
- All numbers are whole, and the HP drops by exactly the red number. Burn / poison tick every 0.5 s for 2-3 (BvB ticks are 1-4). Heals are small green numbers (+2 to +8).

| Our type | Our eggs (shell power) | Numbers shown | BvB match |
|---|---|---|---|
| Bumper | Dino, Shark, Sabertooth, T-Rex (Chomp), Bunny, Kitty, Owl (Bouncy), Ptero (Dash), Megalodon (Frenzy), Ghost, Alien, Pegasus (Ghost) | bump 5-11, bite / dash up to ~20 | Burst, Charge, Vampire |
| Projectile | Bee, Griffin, Kitsune, Shadow Phoenix | spike / bee 3-4 (+ poison), flame 9, fireball 10-13 | Thief, Shuriken, Hive |
| Trap / zone | Hedgehog, Spider, Octopus, Bomb, Dodo, Crystal, Celestial, Nova Seraph, Chick Train | web / shard / spike 4-7; train / star 11-18; bomb 15 | Spider, Poison Spike, Glass, Conductor, Bomb (15) |
| DoT | Lava, Dragon, Cerberus, Fried, Rotten, Easter, Pan, Phoenix | ticks of 2-3 | Virus, Acid, Lightwing |
| Healer | Chick, Piggy, Unicorn | aura 4-5, green +2 to +8 | Apple, Vampire |
| Tank | Turtle, Triceratops, Panda, Rainbow (shield), Golden Goose, Robux (gold) | bash 6-14, a shield blocks 3 hits | Burst armour |
| Summoner | Frog, Hydra (mini eggs), Mouse, Mama Duck (ducklings) | 4-12 | Cell, Hive |
| Beam | Storm, Galaxy (+ Thunder / Rainbow hatch) | 6-9 | Beam, Laser |
| Control | Penguin, Yeti (freeze bumpers, like Electric), Basilisk, Frost Wyrm, Robot / Kraken / Leviathan (magnet) | 4-10 + a freeze / stone | Electric, Frost, Shackles |
| Blast | Mammoth (+ Stomp / Roar hatch) | 7-12 | Bomb blast |
| Transformer | Mood (bump x1 / x2 / x3), Egg Carton (bump = its cell's number, 4-15) | 4-18, a Monster head-on up to ~46 | Verity, WDC |

Results and the hit-number histogram are in [[Changelog]] 2026-10-10 "damage balanced by egg TYPE".
