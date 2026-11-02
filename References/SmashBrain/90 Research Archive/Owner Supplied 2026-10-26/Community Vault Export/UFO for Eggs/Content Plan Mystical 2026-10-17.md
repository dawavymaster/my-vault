> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: spec
phase: content
status: built (config + models V13)
updated: 2026-10-17
tags: [ufo-for-eggs, content, animals, mystical, index]
---
# Content Plan - Mystical wave (V13, 2026-10-17)
Owner (FB_33, [[OWNER_FEEDBACK_2026-10-17b]]): "Add WAY more animals ... Make more mystical creatures, that's the entire appeal of TAE because of the core fantasy."
Answer: **+32 species, 4 per zone, zones 1-8** (57 -> 89 egg species, 90 with Beamling). Every zone gets **2 new mystical Legendary+** (Farm 4 Legendary+ total incl. Zorblet / Starhoof). Families spread over the strip so the Index reads as "collect the dragons / phoenixes / golems / kitsune": 8 dragons (incl. a hydra, a wyrm and a feathered serpent), 3 phoenix-birds, 5 golems, 2 griffins + a manticore, 2 kitsune, 2 krakens, 2 unicorn-variants, 2 sprites + a djinn + a kappa, 2 celestial beasts (qilin, moon rabbit).
Names are ours (original, kid-friendly); TAE's names / assets / numbers are never copied. Style = [[references/Throw-an-Egg-Models]] A1 + owner OVH_04/05 (stepped chunky blocks, studs, B.eyes, 2-3 colours).

## Rules used
- Income is per rarity x zone (`RARITY_BASE x ZONE_MULT x GLOBAL_INCOME_MULT 0.8`, Normal size/mutation) - no per-species income, so economy stays one formula. Chance = zone odds x the species' Weight share inside its rarity.
- Odds per zone still sum to 100 (content suite VERIFIED). Two slots opened: **Farm Legendary 0.3 %**, **Forest Mythic 0.4 %**; shared slots widened a little, taken from the lowest rarity: Farm Secret 0.5 -> 0.7, Forest Legendary 1 -> 1.2 / Secret 0.5 -> 0.7, Desert Legendary 3.6 -> 3.4 / Mythic 0.4 -> 0.6, Frozen Mythic 1.9 -> 2.0, Dino Mythic 7 -> 8, Lagoon Mythic 8.5 -> 9.5, Jungle Mythic 10 -> 11, Candy Secret 2.5 -> 3.
- Neon only Legendary+ (max 6 parts). Legendary+ also carry **AuraColor / AuraKind** model attributes (idle FX hint, see below).
- LegStyle: Quad = 4 legs (Leg_FR/FL/BR/BL), Biped = Leg_R/L, None = no legs (float / slither / tentacles -> bob).

