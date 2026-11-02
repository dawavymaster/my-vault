> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: system
game: ufo-for-eggs
tags: [game/ufo-for-eggs, system, reference]
updated: 2026-10-21
status: active
sources:
  - UfoConfig.luau (C.ZONES, C.EGGS, C.ANIMALS, C.UPGRADES, C.UFO_TIERS, C.REBIRTH, C.LUCK, C.EVENTS, C.HATCH, C.OFFLINE, C.ACTIVE, C.WHEEL)
  - UfoMath.luau (M.income), UfoServer.luau (F.luck, F.coinMult), UfoPlotServer.luau (P.mult)
  - UfoHelperConfig.luau
  - UFO for Eggs/TUNING.md (sections 7.7, 7.8, 7.9c-e, 7.21, 7.26-7.29, 7.41-7.44)
---
# UFO Economy and Odds

#game/ufo-for-eggs #system #reference

> [!info] Source of truth
> Every number lives in **TUNING** first, then in `UfoConfig.luau`; plug-ins never inline numbers (SKILL.md). This note copies only the **most important tables as of 2026-10-21** (repo HEAD 6994a00). When the two disagree, the code wins - re-check `UfoConfig.luau` before balancing.
> Back to [[UFO for Eggs Hub]] · Related: [[UFO Run State Machine]] · [[UFO Save Schema]] · Randomness Design 2026-10-17

## Currencies and counters

| Thing | Save key | Earned from | Spent on |
|---|---|---|---|
| **Cash** (shown name `C.CashName = "Cash"`) | `Coins` | Active animals every second, offline income, Index rewards, reward kind `IncomeMin` (minutes of your own income), Cash packs | Thrust / Speed stand items, pen steps, Active slots, UFO tiers, Helper upgrades |
| **Thrust** | `Thrust` | Thrust stand buys (+ Index rewards) | sets your **MaxRange** (how far you fly) |
| **Speed** (Flight Speed) | `FlightSpeed` | Speed stand buys | sets your escape speed; also raises walk speed |
| Event tokens | `EventTokens` | while a server event is live: secured run 2, caught 1; need 10, cap 30 (`C.EVENTS.TOKENS`, d17f910) | CLAIM EGG (event egg) |
| Wheel spins | `WheelSpins` | 1 free per day, rewards, Spins products | Spin wheel |
| Grow tokens | `GrowTokens` | a Grow All reward with no growing egg | next placed egg is ready at once |
| Gems | `Gems` | **OFF** (`C.Features.Gems = false`); no Gems anywhere | - |

## Income

Per animal, per second (`M.income`, UfoMath.luau L466-473):

\[ \text{income} = \text{RARITY\_BASE}[r] \times \text{ZONE\_MULT}[z] \times \text{mutation} \times \text{size}^{0.78} \times 0.8 \]

Then the plot multiplies the total of your **Active** animals by `P.mult` (UfoPlotServer.luau L301-306): `F.coinMult` (2x Cash pass x2, VIP x1.5) x Index mutation boost x Cash boosts x Friend Boost (+10 % per friend in server, cap +50 %). Rebirth adds a Cash multiplier of \(1 + 0.5r\) (`C.rebirthCashMult`).

| Rarity | RARITY_BASE | | Zone | ZONE_MULT |
|---|---|---|---|---|
| Common | 1 | | Farm (Pip Pasture) | 1 |
| Uncommon | 3 | | Forest (Mossy Hollow) | 2.5 |
| Rare | 10 | | Desert (Sunny Dunes) | 6 |
| Epic | 40 | | Frozen (Frosty Peaks) | 15 |
| Legendary | 160 | | Dino (Stomp Valley) | 40 |
| Mythic | 700 | | Lagoon (Splashy Lagoon) | 240 |
| Secret | 3000 | | Jungle (Tumble Jungle) | 1400 |
| | | | Candy (Sugarpop Land) | 8500 |
| | | | ZorbMoon (Zorb Moon) | 25000 |

`GLOBAL_INCOME_MULT = 0.8` pays for the extra income from sizes, luck and events (TUNING 7.29). The size exponent `INCOME_SIZE_EXP = 0.78` dampens income only - the shown size number stays real (2f25768).

**Other income rules**
- Only **Active** animals earn. Start 5 Active slots, +2 per Cash buy, costs `{1000, 30000, 600000, 12000000, 250000000}` (`C.ACTIVE`).
- **Offline:** up to 1 day counted at 10 % of income (`C.OFFLINE.CAP = 86400`, `RATE = 0.1`, ignore under 60 s away). The x3 Offline product triples it.
- **Sell value** = income/s x `RELEASE_MULT 30`, at least $1.

## Zones and gates

`MaxRange(Thrust)` is piecewise: `300 + 12 x Thrust^0.95` up to Thrust 10, then log-interpolated so **MaxRange(NeedThrust) equals the zone's Start** exactly (`C.RANGE`). Lane length is 12,750 studs (`C.WORLD.STRIP_END`).

