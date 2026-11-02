> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Smash a Pinata - deep dive (2026-10-04, evening PT)

Idea partner note, NOT a build brief. Parent: [[2026-10-04 Fresh Fantasies Batch 1]]. Owner asked "which is most promising" -> Smash a Pinata, then "yeah go deeper". Engine: Build a Nest. House rules: Design Rules, Robux Prices, Lessons Learned. All numbers below are STARTING GUESSES (Claude's judgment). Pacing must be measured with a bot before trusting them (Lessons Learned 2026-10-04: paper pacing was wrong by 2.5x for Catch a Crab).

## The one design problem
A pinata game dies if it is a clicker. Two pinata games already flopped (Pinata Smash 12 playing, Break Pinata for Brainrots 0). Break and Steal an Egg (52K) works because smashing sits inside base + index + a threat. We have no steal, so the tension must come from: (1) a visible rarity reveal on every burst, (2) timers and choices on the tree (what to hang, when to open), (3) the Server Pinata everyone smashes together.

## Core loop (10 seconds)
Hold to swing the bat at a full pinata -> it cracks and bursts -> prizes fly into your prize wall by themselves and start earning coins -> spend coins on the next pinata for your tree.
Hold-to-swing, never tap-tap-tap (Lesson: every extra tap costs players). Prizes auto-collect and auto-place (Lesson: 59 of 272 rings were placed; if players must open a menu to use what they bought, most never will).

## Systems
- **Pinata tree** (like a Grow a Garden plot): slots hold pinata TYPES you own. A burst pinata refills after its fill time. A type stays forever; you pay when a new rarer type shows up. Start 1 slot, grow to 8 (coins, rebirth, passes).
- **Pinata types (v1 five), starting guesses:**

| Type | Fill time | Prizes / burst | Rarity odds (C/U/R/E/L/M) |
|---|---|---|---|
| Star (given free) | 5 s | 3 | 80 / 17 / 3 / 0 / 0 / 0 |
| Llama | 30 s | 4 | 55 / 33 / 10 / 2 / 0 / 0 |
| Unicorn | 2 min | 5 | 0 / 50 / 35 / 13 / 2 / 0 |
| Dragon | 10 min | 6 | 0 / 0 / 55 / 35 / 9 / 1 |
| Galaxy | 2 h | 8 | 0 / 0 / 0 / 60 / 35 / 5 |
Later: Rocket, Golden (8 h), Rainbow (24 h), and a SECRET Giant Golden Pinata with a true 1-in-N number built with the weight formula from Catch a Crab (Lessons Learned: make a thumbnail number true).
- **Prize wall** (the thing that stays and earns): 6 slots at start, grows. Prizes: Plush (bear, bunny, llama, unicorn), Toys (rocket, kite, yo-yo, car, dino), Party (hat, horn, balloon, pinwheel), Treasure (coin, gem, crown), Pets (tiny followers). NO candy (food fence), no robots, fish, crabs, bees. 5 sets x 8 = 40 prizes in v1, 100 later. Coins/sec by rarity (C 1, U 3, R 10, E 40, L 200, M 1,500). Duplicates add +25% earn to that prize (max x3), so nothing is wasted. A full wall swaps out the weakest automatically (Lesson: a full inventory must never block upgrades) + Equip Best.
- **Variants** (weather mutations, reuse Nest weather): Glitter (sparkles, x1.5), Neon (glows at night, x2), Confetti (twin copy), Rainbow (colour cycle, x5). Each variant gets its own Index page, so collectors want all four (Nest lesson: not a ladder where one is simply better).
- **Server Pinata**: every 15 min a giant pinata drops in the plaza, HP = 180 x players in the server (a 4-player server finishes in about 60 s). Everyone who hit it gets 3 prizes (Rare or better), top 3 hitters get an extra Epic. Friends in the server add +25% each.
- **Smash Together**: stand at a friend's pinata with your bat, both hit it, both get the prizes.
- **Bat**: cosmetic skins + burst effects only. Never sold for power.

## First 60 seconds (Nest funnel lessons applied)
| Time | What happens |
|---|---|
| 0:00 | Spawn in your yard, bat in hand, a full Star pinata hanging. One arrow. |
| 0:05 | Hold to swing. Cracks at 33% and 66%. |
| 0:12 | BURST: confetti, 3 prizes fly to the wall. One is guaranteed Uncommon. Coins start ticking. |
| 0:20 | The shop stall glows: Llama pinata. The first buy auto-hangs itself on the tree (we do the first one FOR them). |
| 0:45 | Smash the Llama. First guaranteed Rare reveal with a fanfare. |
| 1:30 | Unicorn timer pinata hung: the first "come back later" moment, with a visible countdown. |
| ~8-10 min | First Bigger Party (rebirth). The tutorial walks them into it (Lesson: the first rebirth is the biggest wall, 23% finished it until the tutorial guided it). |
Targets, to be measured by bot: Llama <= 45 s, Unicorn <= 4 min, Dragon <= 12 min, first Bigger Party 8-10 min. A price a new player sees must be affordable in minutes.

## Restock shop (the Grow a Garden revenue engine)
A stall with 5 slots that restocks every 5 min. Star is always there; each rarer type rolls in with a lower chance (starting guess: Llama 60%, Unicorn 25%, Dragon 10%, Galaxy 2%). A countdown is visible to everyone. Odds shown in the UI INCLUDING luck boosts (Lesson 2026-10-02: random paid items need exact odds + a PolicyService block for restricted countries).

## Money (house prices: cheap 5-36, charm passes 99/149/199/249, managed pricing OFF)
- Passes: 2x Luck 149, 4x Luck 199 (stacks to 8x), Big Tree +3 slots 149, VIP 249 (+25% coins, gold tag, 2x daily). Auto Smash 99 is OPEN QUESTION: it makes the game idle and may cut playtime.
- Products: Free 2x Coins ad 5, 2x Coins 15 min 6, Daily Deal 15 (the "today's small buy counts double" trick, no extra product), Fill Now 19, Restock Now 19, Get the Rest 19, Claim x3 offline 25, Starter Pack 36 (first 24 h), Server Luck 36, Lucky Stock 36, Throw a Party 99 (calls a Server Pinata now, buyer's name on the banner, everyone shares it).
- Gifts: Surprise Pinata for a friend 49 (a random rare type with a birthday card; odds shown). Gifts reuse the Catch a Crab gift locks.
- Weather (3 min, this server): Glitter 19, Neon Night 29, Confetti Storm 49, Rainbow 99.
- Limited: Fiesta Pack 249 (Saturday-only pinatas that cannot be restocked).
- Rules kept: thank-you card after every purchase, rainbow chat line only for gamepass buys/gifts, no like/favourite rewards, one badge, real odds and timers.

## Come back tomorrow + 3 weeks
- Tomorrow: pinatas keep filling offline, free daily pinata, daily quests, playtime gifts, an experience notification AFTER the first Bigger Party ("Your Dragon pinata is full!", 13+ opted in, 1/day).
- 3 weeks: 100-prize Index with set bonuses, 4 variants per prize, 5 yards through rebirth, Fiesta Saturday (a limited pinata, no admin-abuse event: the owner dropped it in Catch a Crab), seasonal pinatas (Halloween, Winter), a Mythic 1-in-50,000 chase.

## Reuse from Build a Nest
roll podium -> restock stall; ring stack / perch -> tree + wall slots; weather -> variants; rebirth shop -> Bigger Party; index; shop + gift locks; admin; tutorial; loading screen; anti-exploit; funnels.
NEW: smash/burst system (server counts hits with a rate cap), fill timers (profile timestamps), Server Pinata, prize flight + auto-place.

## Vertical slice v1 (to prove the first minute, nothing else)
1 yard; tree 3 slots; Star, Llama, Unicorn, Dragon; 20 prizes; hold-to-swing; auto-place; restock stall; prize wall earning; first-minute tutorial; daily free pinata; offline fill; Index; Robux items with Id 0 in Studio.
Out of v1: Server Pinata, gifts, weather/variants, rebirth, bat skins, passes.
Funnels to log: Joined > Swung > Burst 1 > Prize on wall > Bought pinata 2 > Burst 2 > Rare reveal > Hung timer pinata. Recurring: Smash, Shop, Restock, Fill.

## Why it could still fail (strongest first)
1. No threat. Break and Steal an Egg is fun partly because guards chase you. If the first minute feels like a clicker, playtime lands under 5 min. Watch: avg session, second-burst rate.
2. It may just be "Grow a Garden with a bat". Fix if so: lean harder on the reveal and the Server Pinata.
3. Conversion: Build a Nest sees 1.7% prompt-to-buy. Expect cheap buys and ads to carry spend days.
4. Name: "Smash a Piggy" (381 playing) has the same title shape. Alternatives: "Whack a Pinata" (nothing exact found), "Hit a Pinata". Write it without the tilde, kids type "pinata".
5. A cartoon animal being hit: no pain faces or sounds, confetti poof only.
6. Policy: Lucky Stock, Restock Now and Surprise Pinata are random paid items: odds + PolicyService block from day one.
7. Part budget: a 3-week prize wall plus tree must not exceed the Nest ceiling (~5K parts per plot): use imported meshes if phones lag.

## Questions for the owner
1. Title: Smash a Pinata, Whack a Pinata, or Hit a Pinata?
2. Toys-only prizes (no candy) OK?
3. Auto Smash pass: sell it, or leave it out to protect playtime?
4. Wait for Catch a Crab's numbers first, or run the v1 slice in parallel?

## Owner reactions
- Asked "which one is most promising": Claude said Smash a Pinata (moderate confidence).
- "yeah go deeper": this note.
