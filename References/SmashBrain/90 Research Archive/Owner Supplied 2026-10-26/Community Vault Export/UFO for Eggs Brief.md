> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# UFO for Eggs - Owner Brief (2026-10-12, authoritative, condensed from the owner's master prompt)

Project: `.tools\UFOForEggs\` (prefix `Ufo`), local place `UFO for Eggs.rbxlx` (not published yet).

## Exact loop (do not change)
TRAIN THRUST -> walk to shared START LINE -> BOARD UFO (0.8-1.5 s) -> vertical TIMING MINIGAME -> AUTOMATIC cinematic launch down
one long strip (distance = Thrust x timing) -> UNDERGROUND EGG EXTRACTION by tractor beam (2-3 s, egg hidden until it rises) ->
MANUAL arcade flight back (WASD / thumbstick / left stick) chased by the biome's FLYING GUARDIAN -> cross SAFE boundary ->
exit UFO carrying the egg -> place it on own plot -> crack + animal -> passive cash -> upgrades -> repeat.
First launch + egg within ~1 minute. No manual crane, no hold-to-fly-out.

## Map
Plots (4-6, clustered) + training + upgrades + pens + egg slots + shared start line + safe boundary at the START of one long
forward strip. Strip = biomes, deeper = more valuable + harder guardians. Single distance axis. Neighbouring flight lanes, no
player-player collisions. Prototype: 1 plot, 1 line, 1 short strip, 1 egg zone, 1 guardian.
Biomes/guardians: Farm (big cartoon bird, slow), Forest (owl), Desert (vulture), Frozen (ice phoenix, telegraphed wind),
Dinosaur (pterodactyl), later dragons/aliens. Animals e.g. Farm: Chicken, Duck, Bunny; Forest: Fox, Owl, Bear; Desert: Snake,
Scorpion, Camel; Frozen: Penguin, Polar Bear, Yeti; Dino: Raptor, Triceratops, T-Rex.

## Stats + economy
THRUST (permanent, never spent) = max launch range; trained at a UFO-themed thruster test seat by the plot (machine shows locally
for owner only; server-time gains; stops on walk away/launch/death/leave). FLIGHT SPEED = escape speed; trained at a small
flight-ring/hovercraft station. CASH from animals only. Upgrades: Thrust mult, Speed mult, UFO Handling, Pen Capacity, cosmetic UFO
tiers (later: guardian resistance). Escape never requires paying.
Timing bands: Red Weak 50%, Yellow Good 75%, Green Great 90%, top-of-green Perfect 100%. Server makes the session, client sends
only "stop", one submission, no replay, bounded time; first launch forgiving.
Rarities: Common..Secret (7). Mutations: Normal, Golden, Rainbow. Server-side weighted tables in config.
Fail = guardian catches: short impact, egg lost (only the carried egg), back to safe area fast. Success = EGG SECURED!, egg
carried; full pen -> pending inventory, never destroyed; pending egg survives disconnect; each egg awarded exactly once.

## Look
Bright blue sky, saturated green studded grass, low-poly hills, toy-like chunky models, clean horizon, good on low graphics.
UFO: classic silver saucer, glowing dome, ring of underside lights, big beam emitter, bob + bank, visible upgrades.

## Reference games (study, adapt, never copy assets/maps/scripts/exact balance)
A Throw an Egg 106842241427357 (PRIMARY structure; already researched: `Throw an Egg Research.md`)
B Steal An Egg 107778070777162 (fast training, display slots, cash above animals, rarity/mutation presentation)
C Open Sea For Animals 88047783411976 (one spectacular action = identity; return-or-lose)
D Shoot For Eggs 135911818477576 (one stat, visible tool upgrades, unlock goals)
E Clone to Steal Eggs 76943966208523 (one twist explains the game)
F UFO Simulator 6951762614 (saucer silhouettes, beam readability) - we are NOT an abduction sim.
Research must split VERIFIED / UNVERIFIED / DESIGN DECISIONS / DIFFERENTIATION.

## Architecture wishes
Shared configs (Game/Zone/Launch/Guardian/Egg/Animal/Upgrade), server services (Plot, Training, Stats, LaunchSession, Timing,
UFOFlight, Extraction, Guardian, EggDelivery, Animal, Economy, Upgrade, Data), client controllers. Server owns every outcome.
Phases 0-8: plan -> thrust training -> boarding+timing -> auto launch -> extraction -> escape+guardian -> plot collection ->
content -> production testing. Vertical slice first; no monetization/trading/events before the loop works.