| # | Zone | Need Thrust | Length (studs) | Recommended Flight Speed |
|---|---|---|---|---|
| 1 | Pip Pasture | 0 | 1000 | 10 |
| 2 | Mossy Hollow | 400 | 1000 | 10 |
| 3 | Sunny Dunes | 4,800 | 1250 | 50 |
| 4 | Frosty Peaks | 30,000 | 1250 | 110 |
| 5 | Stomp Valley | 220,000 | 1500 | 200 |
| 6 | Splashy Lagoon | 770,000 | 1500 | 800 |
| 7 | Tumble Jungle | 2.7M | 1500 | 3,200 |
| 8 | Sugarpop Land | 9.4M | 1750 | 13,000 |
| 9 | Zorb Moon | 33M | 2000 | 52,000 |

Lengths are the layout override `C.ZONE_LENGTHS` (UfoConfig.luau L425). Zone 9 was added 2026-10-19 (TUNING 7.43, `ZONE9_BRIEF.md`).

## Upgrades (Cash prices)

> [!note] Buy-only stands
> Since 2026-10-18 there is no timed training. Each stand buy pays `BUY_SECONDS 5 / TICK 0.5 = 10` ticks of `Gains[new level + 1]` at once, times the UFO tier mult (TUNING 7.9d). Thrust items can be bought in **any order**; Speed items **in order only** (359a4ec).

**Thrust stand** (`C.UPGRADES.ThrustTraining`, Max 18, 32206de):

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Cost $ | 15 | 90 | 500 | 3K | 22K | 800K | 15M | 110M | 800M | 9B |
| Unlocks | | | Forest | 1st rebirth | Desert | Frozen | Dino | Lagoon | Jungle | Candy |

Steps 11-18 cost 80B .. 2.5Qa and feed the rebirth chain (full ladder in TUNING 7.9c/7.9d).

**Speed stand** (`C.UPGRADES.FlightTraining`, Max 8): costs `$80, 3.5K, 150K, 4M, 100M, 3B, 80B, 2T`. L1 dropped from $250 to **$80** on 2026-10-20 because run 2 at Speed 0 is a guaranteed catch on Farm (28e5400, TUNING 7.9e).

**Pen** (`C.UPGRADES.PenCapacity`, 3 steps, filled rectangles since 0d0952e):

| Step | 0 (start) | 1 | 2 | 3 (max) |
|---|---|---|---|---|
| Cost $ | - | 2,500 | 300,000 | 35,000,000 |
| Pen cells | 1 | 3 | 6 | 9 |
| Egg / animal slots | 6 | 9 | 12 | 14 |

**UFO tiers** (`C.UFO_TIERS`, bought with Cash, multiply Thrust and Speed gains; each owned UFO also +5 % walk speed):

| Tier | Alien Saucer | Zippy Disc | Star Cruiser | Comet Clipper | Galaxy Glider | Nova Mothership |
|---|---|---|---|---|---|---|
| Mult | x1 | x1.5 | x2 | x3 | x4 | x6 |
| Cost $ | owned | 2,500 | 40,000 | 600,000 | 8M | 120M |

**Helper UFO** (`UfoHelperConfig.luau`): brings an egg from your best zone every 600 s at level 0, x0.85 / x0.7 / x0.6 per level, floor 300 s; levels cost $1,500 / $6,000 / $20,000. Faster Helper pass halves the interval. Up to 6 offline trips per join.

## Egg odds by zone

`C.EGGS.Odds` (UfoConfig.luau L627-641), percent per zone, each row sums to 100. Farm and Forest were re-ordered on 2026-10-20 so **a rarer tier is never more likely than a commoner one** (6994a00, new Lune suite `oddsorder`, TUNING 7.7b).

| Zone | Common | Uncommon | Rare | Epic | Legendary | Mythic | Secret |
|---|---|---|---|---|---|---|---|
| Farm | 68.2 | 22 | 7 | 1 | 0.7 | 0.6 | 0.5 |
| Forest | 43.7 | 33 | 16 | 5 | 1.2 | 0.6 | 0.5 |
| Desert | 17.6 | 38 | 28 | 12 | 3.4 | 0.6 | 0.4 |
| Frozen | 0 | 24.7 | 38 | 25 | 10 | 2.0 | 0.3 |
| Dino | 0 | 0 | 29 | 40 | 22 | 8 | 1 |
| Lagoon | 0 | 0 | 25 | 40 | 24 | 9.5 | 1.5 |
| Jungle | 0 | 0 | 21 | 40 | 26 | 11 | 2 |
| Candy | 0 | 0 | 17.5 | 40 | 28 | 11.5 | 3 |
| ZorbMoon | 0 | 0 | 0 | 50 | 32 | 13.5 | 4.5 |

The Farm Mythic is the **Alien Egg** (hatches Zorblet). The first egg is always a Common Normal Wobblechick (`C.EGGS.FirstEgg`); the tutorial gift egg is a Farm Uncommon Mystery egg.

### Mutations

