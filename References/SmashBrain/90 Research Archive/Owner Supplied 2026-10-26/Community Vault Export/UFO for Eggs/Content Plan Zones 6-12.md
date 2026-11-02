> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: spec
phase: 2-content-depth
status: draft (design only - nothing built)
updated: 2026-10-16
tags: [ufo-for-eggs, content, zones, guardians, animals, eggs, tuning]
---
# Content Plan - Zones 6-12 (build-ready spec)
Author: content designer agent, 2026-10-16. Inputs: [[references/Full-Game-Progression]] (SAE 12 zones, TAE 13), [[references/Throw-an-Egg-Map]] (lane look + rhythm), [[references/Owner-Animal-Models]] (owner blocky style, 9 guards), [[TUNING]] (7.1b gates, 7.9c ladder, 7.10 pacing), `UfoConfig.luau` (ZONES / GUARDIANS / EGGS / ANIMALS sections), MTH Ball Knowledge.
**Rule:** copy the reference SHAPE (12 zones, ~x4 gates, Secret per zone, size grows per zone), never their names/assets/numbers. All numbers below are **ASSUMED** starting values: `economy_sim` + `zone_guardian_sim` decide, then copy into TUNING first, UfoConfig second.
Zones 1-5 are unchanged (Pip Pasture, Mossy Hollow, Sunny Dunes, Frosty Peaks, Stomp Valley).

---
## 0. Overview (the 7 new zones)
| # | Id | Name | Emoji | Theme | Start-End (studs) | NeedThrust | RecFlight | Guardian (flying) | Owner guard it copies |
|---|---|---|---|---|---|---:|---:|---|---|
| 6 | Lagoon | Splashy Lagoon | 🤯 | tropical lake, palms, lily pads | 6,000-7,500 | 770K | 800 | Splashneck (giant swan) | Swan |
| 7 | Jungle | Tumble Jungle | 😤 | vines, temple ruins, big leaves | 7,500-9,000 | 2.7M | 3,200 | Tigerfly (tiger with leaf-butterfly wings) | Tiger |
| 8 | Candy | Sugarpop Land | 🤪 | sweets, frosting, chocolate river | 9,000-10,750 | 9.4M | 13,000 | Lollibat (candy bat) | (original) |
| 9 | Volcano | Ember Mountain | 🥵 | charcoal rock, magma, embers | 10,750-12,500 | 33M | 51,000 | Blazeberus (3-headed winged fire hound) | Cerberus |
| 10 | Abyss | Bubble Deep | 😰 | deep sea: kelp, coral, glow | 12,500-14,500 | 115M | 205,000 | Bubblebelly (flying sperm whale) | Sperm Whale |
| 11 | Sakura | Blossom Heights | 😳 | blossom trees, lanterns, bamboo | 14,500-16,500 | 400M | 820,000 | Zippetal (giant petal dragonfly) | (original; Swan neck/crane feel avoided) |
| 12 | Cosmic | Stardust Galaxy | 🤩 | space: planets, crystals, stars | 16,500-19,000 | 1.4B | 3,300,000 | King Nebulon (crowned cosmic giant) | Cosmic giant |
Order logic: after brown/lava Stomp Valley comes a bright water zone (contrast), then green, then pink candy (kid peak), then dark lava (danger), deep blue, soft pink, black-purple finale. No two lava borders in a row (Dino lava -> Lagoon water).

## 1. Curves + formulas (n = zone number, n >= 5; zone 5 = Stomp Valley anchors)
| Curve | Formula | Values n = 6..12 |
|---|---|---|
| **Zone gate** (`NeedThrust`, "Need N Thrust" sign) | `220,000 x 3.5^(n-5)`, rounded to 2 sig. figs | 770K, 2.7M, 9.4M, 33M, 115M, 400M, 1.4B |
| **Pacing target** (cumulative play to first egg in zone n, F2P greedy sim bot) | `T(n) = 2 h x 1.39^(n-5)` (each zone ~x1.39 longer) | 2.8, 3.9, 5.4, 7.5, 10.4, 14.4, **20 h** |
| **Recommended Flight Speed** (`RecFlight`) | `200 x 4^(n-5)`, rounded | 800, 3.2K, 13K, 51K, 205K, 820K, 3.3M |
| **Real flight speed at RecFlight** (`VRec`, studs/s) | piecewise anchors (see 1.1), ~+12 % -> +6 % per zone | 540, 610, 680, 745, 805, 860, 910 |
| **Guardian Pursuit** | `0.89 x VRec(n)` (same ratio as zones 3-5: 0.88-0.89) | 480, 543, 605, 663, 716, 765, 810 |
| **Animal income** (`ZONE_MULT`) | `40 x 6^(n-5)`, rounded | 240, 1,400, 8,500, 50K, 300K, 1.8M, 11M |
| **Index Thrust reward mult** (NEW `C.INDEX.THRUST_ZONE`) | `40 x 3.5^(n-5)` (follows the gates, NOT ZONE_MULT) | 140, 490, 1,700, 6,000, 21,000, 74,000, 260,000 |
| **Zone length** | 1,500 / 1,500 / 1,750 / 1,750 / 2,000 / 2,000 / 2,500 (250-stud sections) | strip end 19,000 |
Real players are expected ~1.2-1.4x slower than the greedy bot -> zone 12 lands at ~20-28 h real play; first egg of zone 12 at 15-25 h is the sim acceptance window.

