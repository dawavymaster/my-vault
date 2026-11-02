> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Swoozy Next Game (2026-10-04, ~8:20 PM PT)

dj's ask: 5 really strong ideas for the next Swoozy Games game. No code. Each must pass all 9 bars: all ages (7 and 16), 3rd-grade title with 2-4 short words, a specific core fantasy, a loop you can say in under 10 s, high revenue, high retention (D1 and D8-28), high player potential plus better with friends, not taken (Roblox search), buildable from Build A Nest systems, and none of the banned themes.
Read first: Roblox Algorithm + Market 2026-10-04, Core Fantasy, [[Competition Filter]], [[Idea Lead]], [[Naming Keywords]], Trend Scout, [[Ideas/Scored Shortlist 2026-10-04]], [[Ideas/500 Ideas 2026-10-04]], [[Ideas/2000 Ideas 2026-10-04]], all Batch notes, Analytics Log, Changelog.
Repeat check: every candidate title was matched against the ~2,660 titles in those notes. Titles already in them were dropped.
**Scores and rankings are Claude's judgment, not data. Player counts come from the source and time given next to them.**

## Chart snapshot
- **Roblox explore API, Top Playing Now, 8:09 PM PT:** Steal An Egg 1,258,043 · Brookhaven 272,150 · Adopt Me 192,781 · MM2 165,730 · 99 Nights 151,531 · Blox Fruits 143,584 · Dandy's World 126,159 · Jujutsu Shenanigans 111,554 · RIVALS 101,366 · Ride A Pet 100,516 · Huss Valley 88,470 · Steal a Brainrot 85,367 · Fish It 74,513 · Fisch 68,826 · +1 Speed Keyboard Escape 52,282 · Volleyball Legends 45,664 · Illegal Soccer 42,812.
- **Same API, 8:17 PM PT:** +1 Stone Skipping 22,489 (#38) · Command An Army 21,156 (#42) · Build An Ant Empire 20,732 (#44) · Pet Store Tycoon 10,668 (#95).
- **Up-and-Coming, 8:09 PM PT:** 7 Days Cat-Sitting 13,663 · Steal Animal Egg 12,924 · +1 Wings For Eggs 12,467 · Drill for Eggs 11,758 · Pet Store Tycoon 10,716 · Peel THE Potato 8,916 · dogs 8,125 · Survive a Million Monkeys 6,736 · Melt All The Ice 3,680. Top Trending also had Build the Pyramid! 14,192 and Paint to Get Rich 10,395.
- **endgametools.com top 50 (snapshot Oct 5 01:18 UTC = Oct 4 6:18 PM PT):** Steal An Egg 1,264,462 · Brookhaven 352,422 · Adopt Me 221,335 · MM2 220,096 · 99 Nights 183,802 · Ride A Pet 99,706 · Huss Valley 109,937.
- **Rotrends:** the page is drawn in the browser, so WebFetch and curl both got an empty table. No Rotrends numbers tonight.
- **What it means:** steal-egg clones still own the top. Two formats are rising. One is crowd fantasies: an army or swarm of things that follow you (Command An Army, Ant Empire, Million Monkeys). The other is cheap, satisfying, one-verb sims (Stone Skipping, Peel THE Potato, Melt All The Ice).

## Name-check method
Roblox omni-search, `apis.roblox.com/search-api/omni-search?searchQuery=<name>&sessionId=<uuid>&pageType=all`, called with curl/python from Claude's box. No login was needed; it answered without a roblox.com session. Checked 8:10-8:16 PM PT. For close twins, game descriptions came from `games.roblox.com/v1/games`. "Playing" is the live count at check time.

## THE 5

### 1. Walk 100 Dogs
- **Core fantasy:** I'm the dog walker with a giant pack of dogs pulling me through town.
- **10-second loop:** Walk, and every step your dogs earn coins. Spend coins to roll a new dog and clip it to your leash, so a bigger pack means more coins.
- **7 and 16:** For a 7-year-old: puppies, and lots of them. For a 16-year-old: the meme picture of one person dragged by 50 dogs, plus rare-dog flexing. Not babyish, not edgy.
- **Money:** Rolls for rare dogs (Golden, Rainbow, Galaxy, Shiny, a secret 1 in a million). Cheap 5-36 R$ luck boosts and "+1 leash" buys. Passes: 2x coins, auto-roll, extra leash slots. Mutations (rain = Muddy, storm = Thunder) restart the chase each time.
- **Tomorrow and in 3 weeks:** The pack keeps earning offline (8 h cap like BN). Each day a rare dog shows up at the shelter. Every week there's a Saturday Dog Show where your best dog can win a badge or hat. The long chase is 100 dogs, a full index, and secret dogs.
- **Friends:** Walk together and both packs merge into one huge crowd with a friend boost. The dog park is where you show off.
- **Icon:** One kid yanked off their feet by a fan of leashes holding 15-20 different dogs, with a gold dog in front.
- **Name check (8:10-8:13 PM PT):** No exact "Walk 100 Dogs" or "Walk a Dog". Closest are Dog Walk [2 Player Obby] 1,161-1,185 (two friends roped together in an obby, not a pack sim), Dog Race event 876-901, and dogs 8,118-8,162 (horror: survive hordes of dogs).
- **Biggest risk:** 100 animated dogs per player could lag phones. Use cheap low-poly dogs, show only nearby packs in full, and use an LOD crowd. Search also mixes us with Dog Walk and dogs.

### 2. Pull a Bunny
- **Core fantasy:** I'm a magician pulling super-rare bunnies out of my top hat.
- **10-second loop:** Tap your hat to pull out a random bunny. It hops onto your stage and the crowd pays you. A bigger hat pulls rarer bunnies.
- **7 and 16:** For a 7-year-old: magic plus bunnies. For a 16-year-old: the RNG reveal and the "1 in 1,000,000" flex that Sol's RNG and Anime Dice sell (31K and 70K on charts tonight).
- **Money:** Each pull is a roll (the Catch a Crab / BN dice odds model). Cheap luck and fast-pull buys, and an auto-pull pass. Hats are a ladder with rebirth. A server-luck purchase gives everyone luck and puts your name in chat. Rare pulls go to global chat.
- **Tomorrow and in 3 weeks:** The stage crowd keeps paying offline. The Lucky Hat of the Day gets free pulls. Full-moon weather brings Moon bunnies. A weekly Magic Show event. The long chase is the secret bunnies and the index.
- **Friends:** Friends in your audience add crowd cash and luck. "Double Trick" means two friends pull at the same moment for a rarity combo. Everyone sees a big pull.
- **Icon:** A black top hat with a glowing rainbow bunny bursting out and gold sparkles. "1 in 1,000,000" above it is optional.
- **Name check (8:14 PM PT):** No exact "Pull a Bunny" or "Pull a Rabbit". Closest are Pull An Egg 3,915-3,940 (lift weights and drag eggs, a steal clone), [SCI-FI] Pull A Sword 2,434, [EVENT] Pull a Sword 555, and +1 Jump Bunny Escape 837. "Magic Hat" search found no magician game.
- **Biggest risk:** "Pull a ___" titles read as the sword and egg strength clones. The hat must do the work in the icon. Friends are a bonus here, not the core.

### 3. Stack a Pet
- **Core fantasy:** I'm stacking my pets into a wobbly tower taller than the clouds.
- **10-second loop:** Roll a pet and drop it on top of your tower. A taller tower earns more, and you rebirth to start a bigger one.
- **7 and 16:** For a 7-year-old: a silly pile of cats, dogs and bunnies. For a 16-year-old: the "cat stack" meme and the tallest tower on the server.
- **Money:** Rare pets are bigger, so they add more height. Cheap luck buys and an auto-stack pass. Mutations from weather. "Skip to the next layer" products.
- **Tomorrow and in 3 weeks:** Offline earnings and a daily rare pet. A weekly "Reach the Moon" server race. Sky zones (clouds, space) are milestones.
- **Friends:** Join towers with a friend so you go higher together. Climb a friend's tower. The server's tallest tower shows from everywhere.
- **Icon:** A tall wobbly tower of cartoon pets with a crowned cat at the top above the clouds.
- **Name check (8:16 PM PT):** No exact "Stack a Pet" or "Stack Pets". Closest are Stack A Butter Squishy [ASMR] 2,911-2,965 (shows the "Stack a" format is live), TROLL Cat Tower 308, Build an ASMR Tower 1,319, and WYR: Build a Pet Tower 0.
- **Biggest risk:** It is almost a reskin of Build A Nest (stack rings, birds on top). That makes it cheap, but it could split our own players. "Pet" is a broad noun (dj's "too broad" note). The verb carries the idea, so the icon has to show the tower.

### 4. Smash a Pinata
- **Core fantasy:** I smash a giant pinata and rare prizes rain down.
- **10-second loop:** Hit the pinata until it bursts, then grab the toys and pets that fall out. They sit on your shelf and earn.
- **7 and 16:** For a 7-year-old: birthday-party smash. For a 16-year-old: loot explosions and lucky drops.
- **Money:** Rare pinatas (Golden Llama, Galaxy Unicorn). Bat upgrades. Luck. A Mega Pinata you can buy for the whole server: everyone gets drops and your name goes up. That is a social spend people repeat.
- **Tomorrow and in 3 weeks:** A daily pinata, an hourly server Mega Pinata, weekly themes (holiday pinatas), and the collection index.
- **Friends:** The Mega Pinata takes the whole server, and more hitters means it bursts faster with more loot. This is the strongest co-play hook of the five.
- **Icon:** A rainbow llama pinata bursting open with gold toys flying out.
- **Name check (8:13 PM PT):** No exact. Closest are Smash a Piggy 399 (smash piggy banks for random loot with luck, made Aug 2026, **the same loop**), Smash the City 728, and Break Pinata for Brainrots 0.
- **Biggest risk:** "Pinata" is not an easy 3rd-grade word (Spanish spelling, and Roblox titles drop the ñ). Smash a Piggy already runs the loop. Pinatas mean candy, so prizes must be toys and pets (food fence).

### 5. Lead a Wolf Pack
- **Core fantasy:** I'm the alpha wolf, and my pack grows every night.
- **10-second loop:** Run with your pack and collect coins. Howl to call a new wolf, and rare ones come at night.
- **7 and 16:** For a 7-year-old: wolf pups. For a 16-year-old: wolves are cool, and it plays like the wolf roleplay audience (Warrior Cats 5,171 shows the animal-pack crowd is there).
- **Money:** Rare wolves (Moon, Fire, Ice, Shadow). Howl luck. Night skip. Pack-size passes.
- **Tomorrow and in 3 weeks:** Full-moon nights on a schedule, a weekly "Moon Howl" event, and offline pack earnings.
- **Friends:** Packs merge, and a group howl calls rarer wolves.
- **Icon:** A white wolf howling at a big moon with glowing eyes of the pack behind.
- **Name check (8:12 PM PT):** No exact "Lead a Wolf Pack" or "Wolf Pack". Closest are Warrior Cats: Ultimate Edition 5,171, Wild Horse Islands 3,866, and A Lion's Pride 979, all roleplay and none a pack sim.
- **Biggest risk:** It is the same follower engine as Walk 100 Dogs, so pick one, not both. Four words, and "pack" also means card pack or backpack (Pack A Rare Card had 3,356 playing in the same search).

## Ranking
1. **Walk 100 Dogs.** Best click picture and fantasy, it rides the crowd format, and friends join in naturally.
2. **Pull a Bunny.** Best money and cheapest build, since every tap is a roll. Friends are weaker.
3. **Smash a Pinata.** Best co-play, but a weaker title word and a live loop twin.
4. **Stack a Pet.** Cheapest build, but too close to Build A Nest.
5. **Lead a Wolf Pack.** The older-skewing backup for #1.

**Pick: Walk 100 Dogs.** Confidence is moderate-low. It is judgment, and there's no player data for this title. What would prove or disprove it:
- First, check a Studio clip of one player with 20+ dogs on an iPhone. If it can't hold 30+ FPS on phones, drop to #2 Pull a Bunny.
- Then run the BN-style ad test with 2 icons at $5/day. Ad CTR should reach at least Build A Nest's 4.5%.
- Then the funnels. Onboarding to first rebirth should beat BN's 23.6% of finishers. D1 should reach the 8.94% median and D7 the 0.79% median (benchmark screenshot in Roblox Algorithm + Market 2026-10-04).
- The share of sessions with friends together (co-play) should be visibly higher than BN's.

**Build A Nest lessons applied:** each walk step earns coins with no tap. A roll is one tap, never a confirm. The first dog and first leash cost what a new player earns in under 2 minutes. The first rebirth is guided by the tutorial and set at about 8 minutes, like BN's pace bot.

## Kill list (brainstormed, then killed, with the strongest reason)
| Idea | Why it dies |
|---|---|
| Survive a Scarecrow | The Halloween theme fades Nov 1, inside the 28-day window. Survival rounds have weak RNG and repeat-buy revenue. Almost no BN reuse. Search 8:10 PM PT: no exact; 99 Nights 151K owns the format. |
| Swing an Umbrella | No clear "I get to feel like ___". Search: Swing For Eggs 7,557 owns "Swing". |
| Shoot a Marble | Marbles mean little to a 16-year-old, and "Shoot" reads like a gun game. Search: Huge Marble Slide 816, Marble Mania 39. |
| Roll a Snowball (Katamari) | **Exact title already exists:** "[PETS] Roll a Snowball", 7 playing, 2.4M visits, made Dec 2025, same loop. It was tried and faded. Also seasonal. |
| Float a Balloon / Hold a Balloon | Balloon Game 516 playing (117M visits) already owns "fly up with balloons to planets". Balloons And Ropes 628. Blow 100 Balloons To Fly! 23. |
| Shave a Sheep | Shepherd Simulator 816 already owns "grow your flock + rare sheep". Catch the Sheep! 175 has offline wool. Weak friends hook. |
| Dig a Dino | Exact "Dig a Dino" exists (8). Dino titles are busy: Ride a Dino 579, Merge a Dino 427, +1 Dino Evolution 1,011. Dig & Clean 3,890. Vault already killed Dig a Fossil. |
| Chase a Tornado | Twisted 2,021 and Just Tornadoes 1,508 own storm chasing. |
| Smash/Hit a Home Run | [EVENT] Hit Home Runs 482 is basically the same title and fantasy. |
| Make a Wish | Exact exists (17). Throw a Coin 3,220 owns the wishing well. |
| Drive a Bus | Exact "Drive A Bus" 1,190 playing. |
| Cast a Spell | Elemental Magic Arena 3,850 and Wacky Wizards 436 own wizards. |
| Open a Portal | Exact exists (26). Portal Asylum 1,559 and Portal Arena 887. |
| Rescue a Pet | Rescue Pets! 215 is the same fantasy, at the ~200 line. Mostly a 7-year-old fantasy. |
| Throw a Snowball | PvP snowball fights: weak rarity and seasonal. Snowball Battles 107. Vault has Snowball Wars (0). |
| Launch a Firework | Fireworks Playground 385 (sandbox). Weak collection and seasonal. |
| Wake a Giant | No clear loop. Don't Wake Up for Eggs 3,360 owns "don't wake it". |
| Lead a Parade | The same follower engine as #1 with a weaker fantasy. |
| Pull a Sled | A dog-team twin of #1, and winter-only. |
| Bowl a Strike | Bowling search is all dead games (10 or fewer). No proven audience. |
| Spin a Top / Catch a Ghost / Fly a Kite / Race a Snail / Tame a Horse / Ride a Wave / Grow a Snowball / Ride a Balloon | **Already in the vault** (2000 / 500 / Batch lists), so not repeated. |
| Pet Rock / Grow a Rock | My Pet Rock 77. The fantasy is weak for 7-year-olds. |

## Open
- dj's reactions are pending.
- graphify could not run tonight. The uv tool env `AppData\Roaming\uv\tools\graphifyy` is missing ("uv trampoline failed to canonicalize script path"), so neither `graphify query` nor `--update` worked. Needs a reinstall (dj's call).

## Follow-up
- dj picked **Smash a Pinata** to go deeper (~8:36 PM PT) -> [[Ideas/2026-10-04 Smash a Pinata Deep Dive]]
