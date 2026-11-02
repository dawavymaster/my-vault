> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Smash a Pinata - Deep Dive (2026-10-04, ~8:40 PM PT)

dj picked the **Smash a Pinata** direction from [[Ideas/2026-10-04 Swoozy Next Game]] and asked to go deeper, not to make a longer list. Two risks were flagged there: "pinata" is not an easy 3rd-grade word, and Smash a Piggy already owns the smash-for-loot loop.
**Rankings and design are Claude's judgment, not data. Player counts come from the source and time shown. No revenue is invented.**
Method: Roblox omni-search (`apis.roblox.com/search-api/omni-search`) plus `games.roblox.com/v1/games` (playing, visits, created, updated), `apis.roblox.com/game-passes/v1/universes/<id>/game-passes` (public passes and prices), and `thumbnails.roblox.com` (icons). Run with curl/python from Claude's box. No login was needed. Checked 8:36-8:39 PM PT. "Updated" times are UTC from the API. Dev products are not public, so they are unknown.

## 1. Competitor study (8:37 PM PT)
| Game | Playing | Visits | Created / updated (UTC) | Icon | Loop | What it sells (public passes) |
|---|---|---|---|---|---|---|
| **Smash a Piggy** | 380 | 517,700 | 2026-08-20 / 2026-10-03 | Avatar swinging a hammer at a gold Egyptian piggy, red "UPDATE 1" bar | Smash piggy banks for random loot, sell loot, upgrade, luck, offline cash, daily luck multiplier | **No public passes** (dev products unknown). 96% like rate (1,448 up / 59 down), 1,689 favs |
| Break a Lucky Block! | 558 | 589.4M | 2025-12-12 / 2026-05-09 | Avatar + Sammy on rainbow "?" blocks | Sneak past Sammy, break lucky blocks, grab brainrots, plot earns | none public. Last update in May, now fading |
| Break a Brainrot Egg! | 5,200 | 126.7M | 2026-01-02 / 2026-10-03 | Avatar with golden hammer + toilet brainrot, "2x CASH" | Break eggs/blocks for brainrots, base earns, level up, rebirth. "No Sammy chasing - stress-free" | Starter Pack 9, Magic Carpet 39, Hammer Auto Swing 99, 2x Money 149, VIP 299. 2x cash every Sunday, Admin Abuse |
| Break and Steal an Egg | 52,534 | 21.9M | 2026-09-05 / 2026-10-04 | Avatar + glowing red egg in a nest | Break eggs, steal animals, escape guards (steal clone) | none public |
| Crack The Egg | 979 | 2.07M | 2026-09-17 / 2026-10-03 | Giant cracked egg + pickaxe in a barn | 1-4 player **co-op**, all crack one giant egg | 17 passes, 69-999 (tools 69-999, x2 Luck 399, VIP 249) |
| Chest Breakers! | 161 | 102K | 2025-11-27 / 2026-10-04 | Avatar + pickaxe on a pink/gold chest | Break chests for coins, hatch pets, worlds | 12 passes, 149-799 |
| Smash the City | 680 | 131.8K | 2026-09-26 / 2026-10-05 03:26 | Meteor hitting skyscrapers | Pick weapon, level a city | 99-999 (Army 99, Dragon 199, No cooldown 799, Map Builder 999) |
| Smash A Bacon | 334 | 775K | 2026-09-12 / 2026-10-03 | Hand flicking an avatar | Food + steal (fenced) | 2x Money 199, 2x Hatch 249 |
| Break Pinata for Brainrots! | **0** | 709.9K | 2025-10-23 / 2026-10-01 | Avatar + Sammy + rainbow pinata | Smash pinatas, grab brainrots, run from Sammy | 2x Damage 99, 2x Cash 249, VIP 299, Admin Panel 4,999 |
| Piñata Smash | **0** | 40.2K | 2026-09-14 / 2026-10-05 03:34 | Bird pinata + hammer, "Halloween Update" | Candy factory + merge hammers + 4 minigames | 20-640 (Double Llamas 640) |
| Container RNG | 328 | 85.4M | 2025-05-14 / 2026-09-21 | Avatar + shipping container | Buy mystery containers, unbox, sell | 49-999 (Divine Luck 999) |
| Smash 1 Billion Piggy Banks | 0 | 2,960 | 2026-08-04 | Hammer smashing a coin piggy | Smash piggies, hammers, offline | - |