### 1.1 Needed code changes (config / math agent - not content)
1. **Flight curve must get anchors + a cap** (TUNING 7.9c already warns "cap needed before zones 6+"). `MaxFlightSpeed(fs)` = today's `90 + 12 fs^0.65` up to fs 200 (466 studs/s, Stomp Valley), then log-interpolated through anchors `(RecFlight(n) -> VRec(n))` exactly like `C.RANGE.ANCHORS`; past zone 12 the last slope continues; hard clamp `FLIGHT.MAX_SPEED = 1,000`. Without this, FS 3.3M = 90 + 12 x 17,000 = ~200K studs/s.
2. **Index Thrust must not scale with ZONE_MULT.** Today `C.indexReward` gives Thrust x ZONE_MULT: a zone 7 Secret would give 1,500 x 1,400 = 2.1M Thrust = the whole Jungle -> Candy gap, and a zone 12 Secret 16.5B (12x the last gate). Use `C.INDEX.THRUST_ZONE[zone]` (zones 1-5 keep 1 / 2.5 / 6 / 15 / 40). Check: largest late Index Thrust = ~9-10 % of the next gate gap.
3. **Launch for 19,000-stud flights:** `LAUNCH.DURATION_MAX 14 -> 18`, `MAX_CRUISE_SPEED 1,100 -> 1,500` (d 19,000: 18 s, average 1,056, peak 1,407 studs/s < cap). Quick launch -> 11.7 s.
4. **Zone bar colour** moves from the hard-coded `ZONE_COL` in `UfoRun.luau` into `ZONE_DEFS.Bar` (values in section 2).
5. **Guardian catch point:** late guardians are 30-70 studs; catch distance must be measured from a `CatchPoint` (mouth / front) attachment, not the model centre, with `CatchRadius` 13 (fair, matches Stomp Valley). Collider stays small; the model is visual.
6. `PET_LOOK.KG_ZONE`, `EGGS.Odds`, `ANIMALS.ZONE_MULT`, `C.SLICE.Zones`, `C.ZONE_LENGTHS`, `StripBuiltTo 19000`: append rows (section 7 block).

### 1.2 Upgrade ladders that the curves need (sim-checked by hand, sim must confirm)
Thrust needed per 0.5 s tick (training ~50 % of play time) = gap / (window s). Example zone 12: (1.4B - 400M) / 20,160 ticks = ~50K -> TT11 6,200 x tier 8 (x10) = 62K. OK.
| Zone window | Needed Thrust/tick | Bot's kit (gain x UFO tier) | Cash the window earns (est.) | Bought in window |
|---|---:|---|---:|---|
| 5 -> 6 | 210 | TT5 48 x tier 5 (x4) = 192 | ~360M | TT5 $50M, Tier 5 $8M |
| 6 -> 7 | 590 | TT6 110 x tier 6 (x6) = 660 | ~3.4B | TT6 $1.5B, Tier 6 $120M |
| 7 -> 8 | 1,460 | TT7 250 x 6 = 1,500 | ~33B | TT7 **$25B** (was $45B) |
| 8 -> 9 | 3,600 | TT8 560 x tier 7 (x8) = 4,480 | ~305B | TT8 **$200B** (was $1.3T), Tier 7 $80B |
| 9 -> 10 | 9,500 | TT9 1,250 x 8 = 10,000 | ~2.9T | TT9 **$2T** (was $40T) |
| 10 -> 11 | 24,000 | TT10 2,800 x tier 8 (x10) = 28,000 | ~27T | TT10 **$18T** (was $1.2Qa), Tier 8 $6T |
| 11 -> 12 | 59,000 | TT11 6,200 x 10 = 62,000 | ~254T | TT11 **$180T** (NEW) |
| after 12 | - | TT12 13,500, Tier 9 x12 | - | TT12 $1.6Qa, Tier 9 $100T (long goal / rebirth) |
Flight: FT ladder unchanged; RecFlight gaps take ~1 min (zone 6) -> ~34 min (zone 12) of flight training, so Flight stays a real second stat (~10 % of training time late). All prices stay < 9e15 (`CASH_SOFT_CAP` = double precision limit) - **never add a level above $9Qa**.