## The 32 (chance per egg in that zone; $/s at Normal)
| Zone | Animal (`Id`) | Rarity | Chance | Income | Kind | LegStyle | Look |
|---|---|---|---:|---:|---|---|---|
| Farm | Haystack Golem (`HaystackGolem`) | Uncommon | 6.29 % | $2.4/s | golem | Biped | hay-bale blocks #E8C46A, twine bands, red barn-door belly |
| Farm | Cluckgriff (`Cluckgriff`) | Rare | 3.11 % | $8/s | griffin | Quad | rooster-griffin: cream eagle front + red comb, tan lion back, brown stepped wings |
| Farm | Dawnbeak Phoenix (`DawnbeakPhoenix`) | Legendary | 0.3 % | $128/s | phoenix | Biped | sunrise phoenix chick, orange + yellow, Neon flame crest + 3-feather flame tail |
| Farm | Pumpkin Drake (`PumpkinDrake`) | Secret | 0.35 % | $2.4K/s | dragon | Quad | ribbed pumpkin dragon, vine horns + leaf wings, Neon lantern eyes/belly |
| Forest | Glowcap Sprite (`GlowcapSprite`) | Rare | 8 % | $20/s | sprite | None | sprite under a big blue-spotted mushroom cap, leaf wings |
| Forest | Leaf Kitsune (`LeafKitsune`) | Epic | 2.22 % | $80/s | kitsune | Quad | russet fox spirit, 3 leaf-tipped tails, green leaf mask |
| Forest | Moss Golem (`MossGolem`) | Legendary | 0.53 % | $320/s | golem | Biped | mossy stone golem, Neon teal runes, shoulder mushrooms |
| Forest | Thornscale Dragon (`ThornscaleDragon`) | Mythic | 0.4 % | $1.4K/s | dragon | Quad | deep-green dragon, bark thorn spikes, leaf wings, Neon lime runes |
| Desert | Djinn Kit (`DjinnKit`) | Rare | 14 % | $48/s | djinn | None | teal genie kitten on a swirl tail, gold bracelets, purple fez |
| Desert | Sand Basilisk (`SandBasilisk`) | Epic | 6 % | $192/s | basilisk | Quad | sandy lizard king, red crown frill, stone back plates |
| Desert | Sunwing Griffin (`SunwingGriffin`) | Legendary | 1.7 % | $768/s | griffin | Quad | golden griffin, white eagle head, blue/gold pharaoh wings, Neon sun gem |
| Desert | Dune Wyrm (`DuneWyrm`) | Mythic | 0.3 % | $3.36K/s | dragon | None | sand dragon-worm rising in 3 humps, orange fin crest, Neon amber gem |
| Frozen | Frostling (`Frostling`) | Rare | 19 % | $120/s | sprite | Biped | snowflake sprite, ice-blue snowflake crown + ice wings |
| Frozen | Snowtail Kitsune (`SnowtailKitsune`) | Epic | 12.5 % | $480/s | kitsune | Quad | white fox spirit, 5 icy-blue-tipped tails |
| Frozen | Frostwing Drake (`FrostwingDrake`) | Legendary | 5 % | $1.92K/s | dragon | Quad | ice dragon, crystal spikes, icicle wings, Neon ice horns |
| Frozen | Starfrost Qilin (`StarfrostQilin`) | Mythic | 1 % | $8.4K/s | celestial | Quad | pearl-white qilin, navy mane, gold antlers, Neon star hooves |
| Dino | Fossil Golem (`FossilGolem`) | Rare | 14.5 % | $320/s | golem | Biped | dino-bone golem, rock joints, amber eye gem |
| Dino | Triceracorn (`Triceracorn`) | Epic | 20 % | $1.28K/s | unicorn | Quad | lilac triceratops with ONE rainbow-banded unicorn horn |
| Dino | Thunderbeak (`Thunderbeak`) | Legendary | 11 % | $5.12K/s | thunderbird | Biped | storm-navy thunderbird, yellow lightning stripes, Neon zig-zag crest |
| Dino | Volcano Dragon (`VolcanoDragon`) | Mythic | 4 % | $22.4K/s | dragon | Quad | charcoal dragon with a mini volcano on its back, Neon lava |
| Lagoon | Lily Kappa (`LilyKappa`) | Rare | 12.5 % | $1.92K/s | kappa | Biped | turtle-frog kappa, lily pad on its head, brown shell |
| Lagoon | Krakenling (`Krakenling`) | Epic | 20 % | $7.68K/s | kraken | None | baby purple kraken, 6 curling tentacles, sailor hat |
| Lagoon | Wavecorn (`Wavecorn`) | Legendary | 12 % | $30.7K/s | unicorn | Biped (front legs) | sea-unicorn (horse front + fish tail), foam mane, Neon pearl horn |
| Lagoon | Coral Hydra (`CoralHydra`) | Mythic | 4.75 % | $134K/s | dragon | Quad | two-headed sea dragon, coral crests, fin wings |
| Jungle | Tiki Golem (`TikiGolem`) | Rare | 10.5 % | $11.2K/s | golem | Biped | carved wooden tiki, painted face stripes, leaf skirt |
| Jungle | Mantikitty (`Mantikitty`) | Epic | 20 % | $44.8K/s | manticore | Quad | lion cub with bat wings + spiky curled tail |
| Jungle | Feather Serpent (`FeatherSerpent`) | Legendary | 13 % | $179K/s | dragon | None | jade feathered serpent, rainbow feather ruff + wings, Neon gold crest |
| Jungle | Emerald Dragon (`EmeraldDragon`) | Mythic | 5.5 % | $784K/s | dragon | Quad | emerald dragon, gold horns + belly plates, vine wings |
| Candy | Gummy Golem (`GummyGolem`) | Rare | 8.75 % | $68K/s | golem | Biped | golem of red / yellow / blue gummy blocks |
| Candy | Taffy Kraken (`TaffyKraken`) | Epic | 20 % | $272K/s | kraken | None | pink taffy kraken, candy-stripe tentacles |
| Candy | Lollipop Phoenix (`LollipopPhoenix`) | Legendary | 14 % | $1.09M/s | phoenix | Biped | candy phoenix, lollipop-swirl wings, Neon candy flame tail |
| Candy | Moon Mochi (`MoonMochi`) | Secret | 1.33 % | $20.4M/s | celestial | None | white mochi moon rabbit on a Neon gold crescent moon |