**What they do badly (and how we beat it):**
1. **The loot gets sold, not kept** (Smash a Piggy "Sell Loot", Container RNG "sell for profit"). We make every prize a pet or toy that stays on your shelf and earns, and you collect it in the index. That is the studio "rare thing stays" rule from [[Idea Lead]].
2. **Solo only.** None of the 1-player smashers advertise friends. Crack the Egg (979, 2.5 weeks old) is the only co-op smasher, and it grew fast. We add a server **Mega Pinata**: more hitters means faster bursts and better luck.
3. **The pinata games died from bad positioning, not from the word.** Break Pinata for Brainrots was a Sammy-chase brainrot clone (710K visits, now 0). Piñata Smash buried smashing under candy, factories, merging and 4 minigames (0 playing). It also breaks our food fence. Nobody has shipped the plain fantasy: smash it, a rare pet falls out, keep it.
4. **Name collisions:** searching "Smash a Piggy" also shows the *Piggy* horror games (Piggy: First Edition 298-308). Our search for "Smash a Pinata" (8:38 PM PT) found no exact title.
5. **Icons show the avatar, not the prize** (Piggy: avatar + "UPDATE 1"). Ours: a pinata bursting open with one glowing rare pet flying out.
6. **Pass prices:** the market has Starter 9, auto-swing 99, VIP 249-299, and 2x money 149-249 (public pass lists above). dj's Awakening anchors sit in the same band.

## 2. The 5 variants (all "smash a prize container")

### A. Smash a Pinata
- **Core fantasy:** I smash a giant pinata and rare pets rain down.
- **10-s loop:** Hit the pinata until it bursts. The pets that fall go onto your shelf and earn cash.
- **7 / 16:** For a 7-year-old: a birthday party with a bat. For a 16-year-old: loot explosion, a 1-in-a-million drop, and the server Mega Pinata.
- **Money:** Luck swings, Mega Pinata calls, bigger bats, auto swing, VIP (section 4).
- **Back tomorrow / 3 weeks:** Offline shelf cash, a daily Lucky Pinata, Party Sunday, rotating seasonal pinata shapes, and secret pets.
- **Friends:** Server Mega Pinata. More hitters plus friends means bigger luck.
- **Icon:** A rainbow star pinata bursting, with one glowing galaxy pet flying out.
- **Name check (8:38 PM PT):** No exact. Closest: Smash the City 690, Smash a Piggy 376-385 (same loop, solo, sells loot), Smash A Bacon 313, Break Pinata for Brainrots 0, Piñata Smash 3 then 0.
- **Is "pinata" a problem?** Partly. It isn't on the common early-reader sight-word lists. The spelling is Spanish (the ñ is dropped). Still, the sounds are easy (pi-na-ta, three short syllables), and most US kids know the word from parties before they can read it. The meaning "prizes inside" is instant, which a made-up word could not give. The icon does the reading work. Verdict: a small risk, and worth it.
- **Biggest risk:** The format is mid-size right now (Smash a Piggy 380). The big smash games became big by adding steal or brainrot (Break and Steal an Egg 52.5K), which we can't use.

### B. Smash a Star
- **Core fantasy:** I smash falling stars and catch the space pets inside.
- **10-s loop:** A star crashes onto your plot. Smash it, and a space pet pops out and earns.
- **7 / 16:** For a 7-year-old: shiny stars and cute aliens. For a 16-year-old: galaxy and aura look, plus a meteor-shower luck event.
- **Money:** Same model as A, plus a "Meteor Shower" server-luck buy.
- **Back:** Night sky events on a timer, offline cash, star-sign weekly pets.
- **Friends:** Giant Star falls on the server, so everyone smashes it together.
- **Icon:** A cracked gold star with a galaxy cat peeking out.
- **Name check (8:38 PM PT):** No exact. Closest: Smash the City 690, Smash a Piggy 376, Catch a Falling Star 0, STARFALL 38.
- **Biggest risk:** "Star" doesn't say "prizes inside". It reads as a rating or obby star, so the fantasy needs the icon to explain it.

### C. Smash a Chest
- **Core fantasy:** I'm a treasure hunter smashing pirate chests for rare loot.
- **10-s loop:** A chest washes up. Smash it, then put the treasure or pet inside on your plot.
- **7 / 16:** Pirates and treasure work for both ages (Blox Fruits pirate audience).
- **Money:** Same model, with key-type luck boosts.
- **Back:** Tide times bring rare chests, plus a weekly Ghost Ship chest.
- **Friends:** Giant Kraken Chest on the server.
- **Icon:** A gold chest bursting open with gems and a parrot.
- **Name check (8:38 PM PT):** No exact. Closest: Chest Breakers! 161 (break chests + hatch pets, the same loop), Treasure Hunt Simulator 152.
- **Biggest risk:** Chest Breakers is a twin. "Chest" can also mean a body part, and chest-opening reads as loot-box gambling to parents.