---
## 2. Zones - look + map (Throw an Egg lane: red inner walls #E06A5E unchanged, zone-coloured shoulders + 2 terraces, 250-stud floor sections alternating base / base x0.94, 6-deep stream at inner section borders, 12-deep border at the REAL zone start, no floor text, no gate arch; Studs MaterialVariant on every part, no Lighting changes)
Colours = base values for the owner's lighting (Saturation +0.7, cyan ambient): slightly muted on purpose; warm the whites/greys. Check each with a Studio capture and nudge +-10 %.
| Zone | Floor | Wall-top shoulder | Border into the zone | Props along the edges (1 per 18-25 studs each side, +1 mid every ~60) | Landmark (1 per ~1,000 studs, on a wall top) | Bar colour |
|---|---|---|---|---|---|---|
| 6 Splashy Lagoon | seafoam #9BD9B0 | sand #F3DFA2 | **recessed pool** #4F9FD8, curb #F7EED2 (first pool border = "new world" feel) | palms (trunk #A86F45 4 stacked blocks, 4 leaf slabs #5FBF4A), lily pads #6CC04A + pink flower #FF9EC4, wooden dock stubs #B07A4A, beach balls (red/white/blue) | red/white striped lighthouse #E0453A / #F8F8F8, 40 tall, neon lamp top | #3FC7C9 |
| 7 Tumble Jungle | jungle teal #2F8F6B | leafy green #4CB34A | cyan river #6CBAD2 with 3 stepping stones #8E9A8A | big-leaf plants (#3FAE3F / #2E8B3A slabs), vine-wrapped stone blocks #8E9A8A, banana trees (yellow #FFE14A bunches), orange flowers #FF8A3D | stepped stone temple with a tiger-face block carving (orange #FF8833 + black stripes) | #2FA36B |
| 8 Sugarpop Land | candy pink #F7A8D2 | frosting white #FFF1F7 with 1-stud drip blocks over the inner edge | **chocolate river** #7A4A2E, wafer curb #F5D29A | lollipops (stick + swirl disc #E0302E/#FFFFFF), cupcakes (wrapper #F5D29A, frosting #FF9EC4, cherry), candy canes, gumdrops (#7ED957 / #FFE14A / #6FD3FF) | giant 3-tier cupcake + gingerbread house #C98A55 with white icing trim | #FF7FC0 |
| 9 Ember Mountain | charcoal plum #4A3F45 | dark rock #2E2A2E | **lava band** #F06A2A (more red than Dino's #E8B060) + 3 thin Neon crack lines #FFB13D | stepped black rocks #2A2238, obsidian spikes, dead trees #3B3030, small Neon ember crystals #FFB13D (<= 30 Neon parts/zone) | erupting volcano cone with a lava-fall (Neon strip) and a 3-headed hound statue on the rim | #E8502A |
| 10 Bubble Deep | deep blue #355C9E | navy #23366E | **trench pool** #1E2C5A, glowing curb #5FE0E6 (Neon 0.2 strip) | kelp stacks #3FA36B, coral blocks (#FF7FA8 / #FF9A3D / #9A6BD8), bubble columns (3-5 white balls, 0.5 transparent, CanCollide off), treasure chests | sunken pirate ship hull on a wall top + giant clam with a pearl (Neon #E7F3FF) | #3A6FD8 |
| 11 Blossom Heights | soft lime #B9DE7E | blossom pink #F6B5CF | stream #7FC9E8 with a red arched footbridge prop (not walkable, decor) | blossom trees (trunk #5A3A30, 3-tier canopy #F7A8C8 / #FFD1E0), bamboo clumps #8CC63F, red paper lanterns #E0453A, stone lanterns #A8A8A0, falling-petal emitter 1 per landmark only | 5-tier red pagoda #C8423A with dark roofs #3A2E2E | #F58FB8 |
| 12 Stardust Galaxy | deep space #2A2347 + small Neon star dots #E7E7EC (0.6 squares, <= 40) | night purple #1B1636 | **star river** violet #8F6BFF, curb #E7E7EC | floating rock islands #6A5A9A (on wall tops, no float over lane), ringed planets (ball + flat ring), Neon crystals #5FE0E6, mini satellites, moon craters | giant ringed planet + King Nebulon throne arch at the strip end (the "end of the road" goal) | #7A5CFF |
Map budget: **<= 550 parts per new zone** (props <= 12 parts each, landmark <= 60), total strip ~6,300 parts. `roblox-map-checker` after each zone. Run with StreamingEnabled; if the place is over ~8K parts in the strip, drop prop density 30 % from zone 9 on.