## Counts (VERIFIED from UfoConfig by the content suite)
New per rarity: Uncommon 1, Rare 8, Epic 7, Legendary 8, Mythic 6, Secret 2 (Legendary+ 16 = 2 per zone).
Species per zone: Farm 12, the others 11 (content suite bound 6-8 -> 6-12).

## Idle FX for Legendary+ (for the pets coder)
Every Legendary / Mythic / Secret model has `AuraColor` (Color3) + `AuraKind` (`Sparkle | Flame | Frost | Bubble | Leaf | Star | Spark`) attributes (UfoModelBuilder `A_AURA`, rarity default otherwise). Suggested pen use: one small ParticleEmitter (or 3-4 drifting Neon specks) at the model's bounding-box centre, Rate 2-4, colour AuraColor, LightEmission 1, kind picks the texture/motion (Flame rises, Frost/Snow falls, Bubble floats up, Leaf/Star twinkle). Owner rule: pets carry no heavy aura (TAE has none in pens) - keep it a light sparkle. Not built by this seat (UfoPlot / UfoPetWalk belong to the pets coder).

## Sims (local, 2026-10-17)
- economy_sim PASS (randomness gate +-10 %): Forest -6 %, Desert -7 %, Frozen -5 %, Dino -9 %, Lagoon -9 %, Jungle -8 %, Candy -8 % (before this wave: -9 / -7 / -4 / -8 / -10 / -7 / -6 %).
- pacing_sim Index hunt sum 14.1 h -> 20.2 h; **Good-player Index 100 % median 28.7 h -> 39.1 h**, Kid 43.5 h -> 51.4 h (1 of 5 Kid seeds never in the sim window). More to collect = the point of the wave; if the owner wants ~30 h again, raise the Farm Mythic (Alien Egg 0.1 %, the 5.5 h bottleneck) or the shared Mythic/Secret slots.

## Models (Studio, VERIFIED 2026-10-17 by building in Edit + reading UfoAssets)
All 32 built by UfoModelBuilder (V13 MYSTICAL WAVE block): 34-60 visible parts each (caps 40/50/70), Studs on every non-Neon part, Neon only Legendary+ (<= 6), 0 scripts in UfoAssets, LegStyle/LegCount set (table above = built values), CamOffset + AuraColor/AuraKind attrs. Lineups with an R15 dummy: `Screenshots\V13_mystical_zone1..8.jpg` (Studio on screen, not moved).
Polish pass on the weakest 5 after the first lineup: Wavecorn (thin pillar from the front -> wider body/head/mane + fin wings), Sunwing Griffin (upright wing stack read as raised arms -> spread dihedral wings + feathers), Thunderbeak (one thin crest stick -> 3-bolt fan crest), Snowtail Kitsune (tails hidden behind the head -> longer, wider fan), Dune Wyrm (stair-like dune -> flatter dune, bigger humps + fins).
Still weak-ish (UNVERIFIED in pens): Fossil / Tiki / Gummy golems are small (Rare ladder), Phoenix flame tails don't read from the front, Coral Hydra 2nd-head eyes are hand-made boxes.