### D. Pop a Present
- **Core fantasy:** Every day is holiday morning: I tear open presents and rare toys and pets jump out.
- **10-s loop:** A present drops. Pop it open, and the pet or toy goes on your shelf.
- **7 / 16:** For a 7-year-old: presents. For a 16-year-old: unboxing.
- **Money:** Same model.
- **Back:** Advent-style daily present, Santa's Giant Present weekly.
- **Friends:** Giant Present dropped on the server.
- **Icon:** A red present bursting with a reindeer pet.
- **Name check (8:38 PM PT):** No exact. Closest: Present Delivery [2 Players] 123, Steal a Gift 2. The search also mixes in "Presentation" and prison games.
- **Biggest risk:** Seasonal. It peaks in December and dies in January, inside the 28-day window.

### E. Smash a Cloud
- **Core fantasy:** I bonk clouds and prizes rain down from the sky.
- **10-s loop:** Jump up and smash a cloud. The sky pets that fall go to your plot.
- **7 / 16:** For a 7-year-old: whimsy. For a 16-year-old: weak.
- **Money:** Same model. Storm clouds give better odds.
- **Back:** Weather timers (a great fit for BN weather).
- **Friends:** Giant Storm Cloud on the server.
- **Icon:** A thunder cloud cracking with a rainbow pet falling.
- **Name check (8:38 PM PT):** No exact. Closest: Smash the City 690, Build Among the Clouds 302, Jump Clouds For Brainrots 70.
- **Biggest risk:** Hitting a cloud isn't a fantasy anyone already has, so the click is weak for 16-year-olds.

## Kill list
| Idea | Strongest fail |
|---|---|
| Smash a Piggy | Taken (376-385 playing, 517K visits). |
| Break a Box / Lucky Block | Break a Lucky Block! (589M visits) owns it, and it's brainrot. |
| Smash an Egg / Crack an Egg | Eggs are packed (Steal An Egg 1.28M; Crack The Egg 979; Smash An Egg 8). |
| Break the Ice / Smash the Ice | Exact dead copies ([METEORS] Break the Ice 0, +1 Break the Ice 0). Melt All The Ice! 3,479 owns ice. |
| Smash a Meteor | Twin of Smash a Star with a harder word. Merge a Meteor 14 and Natural Disaster Survival 8,572 own meteors. |
| Smash a Gift | Smashing a gift feels mean. Pop a Present is the kinder version. |
| Smash a Llama | Reads as hurting an animal. |
| Smash a Pot | "Pot" reads as a cooking pot (food fence) or slang. |
| Crack a Capsule | "Capsule" is not 3rd-grade. |
| Smash a Pumpkin | Food fence. Exact exists (7). Seasonal. |
| Pop a Balloon | Exact exists (Pop a Balloon 42, Pop a Balloon RNG 27). |
| Crack a Rock / Geode | Already in the vault. Mining is packed. "Geode" is hard. |
| Open Crates / Container | Container RNG 328 (85M visits), Case Simulator RNG 1,458. Reads as a loot box. |