---
## 3. Guardians 6-12 (all fly, owner blocky style: chunky cube parts, 2-4 flat colours, black block eyes high on the head, separate red mouth + white teeth, Studs on everything except Neon glow; rig = invisible Root + Motor6D, wrapper like the owner's Guard: Humanoid + HRP + Collider + `Head` with "!" AlertGui)
State machine unchanged (Chasing -> Telegraph -> Lunging -> Chasing). Only numbers, look and telegraph VFX change. Fairness floors: **Telegraph >= 0.6 s, CatchRadius 13 from CatchPoint, EarliestCatch 4 s, LungeMult <= 1.6, Grace >= 1.0 s.**
| Zone | Name | Look (colours) | Visual size (studs) | Parts | Pursuit | Turn | StartGap | Grace | Lunge kind | LungeMult | Telegraph | Cooldown | Telegraph you see / hear |
|---|---|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|---|
| 6 Lagoon | **Splashneck** | giant swan: warm white #F8F8F8 body (not #CACBD1 - goes blue), tall stepped neck column, orange beak #D5733D, black eye bars, red open mouth, blue Neon water drips #4FB3D9 off the wings | 30 long, wingspan 36 | 45 | 480 | 145 | 165 | 1.3 | TidalSwoop | 1.55 | 0.70 | 5.25 | wings fold back + a water splash ring around it, "honk-splash" |
| 7 Jungle | **Tigerfly** | tiger: orange #FF8833 body, black #111111 stripe slabs, white muzzle, red mouth, short legs tucked; big leaf-butterfly wings #6FD84A with yellow #FFE14A spots | 34 long, wingspan 44 | 60 | 543 | 150 | 160 | 1.3 | PounceDive | 1.57 | 0.70 | 5.0 | crouches mid-air, tail wiggles, eyes flash yellow, growl |
| 8 Candy | **Lollibat** | round pink bat #FF9EC4, lollipop-swirl wings (#E0302E/#FFFFFF), mint ears #8FF0D0, candy fangs | 24 body, wingspan 40 | 45 | 605 | 155 | 160 | 1.2 | SugarSpin | 1.58 | 0.65 | 4.75 | spins in place (swirl ring of sprinkles), rising squeak |
| 9 Volcano | **Blazeberus** | 3-headed hound with bat wings: charcoal #3B3636, belly #847B73, paws #1B2A35, Neon fire crowns (#FFFF00 / #FF4D2A, <= 20 Neon parts), lava-crack wing membranes | 42 long, wingspan 50 | 80 | 663 | 160 | 155 | 1.2 | FlameDash | 1.60 | 0.65 | 4.5 | the 3 heads light up one by one (3 beats inside the telegraph), triple roar |
| 10 Abyss | **Bubblebelly** | flying sperm whale: giant box head ~40 % of length, warm grey #8F96A8, white jaw + teeth, red mouth #970000, black slit eyes, flapping side fins, bubble trail | 60 long | 40 | 716 | 165 | 155 | 1.1 | GulpLunge | 1.60 | 0.60 | 4.5 | mouth opens wide + bubble ring burst, deep whale call |
| 11 Sakura | **Zippetal** | giant dragonfly: lime body #8CC63F segments, 4 big petal-pink wings #F7A8C8 (0.3 transparent), huge round black eyes, red mouth | 45 wingspan, 36 long | 50 | 765 | 170 | 150 | 1.1 | PetalDash | 1.60 | 0.60 | 4.25 | wings blur + petal burst + hover still, buzz rises |
| 12 Cosmic | **King Nebulon** | crowned cosmic giant (owner style): navy #1B2A35 body, Neon grey aura shell #9FA1AC (0.5 transparent), white Neon eyes, gold block crown #F2C14E, comet tail of star blocks | 70 tall | 75 | 810 | 175 | 150 | 1.0 | StarSlam | 1.60 | 0.60 | 4.0 | raises both arms, crown flashes white, screen dims 10 %, cosmic boom |
Escalation = shorter cooldown (5.25 -> 4.0 s = more lunges per escape), shorter telegraph (0.7 -> 0.6 floor), faster turn, lunge creeps to the 1.6 cap; Pursuit / VRec ratio stays 0.89 (never unescapable at RecFlight). Escape at RecFlight from the zone start: 11 s (zone 6) -> 18-21 s (zone 12). `zone_guardian_sim` must pass: Good bot 100 %, Average >= 95 % at RecFlight, Average at the previous zone's RecFlight <= 10 %; include the soft walls (corridor 160 wide at 900 studs/s is tight - dodge = small sideways offset, not a turn).
Owner-guard size ladder (copied): zone 6 ~6x avatar -> zone 12 ~14x avatar (owner T-Rex 77 long = our biggest is 70).