| Mutation | Weight | Income mult | Notes |
|---|---|---|---|
| Normal | 90 | x1 | |
| Diamond | 5 | x1.5 | |
| Golden | 4.2 | x2 | Gold Rush event x4 weight |
| Rainbow | 0.8 | x5 | |
| Toxic | 0 | x3 | event only (Toxic Fog, 3 %) |
| Ruby | 0 | x4 | event only (Ruby Night, 2 %) |
| Cosmic | 0 | x6 | event only (Meteor Shower, 1.5 %) |

### Size tiers

A tier is picked by weight, then a log-uniform `SizeX` inside it. Luck never changes size; only events and the Lucky Zone scale the Big tiers. Pity: 40 eggs in a row below Huge makes the next one at least Huge.

| Tier | Weight | SizeX range |
|---|---|---|
| Small | 20 | 0.50 - 0.95 |
| Normal | 61.6 | 0.95 - 1.15 |
| Large | 12 | 1.15 - 1.60 |
| Huge | 3.2 | 1.60 - 3.0 |
| GIANT | 0.65 | 3 - 10 |
| MEGA | 2.4 | 5 - 12 |
| TITAN | 0.13 | 10 - 30 |
| COLOSSAL | 0.02 | 30 - 100 |

### Hatch timers

`C.HATCH.SECONDS` by egg rarity: Common 15 s, Uncommon 45 s, Rare 90 s, Epic 5 min, Legendary 15 min, Mythic 30 min, Secret 60 min. The very first egg takes 3 s, the tutorial egg 10 s. Ready eggs hatch by themselves (0af20c2).

## Luck

> [!tip] What luck does
> Luck multiplies the weight of every rarity **rarer than the zone's most common one** (`UfoSim.rollEgg`), hard-clamped at x100 (`C.LUCK.MAX`). It never touches size, guardians, the meter or prices. The server rolls everything with `F.rng`; the first 3 launches skip all randomness (`C.RANDOM.OFF_FIRST_LAUNCHES = 3`).

Sources that stack (`F.luck` in UfoServer.luau L642-647, plus Run's `R.luckOf`, CONTRACT.md):

| Source | Effect |
|---|---|
| 2x Luck pass | x2 |
| Server Luck product (15 min, whole server) | x2 |
| x2 Luck 15 min boost | x2 |
| Depth inside the zone | x1.0 at the zone start to x1.5 at its end (`DEPTH_MAX 0.5`) |
| Luck rings on the launch path | 18 % chance each, up to 2, x1.25 each |
| Meteor Shower event | x2 (+ Cosmic mutation, Big sizes x2) |
| Daily Lucky Zone (one of your unlocked zones) | x1.5 luck, x1.5 size |
| Golden Guardian escaped | one re-roll at luck x3, at least Golden |
| Mystery eggs | x2 luck, min Uncommon |

The Shop shows the **boosted odds** next to every paid random item (V90_01_shop_odds screenshot), as required for paid random items.

## Rebirth ("Warp")

`C.REBIRTH` (UfoConfig.luau L1172): gate zone **Forest**, need Thrust \(\ge 3.4 \times 400 \times 2^{r}\) (so 1,360 for the first, doubling each time), max 25, cooldown 2 s.

- **Reward:** Cash income x(1 + 0.5r), Thrust gain x(1 + 0.25r).
- **Resets:** Cash, Thrust, Speed, Thrust + Speed stand levels.
- **Keeps:** animals, pen, Active slots, Index, UFO tiers, skins, eggs, best distance.
- Pacing sim: first rebirth about 7-8 min for a "good" bot (019f41d); rebirth 25 at about 15 h after the +4 Thrust levels (32206de).
- Skip Rebirth I-VI (R$129-3999) are banded by rebirths already done.

## Events and wheel

**Server events** (`C.EVENTS`): every 20 min, live 6 min, first after 8 min, never the same twice in a row. All servers agree (hourly-seeded, 5731448).

| Event | Weight | Mods |
|---|---|---|
| Meteor Shower | 25 | Luck x2, Cosmic 1.5 %, Big sizes x2 |
| Gold Rush | 25 | Golden mutation weight x4 |
| Toxic Fog | 20 | Toxic 3 % |
| Ruby Night | 15 | Ruby 2 % |
| 2x Hatch | 15 | hatch speed x2 |

**Spin wheel** (`C.WHEEL`, 1 free spin per day, bank up to 5): 5 min Cash 26 %, 15 min Cash 18 %, x2 Thrust 12 %, Mystery Egg 12 %, x2 Cash 12 %, 30 min Cash 10 %, +2 Spins 8 %, Star Spin Saucer skin 2 %.

## See also
TUNING · TAE Core Loop Balance 2026-10-19 · TAE Luck and Eggs 2026-10-19 · TAE Egg Size Study 2026-10-19 · Metrics and Pacing Report 2026-10-17 · Randomness Design 2026-10-17 · Product IDs · [[Swoozy Glossary]] · [[Owner Rulings Index]]