## 3. Rank + pick
1. **Smash a Pinata.** Clearest "prizes inside" fantasy, and the dead pinata games failed for other reasons.
2. Smash a Star (easiest words, best galaxy look, and it's the backup title for an A/B icon test).
3. Smash a Chest.
4. Pop a Present (save as a December event inside the pick, not a separate game).
5. Smash a Cloud.

**Pick: Smash a Pinata.** Star-shaped pinatas are a real classic pinata shape, so B lives inside A as a rarity tier.
**Confidence: moderate-low.** The smash-for-loot format is alive but mid-size tonight (Smash a Piggy 380, Crack The Egg 979, Break a Brainrot Egg 5,200). The two pinata titles are at 0. Our edge (pets that stay, co-op Mega, a clean icon) is a reasoned bet, not measured.
**Proves it:** Ad CTR at or above BN's 4.5% with the bursting-pinata icon. Mega Pinata sessions where 3+ players hit. Onboarding: "first pet on shelf" at 90%+ of joins, and first rebirth above BN's 23.6% of tutorial finishers. D1 toward the 8.94% median.
**Disproves it:** CTR under about 2% against a "Smash a Star" icon test (then switch the title). Players leaving before the first rebirth at BN-like rates. Mega Pinatas running with 1-2 hitters (the friends hook isn't working).

## 4. Design depth (pick only - shape, not code)

### First 30 seconds (fewest taps; BN lessons)
- Spawn on your own plot with a pinata **already hanging in front of you** and a bat in your hand. No walk, no menu.
- **Walking into the pinata swings automatically** (no tap per hit). On phones a big swing button is optional, never required.
- The first pinata bursts in about 3 hits. The first drop is scripted: a guaranteed cute Uncommon ("Party Pup") with confetti.
- **The prize flies onto your shelf by itself.** There is no carry or place step. BN lost 44% at "Placed Ring" and 53% at "Bought Bird".
- Cash starts ticking at once. The next pinata drops in about 3 s. By 30 s the player has 3 pets and can afford the first upgrade.

### First prices (affordable in minutes)
- First Bat upgrade about 1 minute of cash. Second pinata tier (Star pinata) about 3 minutes. Extra shelf row about 2 minutes. The shop and the "Next Goal" bar only show things that are 1-5 minutes away.
- BN's "Get the Rest" 19 R$ gap-filler stays, offered only when the player taps an item they can almost afford.

### First rebirth without the wall
- Target **6-8 minutes** (BN pace bot: 7.9 min). The Next Goal bar becomes a rebirth progress bar, and the tutorial lights up the Rebirth tile the first time.
- **Pets are kept.** Only cash and bat level reset. Rebirth gives +50% cash and **unlocks a new pinata shape** (Donkey → Star → Unicorn...), so the player sees a new thing, not a loss. A "You keep: all your pets" line goes on the card.
- No pay pop-ups before the first rebirth (Awakening lesson).

### The server Mega Pinata (friends moment)
- Every 15 minutes a Giant Pinata drops into the plaza. A countdown banner shows on every screen, with a portal button. A 3-2-1 drop and a big crowd.
- Its HP scales with the number of players. **Every hitter gets a drop roll. Luck goes up with the number of hitters, and extra for Roblox friends hitting with you.** It bursts into a shower everyone sees.
- Anyone can buy "Mega Pinata Now" for the whole server. The buyer's name shows in rainbow chat (the house rule for gifts) and the buyer gets a bonus roll. One buy, the whole server cheers. This is the social spend.
- Private servers are where friend groups farm Megas.

### Rarity ladder (real odds shown, house rule)
Common 1 in 2 · Uncommon 1 in 5 · Rare 1 in 20 · Epic 1 in 100 · Legendary 1 in 1,000 · Mythic 1 in 10,000 · Secret 1 in 1,000,000.
- Shiny: an extra 1-in-50 roll on top.
- Weather mutations (BN weather system): Confetti Storm gives Rainbow, Night gives Glow, Thunder gives Zap. Each multiplies cash.
- Each pinata shape has its own set. Finishing a set earns a shelf trophy.
- All prizes are pets and toys. **Never candy or food.**

### Money (shape only; dj's Awakening prices as anchors, no revenue guesses)
Cheap repeat buys:
1. **Lucky Swing** (2x luck, 15 min), ~19 R$. Anchor: Lucky Spin 19. Bundles ~79 / ~199, anchored on Lucky Spin 79/199.
2. **Mega Pinata Now** (server-wide), in the ~79 band.
3. **Get the Rest / Instant Burst**, ~19 (BN 19 R$ product). 2x Cash 15-min tile at ~6 (BN).

Passes:
- **Auto Swing** ~149 (anchor: Auto Rebirth 149; market has Hammer Auto Swing 99).
- **VIP** ~199 (anchor; market VIP 249-299).
- **2x Speed / Fast Burst** ~29 (anchor: 2x Speed 29).
- **Starter Pack 19** (anchor; market Starter 9), shown after the first rebirth.

Why people pay more than once: luck and Mega calls are used up, and new shapes, mutations and secrets keep showing up.

### Daily / weekly / 3-week hooks
- **Daily:** Offline shelf cash (8 h cap like BN), with a Claim x3 product. Daily rewards calendar. The daily Lucky Pinata, one guaranteed Rare+ shot. 3 daily quests ("hit 3 Megas").
- **Weekly:** **Party Sunday**, BN's Rainbow Sunday pattern: Megas every 5 min and 2x luck. Not Admin Abuse, which dj removed from Catch a Crab. Plus a new limited pinata shape each week.
- **3 weeks (D8-28):** The secret 1-in-1M pets. Set trophies for each shape. Rebirth tiers unlock shapes up to about rebirth 10. Seasonal shapes every 2 weeks (Ghost pinata in October, Snowman in December; Pop a Present becomes the December Mega). A leaderboard and hourly "Best Drop" statue (the Catch a Crab King statue pattern).

### Reused from Build A Nest
Roll/odds UI, shelf = ring stacks, weather and mutations, rebirth and upgrade shop, index, daily rewards, offline, admin panel (two locks), auto-ban security, tutorial (spotlight + arrow), loading screen + diagonal wipe, funnels.
New work: swing hit detection, the burst/drop shower effect, and the Mega Pinata event server (MessagingService countdown like the BN events).

## Notes
- graphify is broken (uv tool env `graphifyy` missing), so it was skipped as dj asked.