---
## 4. Animals 6-12 (7 each, 49 new; owner style: big head ~1/3 of height, short legs 30-40 %, boxy body, 2-4 flat colours, two black block eyes, CLOSED cute mouth; Studs on all parts except Neon glow)
Rarity layout: zones 6-9 = Rare x2, Epic x2, Legendary, Mythic, Secret; zones 10-12 = Epic x2, Legendary x2, Mythic x2, Secret. Weight = share within the same rarity (55 / 45). Income/s = RARITY_BASE (Common 1, Unc 3, Rare 10, Epic 40, Leg 160, Myth 700, Secret 3,000) x ZONE_MULT x mutation x size.
**Part budget per animal** (6 plots x 12 Active = 72 animals on screen): Rare/Epic <= 30, Legendary/Mythic <= 40, Secret <= 55, Neon <= 6 per animal. Height grows per zone: zone 6 ~5.5 studs -> zone 12 ~9 studs (Secret +20 %). ★ = the zone's "I want that" showcase animal.
| Zone | Id | Name | Rarity | W | Base income/s | Look notes (colours) |
|---|---|---|---|---:|---:|---|
| 6 | BobberFrog | Bobber Frog | Rare | 55 | 2,400 | lime frog #7ED957 sitting on a lily pad, orange belly #F8BA64 |
| 6 | SnorkelOtter | Snorkel Otter | Rare | 45 | 2,400 | brown otter #8B5A3C, cream face #F2E3C6, blue snorkel mask #4FB3D9 |
| 6 | PufflePuffer | Puffle Puffer | Epic | 55 | 9,600 | round yellow pufferfish #FFD84A, orange spike blocks #FF8833, tiny fins |
| 6 | Flamingle | Flamingle | Epic | 45 | 9,600 | pink flamingo #FF8FB8 on one short leg, black-tipped beak |
| 6 | Swanlet | Swanlet | Legendary | 100 | 38,400 | baby swan (owner Swan) warm white, orange beak #D5733D, tiny gold crown |
| 6 | CoralTurtle | Coral Turtle | Mythic | 100 | 168,000 | sea turtle #5FBF8A whose shell is a coral reef (pink / orange / purple blocks) |
| 6 | PearlNarwhal ★ | Pearl Narwhal | Secret | 100 | 720,000 | lilac-white narwhal #E8E0F8, glowing pearl horn (Neon #E7F3FF), pearl dots |
| 7 | BongoMonkey | Bongo Monkey | Rare | 55 | 14,000 | brown monkey #8B5A3C, tan face #E8C08A, hugging a banana #FFE14A |
| 7 | CurlyChameleon | Curly Chameleon | Rare | 45 | 14,000 | green #6FD84A, curled tail, pink tongue tip out |
| 7 | TucaToucan | Tuca Toucan | Epic | 55 | 56,000 | black body #1B1B1F, white chest, giant orange-yellow beak #FF9A2A / #FFE14A |
| 7 | SnoozySloth | Snoozy Sloth | Epic | 45 | 56,000 | grey-brown #9A8573 sloth hugging a mini branch, sleepy eye bars |
| 7 | StripeyCub | Stripey Cub | Legendary | 100 | 224,000 | tiger cub (owner Tiger) orange #FF8833, black stripe slabs, white muzzle |
| 7 | ShadowPanther | Shadow Panther | Mythic | 100 | 980,000 | black panther #22222A, Neon green eyes #7CFF6A, jade leaf collar |
| 7 | JadeclawTiger ★ | Jadeclaw Tiger | Secret | 100 | 4.2M | glowing jade tiger #3FD89A with gold stripes #F2C14E, Neon eye + claw tips |
| 8 | GumdropBear | Gumdrop Bear | Rare | 55 | 85,000 | red gummy bear #FF4D5E, lighter belly #FF8A94 |
| 8 | MallowBunny | Mallow Bunny | Rare | 45 | 85,000 | puffy white-pink bunny #FFE8F0, pink ears #FF9EC4 |
| 8 | Lollipup | Lollipup | Epic | 55 | 340,000 | mint puppy #8FF0D0 with lollipop-swirl ears (pink / white) |
| 8 | CocoaCow | Cocoa Cow | Epic | 45 | 340,000 | chocolate cow #7A4A2E, cream spots #F5E6CC, cherry on its head #E0302E |
| 8 | CupcakeKitty | Cupcake Kitty | Legendary | 100 | 1.36M | cat sitting in a cupcake wrapper #F5D29A, pink frosting hat, sprinkles |
| 8 | Fluffcorn ★ | Fluffcorn | Mythic | 100 | 5.95M | cotton-candy unicorn (pink #FFB3D9 / sky #A8DCFF fluff blocks), candy-cane horn |
| 8 | SundaeSupreme | Sundae Supreme | Secret | 100 | 25.5M | bear made of a rainbow sundae, waffle-cone legs, glowing cherry (Neon) |
| 9 | MagmaMole | Magma Mole | Rare | 55 | 500,000 | dark grey mole #4A4040 with glowing orange cracks, pink nose |
| 9 | EmberNewt | Ember Newt | Rare | 45 | 500,000 | red-orange newt #FF5A2A with yellow spots #FFD84A |
| 9 | CinderHog | Cinder Hog | Epic | 55 | 2M | charcoal piglet-boar #3B3636, ember tusks (Neon #FFB13D) |
| 9 | BlazeFox | Blaze Fox | Epic | 45 | 2M | orange-red fox #FF6A2A, Neon flame tail tip |
| 9 | PyroPup | Pyro Pup | Legendary | 100 | 8M | charcoal puppy (mini owner Cerberus, ONE head) with a Neon flame crown |
| 9 | PhoenixChick | Phoenix Chick | Mythic | 100 | 35M | round fire chick #FF8A2A, Neon wing tips + tail feathers #FFFF00 |
| 9 | Lavaberus ★ | Lavaberus | Secret | 100 | 150M | 3-headed hound (owner Cerberus) charcoal + lava cracks, 3 Neon flame crowns |
| 10 | GlowSquid | Glow Squid | Epic | 55 | 12M | small purple squid #9A6BD8, Neon tentacle tips #5FE0E6 |
| 10 | BubbleCrab | Bubble Crab | Epic | 45 | 12M | red crab #E0453A blowing 3 white bubble balls |
| 10 | LanternAngler | Lantern Angler | Legendary | 55 | 48M | navy anglerfish #1B2A55, Neon yellow lamp #FFE14A, closed grin |
| 10 | HammerPal | Hammer Pal | Legendary | 45 | 48M | grey-blue hammerhead pup #7F95B8, white belly, friendly smile |
| 10 | Whalebud ★ | Whalebud | Mythic | 55 | 210M | baby sperm whale (owner whale): huge box head 40 % of length, warm grey #8F96A8, white jaw |
| 10 | AbyssManta | Abyss Manta | Mythic | 45 | 210M | navy manta #23366E, Neon cyan spots #5FE0E6 |
| 10 | CrownKraken | Crown Kraken | Secret | 100 | 900M | purple kraken #7A3FB8, gold crown, Neon suckers |
| 11 | PetalPanda | Petal Panda | Epic | 55 | 72M | panda (white / black) with a pink blossom on one ear |
| 11 | LuckyKoi | Lucky Koi | Epic | 45 | 72M | orange-white koi #FF8A3D / #F8F8F8 floating in a clear bubble |
| 11 | LeafTanuki | Leaf Tanuki | Legendary | 55 | 288M | raccoon-dog #8B6A4A, dark mask, green leaf on its head |
| 11 | BlossomCrane | Blossom Crane | Legendary | 45 | 288M | white crane, red cap #E0453A, pink petal wing tips |
| 11 | KitsuneKit | Kitsune Kit | Mythic | 55 | 1.26B | white fox, two pink-tipped tails #F58FB8 |
| 11 | LanternBunny | Lantern Bunny | Mythic | 45 | 1.26B | white rabbit holding a red paper lantern (Neon glow #FFB13D) |
| 11 | NinetailBloom ★ | Ninetail Bloom | Secret | 100 | 5.4B | white-pink nine-tailed fox, Neon petal tips on every tail |
| 12 | AstroPup | Astro Pup | Epic | 55 | 440M | beige puppy in a round bubble helmet + tiny jetpack |
| 12 | CometCat | Comet Cat | Epic | 45 | 440M | navy cat #1B2A35, Neon comet tail #8F6BFF |
| 12 | SaturnSnail | Saturn Snail | Legendary | 55 | 1.76B | snail whose shell is a ringed planet (orange #FF9A3D + ring) |
| 12 | StarJelly | Star Jelly | Legendary | 45 | 1.76B | floating jellyfish with a star-shaped bell, Neon tips |
| 12 | VoidBear | Void Bear | Mythic | 55 | 7.7B | navy bear, swirling purple galaxy belly #8F6BFF |
| 12 | CrownedCosmo | Crowned Cosmo | Mythic | 45 | 7.7B | mini owner Cosmic giant: navy body, Neon grey aura, gold crown |
| 12 | GalaxyDragon ★ | Galaxy Dragon | Secret | 100 | 33B | navy-purple dragon #2A2347 with Neon star speckles, glowing wings #8F6BFF, gold horns |

### 4.1 "I want that" + "show the dragon early" (MTH: let me see what I'm working toward)
- **Hub showcase plinth** (TAE LIMITED statue spot, red plinth by the arch): shows the ★ animal of the player's **next locked zone** (client-only, real model x2, slow spin, rarity ring, sign "Found in BUBBLE DEEP - Need 115M Thrust"). Swaps when a zone opens.
- **Galaxy Dragon statue** x3 scale on the hub side wall top, visible from spawn and the launch sand from minute 1 - the long-term goal ("show the dragon early").
- Zone entry title (zone name + emoji) is followed by "New animals: 7 ? ? ?" so the zone's Index row is the next collection to finish.

---
## 5. Eggs 6-12 (stepped 8-tier voxel egg `Egg_<Zone>` in UfoModelBuilder, <= 30 parts; T1..T7 + Cap as today; runtime rarity ring / light / gold cap / Golden / Rainbow / Secret are applied on top)
| Zone | Base | Pattern (slabs, colour) | Extra |
|---|---|---|---|
| Lagoon | #9FE3D6 seafoam | wave rings on T2 + T5 #3F9FD8, white foam dots #FFFFFF on T4 (4 faces) | pink flower on the Cap (Pattern) |
| Jungle | #E89A3C tiger orange | black #1E1E1E vertical stripe slabs T2-T5, 2 per face, staggered | 2 leaves on the Cap #3FAE3F |
| Candy | #FFC2DF pink | sprinkles (0.25 x 0.12 slabs at 45 deg: #FFFFFF / #6FD3FF / #FFE14A / #7ED957) on Shell + T4, frosting drip ring on T6 #FFF1F7 | cherry ball on the Cap #E0302E |
| Volcano | #3B3636 charcoal | lava zigzag cracks #FF6A2A on T2 / Shell / T4 | CapNeon #FFB13D (glowing top) |
| Abyss | #2F4F9A deep blue | scale ring T2 #23366E, glow dots #5FE0E6 on T4 / T5 | CapNeon #5FE0E6 |
| Sakura | #FFE3EE pale pink | 5-petal blossom clusters #F58FB8 on T4 (4 faces), branch line #5A3A30 on T2 | 1 petal on the Cap |
| Cosmic | #1F1A3A space navy | white star crosses #E7E7EC on T2 / T5, violet planet band #8F6BFF on Shell | flat ring 0.1 x 3.6 round the Shell (Pattern, Saturn look), CapNeon #8F6BFF |
Dark bases (Volcano, Cosmic) vs the Secret look (black shell + white neon pattern): Secret must still read different - keep the black ring + white pattern AND add the Secret sparkle; check in a capture.
Odds (each row = 100): Lagoon Rare 26 / Epic 40 / Leg 24 / Myth 8.5 / Secret 1.5; Jungle 22 / 40 / 26 / 10 / 2; Candy 18 / 40 / 28 / 11.5 / 2.5; Volcano 10 / 42 / 32 / 13 / 3; Abyss 0 / 48 / 34 / 14.5 / 3.5; Sakura 0 / 45 / 36 / 15 / 4; Cosmic 0 / 42 / 37 / 16 / 5. Hatch timers unchanged (late eggs are mostly Legendary 15 min / Mythic 30 min = SAE "hours" late game).

---
## 6. Zone bar with 12 zones + rebirth
### 6.1 Zone bar (runs only, Throw an Egg style, owner-kept)
Problem: 12 equal segments at 56 % width = ~39 px each on iPhone 14 -> "STARDUST GALAXY" unreadable (min text 7 px).
Design: all 12 segments always shown (TAE shows all 13), **unequal widths**: current zone = 3 units with the full name, every other zone = 1 unit with its emoji only; total 14 units (~100 px current / ~34 px others on iPhone 14, 620 px max on PC = 133 / 44 px). Zones you have not unlocked (NeedThrust > your Thrust) = grey + small lock; the **next locked zone** shows "Need 115M" in its 1-unit cell (gold text) = the visible next goal. Marker (headshot) maps distance inside each segment by that segment's Start/End, so unequal widths stay correct. Colour per segment = `ZONE_DEFS.Bar`. Remove the "???" later-zones logic once all 12 rows exist. `roblox-ui-checker` on 4 devices after the change.
### 6.2 Rebirth (Throw an Egg style; owner approved "later" - build only on the owner's go)
| Rule | Value |
|---|---|
| Unlocks | after the first secured egg in zone 6 (Splashy Lagoon) - the old end of the game, ~2.8 h |
| Need for rebirth k | secure an egg in zone min(5 + k, 12) (R1 Lagoon ... R7 Stardust Galaxy); after R7: Thrust >= 1.4B x 2^(k-7) |
| Resets | Cash, Thrust, Flight Speed, Thrust + Flight trainer levels, UFO tier |
| Keeps | animals + pen + Active slots, Index (+ its bonus), ZonesSecured (so "best zone" rewards stay), skins, every Robux item |
| Reward | Cash income x(1 + 0.5 k), training gain x(1 + 0.25 k) (TAE: +0.5x cash, power steps) |
| Zones | gates never move; the zone bar marks the zone needed for the next rebirth with a small star; after a rebirth the kept animals pay for the trainer re-climb in minutes (TAE feel) |
| Pacing | the sim runs a no-rebirth bot AND a rebirth-greedy bot: both must reach zone 12 in 15-25 h. If rebirths make it < 15 h, lower the training-gain step first (0.25 -> 0.15) |

---
## 7. TUNING block (copy to TUNING.md as 7.1c / 7.6c / 7.7b / 7.8c, then UfoConfig; ASSUMED until sims pass)
```
-- ZONE_DEFS rows 6-12 (append; also C.ZONE_LENGTHS + C.SLICE.Zones + StripBuiltTo = 19000)
{Id="Lagoon",  Name="Splashy Lagoon",  Emoji="🤯", Length=1500, NeedThrust=770000,     RecFlight=800,     SiteSpacing=500, Guardian="Splashneck",   Floor=#9BD9B0, Wall=#F3DFA2, Bar=#3FC7C9, Border="Pool #4F9FD8 curb #F7EED2"}
{Id="Jungle",  Name="Tumble Jungle",   Emoji="😤", Length=1500, NeedThrust=2700000,    RecFlight=3200,    SiteSpacing=500, Guardian="Tigerfly",     Floor=#2F8F6B, Wall=#4CB34A, Bar=#2FA36B, Border="Water #6CBAD2"}
{Id="Candy",   Name="Sugarpop Land",   Emoji="🤪", Length=1750, NeedThrust=9400000,    RecFlight=13000,   SiteSpacing=500, Guardian="Lollibat",     Floor=#F7A8D2, Wall=#FFF1F7, Bar=#FF7FC0, Border="Choc #7A4A2E curb #F5D29A"}
{Id="Volcano", Name="Ember Mountain",  Emoji="🥵", Length=1750, NeedThrust=33000000,   RecFlight=51000,   SiteSpacing=500, Guardian="Blazeberus",   Floor=#4A3F45, Wall=#2E2A2E, Bar=#E8502A, Border="Lava #F06A2A"}
{Id="Abyss",   Name="Bubble Deep",     Emoji="😰", Length=2000, NeedThrust=115000000,  RecFlight=205000,  SiteSpacing=500, Guardian="Bubblebelly",  Floor=#355C9E, Wall=#23366E, Bar=#3A6FD8, Border="Trench #1E2C5A curb #5FE0E6"}
{Id="Sakura",  Name="Blossom Heights", Emoji="😳", Length=2000, NeedThrust=400000000,  RecFlight=820000,  SiteSpacing=500, Guardian="Zippetal",     Floor=#B9DE7E, Wall=#F6B5CF, Bar=#F58FB8, Border="Water #7FC9E8"}
{Id="Cosmic",  Name="Stardust Galaxy", Emoji="🤩", Length=2500, NeedThrust=1400000000, RecFlight=3300000, SiteSpacing=500, Guardian="KingNebulon",  Floor=#2A2347, Wall=#1B1636, Bar=#7A5CFF, Border="Star #8F6BFF curb #E7E7EC"}
-- Starts: 6000 / 7500 / 9000 / 10750 / 12500 / 14500 / 16500, End 19000. Zones 1-5 Bar: Farm #5FCD3C Forest #23A055 Desert #F5BE3C Frozen #6ECDFF Dino #FF8C28 (today's ZONE_COL).
FLIGHT.ANCHORS = {{FS=200,V=466},{800,540},{3200,610},{13000,680},{51000,745},{205000,805},{820000,860},{3300000,910}}; FLIGHT.MAX_SPEED = 1000
LAUNCH.DURATION_MAX = 18; LAUNCH.MAX_CRUISE_SPEED = 1500
-- GUARDIANS (Pursuit, Turn, StartGap, Grace, CatchRadius, Lunge, LungeMult, Telegraph, Cooldown); Shield 0, CatchPoint = front attachment
Lagoon  = 480, 145, 165, 1.3, 13, "TidalSwoop", 1.55, 0.70, 5.25
Jungle  = 543, 150, 160, 1.3, 13, "PounceDive", 1.57, 0.70, 5.00
Candy   = 605, 155, 160, 1.2, 13, "SugarSpin",  1.58, 0.65, 4.75
Volcano = 663, 160, 155, 1.2, 13, "FlameDash",  1.60, 0.65, 4.50
Abyss   = 716, 165, 155, 1.1, 13, "GulpLunge",  1.60, 0.60, 4.50
Sakura  = 765, 170, 150, 1.1, 13, "PetalDash",  1.60, 0.60, 4.25
Cosmic  = 810, 175, 150, 1.0, 13, "StarSlam",   1.60, 0.60, 4.00
-- EGGS.Odds (Rare, Epic, Legendary, Mythic, Secret; Common/Uncommon 0)
Lagoon 26/40/24/8.5/1.5  Jungle 22/40/26/10/2  Candy 18/40/28/11.5/2.5  Volcano 10/42/32/13/3
Abyss 0/48/34/14.5/3.5   Sakura 0/45/36/15/4   Cosmic 0/42/37/16/5
-- ANIMALS.ZONE_MULT
Lagoon 240, Jungle 1400, Candy 8500, Volcano 50000, Abyss 300000, Sakura 1800000, Cosmic 11000000
-- INDEX.THRUST_ZONE (NEW; replaces ZONE_MULT in the Thrust part of C.indexReward; Cash part keeps ZONE_MULT)
Farm 1, Forest 2.5, Desert 6, Frozen 15, Dino 40, Lagoon 140, Jungle 490, Candy 1700, Volcano 6000, Abyss 21000, Sakura 74000, Cosmic 260000
-- PET_LOOK.KG_ZONE
Lagoon 7, Jungle 9.5, Candy 12.5, Volcano 16, Abyss 21, Sakura 27, Cosmic 35
-- UPGRADES.ThrustTraining: Max 12
Gains = {1, 2, 5, 10, 20, 48, 110, 250, 560, 1250, 2800, 6200, 13500}
Costs = {60, 2000, 60000, 1.8e6, 5e7, 1.5e9, 2.5e10, 2e11, 2e12, 1.8e13, 1.8e14, 1.6e15}   -- L6+ flattened from x30 to ~x9 (post-Dino only; zones 1-5 pacing untouched)
-- UFO_TIERS append
{Id="AuroraArk", Name="Aurora Ark", Mult=8, Cost=8e10, Look="green-pink aurora saucer with a glass dome"}
{Id="PrismVoyager", Name="Prism Voyager", Mult=10, Cost=6e12, Look="crystal prism saucer that splits light into rainbow beams"}
{Id="StarcrownFlagship", Name="Starcrown Flagship", Mult=12, Cost=1e14, Look="black + gold flagship with a crown of star lights"}
-- TRAINER_LOOKS (optional) From = 11 "Rainbow" band (hue-cycling rails + orb)
-- Pacing acceptance (economy_sim, greedy bot median): first egg Lagoon 2.8 h, Jungle 3.9, Candy 5.4, Volcano 7.5, Abyss 10.4, Sakura 14.4, Cosmic 20 h (window 15-25 h); zones 1-5 unchanged (Dino 95-150 min)
```

## 8. Risks (for the lead dev)
1. **Pacing** is hand-estimated (cash windows, 50 % training share); real numbers come only from `economy_sim` extended to 12 zones. Biggest levers in order: TT L6+ prices, ZONE_MULT growth (x6), gate growth (x3.5), UFO tiers 7-9.
2. **Index Thrust bug-in-waiting:** without `INDEX.THRUST_ZONE`, one late Secret skips whole zones (section 1.1 #2). Must ship with the zones.
3. **Flight speed has no cap** today: zones 6+ are unplayable (and validation-hostile) without the anchors + 1,000 clamp. At 900 studs/s the 160-wide corridor is tight: sim must include soft walls; if Average bots fail, raise Telegraph to 0.7 before touching Pursuit.
4. **Cash precision:** every price < 9e15 (`CASH_SOFT_CAP`); zone 12 income ~1e10-1e11/s reaches the cap ~1-10 days after zone 12 - rebirth is the reset valve. Check the number formatter covers Qa.
5. **Map length 19,000 studs / ~6,300 parts:** StreamingEnabled, <= 550 parts per zone, Neon caps per zone; launch flights up to 18 s (Quick 11.7 s) - watch for boredom in playtests.
6. **Part budget in pens:** 72 animals on screen; enforce the per-rarity part caps; guardians <= 80 parts (Blazeberus is at the cap).
7. **Content volume:** 49 animals + 7 guardians + 7 eggs + 7 zones is ~3x the current content: build in 2 waves (zones 6-8, then 9-12), each with sims + map/UI checkers + owner look check before the next.
