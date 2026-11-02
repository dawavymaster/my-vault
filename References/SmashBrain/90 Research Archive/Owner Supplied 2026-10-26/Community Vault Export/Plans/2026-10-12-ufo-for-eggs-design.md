> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UFO for Eggs - design (2026-10-12, approved by the owner 2026-10-12 after a video study; owner creates the Roblox experience 2026-10-13, planning only until then)
Brief: UFO for Eggs Brief. Research: UFO for Eggs Competitor Study. Project `.tools\UFOForEggs\` (prefix `Ufo`).

## 0. Getting Players
- **Fantasy (one sentence):** "Launch your UFO, beam up a buried egg, and fly it home before the monster catches you!"
- **"I want that" at spawn:** the next player's UFO blasting off down the strip, and big rare animals with "$X/s" in the plots beside you.
- **Why this over Throw an Egg:** you ride the launch, the egg bursts out of the ground in a beam, and you actually steer the escape from a giant bird.

## 1. One run (target ~45-60 s early game)
| Step | Time | What happens | Server decides |
|---|---|---|---|
| Train | any | sit in the thruster test seat by your plot: flames, "+N Thrust" pops every 1 s, STOP button | gain = base x upgrade mult, by server time |
| Board | 1.0 s | step on a free pad at the start line -> saucer drops in, avatar hops into the dome, cockpit closes, camera swings | pad owner, state lock |
| Meter | <= 6 s | vertical bar right side, RED bottom / YELLOW / GREEN / PERFECT tip; indicator bounces (~1.4 s cycle); tap/click/A/Space | session id, start time, cycle; client sends only "stop" |
| Launch | 3-8 s | auto flight on a fixed curve down your lane: charge, ignite, shake, speed lines, FOV kick, zone names, distance counter | distance = MaxRange(Thrust) x band (50/75/90/100 %) |
| Extract | 2.5 s | hover, ring scan, beam down, rumble + cracks, egg rises spinning into the containment field, capture "ding" | egg id + rarity + mutation rolled at landing |
| Escape | 10-40 s | arcade flight home (WASD / thumbstick / left stick), big arrow + "123 m to SAFE", guardian chases, "ESCAPE!" banner | UFO position (server-simulated), guardian position, catch |
| Safe | 1 s | cross the safe line: "EGG SECURED!", guardian flies off, UFO parks, you hop out holding the egg | one claim per run |
| Place | walk | arrow to your plot, ProximityPrompt "Place Egg" on a free slot, crack (1 s), animal pops out, "+$X/s" | slot, animal record, exactly-once |
Caught: impact puff + "TOO SLOW!" + 1 s fade -> back at the start line, egg gone, nothing else lost.
First run is tuned so a new player gets a Perfect-ish launch into Farm and the Farm bird can't catch a player who flies straight home.

## 2. Flight model (no physics projectiles)
- Launch = server-owned CFrame curve (TweenService-like ease on a Bezier: up, forward, down to hover height 30 studs); clients render it smoothly.
- Escape = server-authoritative arcade movement: client sends a throttled input vector (<= 20/s, clamped to unit length); server integrates
  speed = FlightSpeed stat, accel 0.3 s, mild momentum, fixed altitude band, lane bounds; client predicts + corrects (UFO is a
  server-owned model, client lerps its local copy). Cheaters can only steer, never teleport.
- Each player has their own lane (lanes 1-6, ~40 studs apart); UFOs and guardians don't collide with anything but the ground.

## 3. Guardian
One per run, belongs to the landing biome, spawns from behind/above on capture, chases with simple steering: target = UFO position, speed =
biome speed (Farm 70 % of starting Flight Speed, then rising), short dive telegraph (screech + red ring) when close. Catch when the server
distance < catch radius for 0.3 s. It is visible to everyone but only chases its owner; despawns on catch / safe / leave / death.

## 4. Map (Throw an Egg structure, our look)
- **Start area:** 6 fenced plots in a row facing the strip (configurable 4-6), each: name sign, thruster seat, flight-ring trainer, 6 egg/animal slots
  (+ unlock signs), upgrade board, UFO parking pad. 8-10 s walk to the shared **start line** (6 launch pads, one per lane), white floor arrows.
  Safe boundary = a glowing arch line in front of the start line.
- **Strip:** one forward axis, biomes in order with signs "Need X Thrust" + guardian tag: Farm 0-600 / Forest 600-1500 / Desert 1500-3000 /
  Frozen 3000-5000 / Dino 5000-8000 studs (tune in playtests). Hills, a few low-poly props per biome, clean horizon, sky blue.
- Prototype (vertical slice): 1 plot, 1 pad, Farm only (0-800), 1 bird, 1 animal (Chicken). Then expand.

## 5. Stats, economy, rarity
- **Thrust** (permanent): MaxRange = 150 + 40 x sqrt(Thrust) studs (tunable). Seat gives +1/s base x Thrust mult.
- **Flight Speed** (permanent): escape speed = 40 + 2 x sqrt(Speed) studs/s, capped. Ring trainer gives +1/s base x Speed mult.
- **Cash** from animals only, "+$X" pops each second, straight to the counter. Offline earnings later (phase 7).
- Rarities Common..Secret (7), mutations Normal / Golden x2 / Rainbow x3 (multiplicative). Weighted tables per biome in UfoConfig; real odds
  shown on each biome sign. Size roll = phase 7.
- Upgrades (cash): Thrust mult, Speed mult, UFO Handling (turn rate), Pen slots (6 -> 12), UFO tier cosmetics. Full pen -> egg goes to a
  "Pending eggs" list (never destroyed); pending eggs + carried egg are saved.

## 6. UI (BvB-style clean, phones first)
Top-left cash + $/s; top-centre objective line (Train Thrust! -> Launch! -> ESCAPE! -> Place your egg!); top-centre during runs = zone bar
with segments + distance; top-right Upgrades / Index buttons; meter on the right edge (big, away from the thumbstick); escape = arrow +
"m to SAFE" + guardian danger bar; animal billboards = rarity / name / green "$X/s". All taps >= 44 px.

## 7. Monetization (phase 8, only after the loop works - prices to confirm with owner)
Thrust x2 / x4 ladders from 3 R$, Speed ladders from 3 R$, Starter Pack 9 R$, Instant Hatch (skip crack timer) 5-9 R$, x2 Cash pass 79,
VIP 85, +6 slots 95, offline x2 39, UFO skins. Template rules apply (thank-you card, gifting, PolicyService for any paid random).
Never sell auto-escape or a guaranteed escape.

## 8. Retention (template systems, kept)
Daily rewards (day 7 exclusive UFO skin), daily quests (launches / perfects / eggs secured), playtime gifts to 2 h, level rewards, codes,
index of animals, leaderboards (furthest launch, cash). Trading kept in code but hidden until after launch.

## 9. Analytics funnels
Onboarding: join -> first train -> first board -> first stop -> first extract -> first safe -> first place -> first upgrade.
Recurring: run (board -> stop -> extract -> safe/caught), upgrade buy, zone unlock. Economy events on cash in/out.

## 10. Code layout (template plug-ins)
Server: `UfoLoopServer` = run state machine (Board/Meter/Launch/Extract/Escape/Safe) + guardian; new plug-ins `UfoTrainServer` (seat +
ring), `UfoPlotServer` (plots, slots, animals, income, pending eggs). Client: `UfoLoop` (boarding, meter, launch/extract VFX, flight input,
cameras, HUD), `UfoTrain`, `UfoPlot`. Pure modules for Lune tests: `UfoMath` (range, bands, meter phase, speed curves, loot rolls).
Config sections: ZONES, LAUNCH, GUARDIANS, EGGS, ANIMALS, UPGRADES in UfoConfig.

## 11. Build order
P1 thrust seat + plot + data -> P2 start pad, boarding, meter (server-timed) -> P3 auto launch -> P4 extraction VFX -> P5 escape + bird +
safe/caught -> P6 carry, place, hatch, income -> selftest + UI/map checkers + kid playtest -> P7 more biomes/animals/rarities/upgrades ->
P8 multiplayer, devices, data, monetization. Save after every step; publish only on the owner's word.

## Questions for the owner
1. Approve this plan? 2. Want a Roblox experience created now (needs you in Creator Hub) or keep it a local file until the slice works?


## CHANGES 2026-10-15
The owner's master prompt (MASTER_PROMPT_FULL, digest MASTER_DIGEST) now governs game design and numbers; details + defaults in CONFLICTS. Superseded above:
- §1/§5 numbers: range = 300 + 12 x Thrust^0.95; escape speed = 90 + 12 x FS^0.65; training Thrust 2.0/s, Flight 0.8/s (0.5 s ticks); meter 1.60 s (ASSIST 2.40 s, first 3 launches) with band edges 0.35/0.70/0.90; hover 26; extraction ~3.0 s; boarding 1.2 s. All values in TUNING.
- §2 flight: launch = deterministic `s(u)` profile rendered by client replicas + server focus proxy (not a server-moved CFrame curve); escape = client-simulated, server-validated `EscapeState` (not server-integrated input).
- §3 guardian: Farm 63 studs/s, catch after 0.20 s in radius 16, one shield hit, no lunge; later zones have telegraphed lunges; frustration assist.
- §4 map: zones Farm 0-1,400 / Forest -3,400 / Desert -6,200 / Frozen -9,800 / Dino -14,500; slice = first 600 studs of Farm; Safe Gate plane at distance 60; plots in a crescent around a Launch Plaza; Workspace.Map hierarchy (MP 5.8); map built as real editable instances.
- §5 economy: one currency (Cash), no gems in release 1; pens 4 -> 12; Golden x2, Rainbow x5, size roll at extraction; hatch 2.5-4 s on placement (no hatch timer, so no Instant Hatch product).
- Names: Planet Pip zones, Honkzilla etc. and 35 original creatures (slice animal = Wobblechick) replace Chicken/Duck/... and the generic bird names.
- §6 UI: top-centre = Thrust + Range / distance / SAFE IN; threat widget left; meter right (mirror setting).
- §7-§8: monetization only in Phase 8 with live prices, no cash packs; template retention/trading/gems stay switched off until the master-prompt gates (proposed, CONFLICTS A4).
- §10 code: same template plug-ins, renamed after master-prompt services; pure `--!strict` math modules for Lune tests.
- Open owner questions: CONFLICTS A1-A6. Project docs now live in `UFO for Eggs/` (00_INDEX).
