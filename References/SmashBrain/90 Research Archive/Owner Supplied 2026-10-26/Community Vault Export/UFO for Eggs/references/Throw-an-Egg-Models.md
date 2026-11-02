> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
phase: 7
updated: 2026-10-17
tags: [ufo-for-eggs, reference, models, throw-an-egg, style-bible, gap-table]
---
# Throw an Egg - MODEL STYLE BIBLE + gap table vs our models (2026-10-17, reference analyst)
Owner 2026-10-17: "make sure all models look amazing and match the style of our game. Look at Throw an Egg's models and look at how good they look." Research only: no Studio edits, no code, nothing saved in Studio. Builds on [[references/Throw-an-Egg-Visual-Bible|Visual Bible]] (surfaces, props, recipes 8.1-8.8), [[references/Owner-Animal-Models|Owner-Animal-Models]] (owner's Steal An Egg animal file), [[references/Same-Style-Games-Visuals|Same-Style-Games-Visuals]].
Keep our own style: owner `Studs` texture, chunky toy look, colours that complement the owner's lighting (never touch Lighting). Copy shape language and quality, never their assets, names or numbers.

**Labels:** VERIFIED (frame) = seen in the named frame. ASSUMED = my judgement (sizes are +-30 % vs the 5-stud avatar). Frames = `Reference Images\UFO for Eggs\video\` (`TAEMOD_nn` = new this round, 48 files; older `TAEVIS_*`, `TAECHASE_*`, `TAEMAP_*`, `TAEUI_*`, `TAEA_*`). Ours = `UFO for Eggs\Screenshots\`.

**Videos used this round (all Throw an Egg tsunami version, place 90796158856427; YouTube search for "all pets/showcase/boss" only returns Steal An Egg, so I used the known TAE uploads that show pets best, downloaded 720p into scratchpad `tae_models\1..5`, ffmpeg `fps=1/6..1/15` + `tile` contact sheets, then single close-ups):**
| Dir | Video id | Creator / length | Gave |
|---|---|---|---|
| 1 | `xMRx2vIch78` | TheWhiteMusketeer 58 min | pens full of big pets, hub stalls, fuse machine, mythic/diamond eggs, hacker weight |
| 2 | `nxZbkdrGOVg` | TheWhiteMusketeer 52 min | Divine / winged eggs, growing black egg + timer, landings, Index cards |
| 3 | `kKspx807ur8` | (Arabic) 45 min | Gold event: wyvern, ankylosaurus, lions, King Shark plinth, mythic egg crown |
| 4 | `RTp20KKQMsM` | BemmyBlox 13 min | Toxic event: common olive egg, mystery egg blob, Index cards, tutorial |
| 5 | `I8dStYLPqzE` | xenix 78 min | Diamond / Ruby / Gold events, hatches (Pterodactyl, T-Rex, Snake), triceratops + phoenix pen, stegosaurus |
Not reachable by search / not seen: a dedicated "all pets" index video (none found), the Qilin limited statue close-up, Secret/Prismatic Divine pets as models (only seen as text popups + small shapes). See Unknown at the end.

---
## (a) Style rules per category

### A1. Animals (pets in pens, Index cards)
Cite: TAEMOD_01 gold wyvern, 02/42 purple elephant, 03/45 pegasus, 04/47 triceratops, 05 stegosaurus, 09 blue raptor, 10 ankylosaurus, 11 lions, 17/18/22 pen zoo, 28/35 Index cards; older TAEVIS_13, 30, TAEA_store_thumb2_trex_chase.
| Aspect | Rule |
|---|---|
| Size vs 5-stud avatar | **Big.** Common/early pets ~avatar size (cat, koala, snake = 3-5 studs, TAEMOD_35, 36). Mid pets 1.3-2x (pegasus ~6-7 tall, TAEMOD_45; elephant ~9-10 tall, TAEMOD_02). Epic+ 2-4x and fill a third of a 40 x 34 pen (triceratops, T-Rex, wyvern wingspan ~25+, TAEMOD_04, 08, 41, 01). ASSUMED +-30 %. Pets read as "the point of the pen", not decoration. |
| Proportions | Head ~30-40 % of body height on cute pets (cat, elephant head with big ears), ~25-30 % on dinos; short thick legs ~30-40 % of height; thick tails; wings are huge flat folded plates (wyvern/phoenix/pegasus). VERIFIED TAEMOD_02, 42, 43, 47. |
| Shape language | **Low-poly chunky Blender-style blocks with bevel-less flat facets** - cubes, wedges, long slabs; dragons are "origami" planes (flat wing panels with ridge lines, TAEMOD_01, 43), elephants/cats are box stacks (TAEMOD_02, 35). No smooth curves, no spheres. Wedges used for snouts, crests, wing tips, horns, spikes. VERIFIED. |
| Part count feel | Mid pets ~25-60 meshes, dinos/dragons 60+; richness = a few extra silhouette pieces (crest, spikes, plates, ear, tail tip), not texture. ASSUMED (meshes joined, can't count). |
| Face | **Eyes = large black rectangular blocks with ONE white square glint in the upper-inner corner**, set wide and high on the front of the head; each eye ~20-25 % of head width, ~25-30 % of head height (elephant TAEMOD_42, triceratops TAEMOD_47, wyvern small black slit TAEMOD_43, cat TAEMOD_35). No eyebrows, no mouth on cute pets (a slit/nostril block at most); dinos get a mouth line + teeth only on big predators (T-Rex TAEA_store_thumb2). VERIFIED. |
| Colour | **2-3 colours per animal**: one dominant hue (>=70 % of surface) + a lighter belly/inside-ear/snout tone + a dark accent (hooves, claws, horns, eyes). Saturated mid-value hues, flat, NO outlines, NO gradients. Gold mutation = the whole pet recoloured gold (the wyvern TAEMOD_01, lions TAEMOD_11), Diamond = icy blue, Toxic = green, Ruby = red (TAEVIS_11, TAEMOD_37). |
| Surface | **Owner-style studs on every part, small and regular** (stud rows visible on elephant body, wyvern wings, TAEMOD_42, 43, 45). Plastic only; Neon for glow bits only. |
| Rarity read | (1) **size** (rarer = bigger), (2) **silhouette extras** (wings, crests, horns, crown), (3) **name colour** on the billboard (Common grey, Rare blue, Epic purple, Legendary gold, Mythic red-pink, Divine/Prismatic rainbow text, TAEMOD_08, 31), (4) mutation recolour. Glow/aura/particles only on the hatch + Divine pets (white sparkle ring TAEMOD_24). Pets in pens carry no permanent aura in 720p footage (VERIFIED by absence). |
| Motion | Idle: stand; walk: pen wander with pauses; leg swing on big pets, tail/wing flap on winged pets (pegasus wings mid-flap TAEMOD_45). No hopping. A big Index/hatch pop of the pet with sparkle + camera shake (TAEMOD_08). VERIFIED TAEVIS_13/30 + TAEMOD_45. |
| Billboard | 3 lines: mutation (small), name (big white, black stroke), rarity (coloured), "+$N/s" (green). VERIFIED TAEMOD_08, 31, 35. |

### A2. Eggs (thrown egg, growing egg, hatch, landing)
Cite: TAEMOD_15 rare blue, 21 diamond epic, 23/24/26 divine winged, 25/36/48 black spike growing egg, 27 diamond divine landing, 29/30 mythic red crown, 32 common olive, 34 mystery blob, 38 landing crater; TAECHASE_05, 06, 08, 09, 17, 18.
| Aspect | Rule |
|---|---|
| Shape | Stepped/voxel egg (pine-cone-like stacked tiers), **reads as an egg from every side**, shell tiers are visibly faceted blocks with studs. Higher rarities add geometry on top: Mythic = red egg with a **crown/horns of red spikes** (TAEMOD_29), Divine = **white egg with a pair of big stepped angel wings** (TAEMOD_23, 24, 26), Diamond = light-blue crystalline egg with shard cluster (TAEMOD_27), Rare = plain blue egg (TAEMOD_15), Common = olive-tan pine-cone egg (TAEMOD_32), Uncommon = grey-white pine-cone. VERIFIED. |
| Size | Thrown egg ~3-4 studs, **scale grows with the landing multiplier** (0.5x small, 6x half-screen, 37x fills the screen, TAECHASE_05-09). Growing egg in pen ~4-6 studs on a brown wooden disc (TAEVIS_06). |
| Colours | One body hue per rarity + 1 accent; Neon only for glow (hatch beam, crystal shards). Landing beam: white column, crater of tilted floor-coloured stud slabs (TAEMOD_38, TAEVIS_16). |
| Growing egg (pen) | A **black spiky blob egg** on a disc with a timer billboard ("10x 53m 15s") and a red arrow + "E Hatch" when ready (TAEMOD_25, 34, 36, 48; TAEVIS_15). Mystery egg shows an odds table. |
| Rarity read | colour + added geometry (crown, wings, crystals) + beam tint + label colour. Golden = gold flat recolour + sparkles; Rainbow = banded. |

### A3. Guardians / bosses / chaser
TAE's chaser is the **tsunami wave** (no creature) - TAECHASE_10-24; creature "bosses" only exist as limited statues (King Shark plinth) and the T-Rex thumbnail (TAEA_store_thumb2_trex_chase). Our guardians (creatures that chase) take their model language from TAE's **big pets + the thumbnail T-Rex** and the owner's guard file.
| Aspect | Rule |
|---|---|
| Proportions | Head 30-40 % of height, thick legs, wide stance, **mouth open with 2 rows of white block teeth + red mouth** (aggressive but cartoon), big angled eye blocks with white glint (T-Rex thumbnail eye is round + yellow; owner T-Rex/Cerberus use black bars). |
| Size | 15-40 studs (3-8x avatar); must out-size the 16-stud UFO (Scale Audit). Owner's guard ladder: 4 -> 40 studs (Owner-Animal-Models 2). |
| Colour | 2-3 colours + dark belly/claws + red mouth + white teeth; Neon for fire/ice/slime only. T-Rex thumbnail = orange body, darker orange stripes, cream belly, grey claws (TAEA_store_thumb2_trex_chase). |
| Surface/Motion | Studs everywhere; walk/idle animation (owner T-Rex Idle 122 kf / Walk 62 kf), screech telegraph. Wing/leg joints are separate hinged blocks. |

### A4. UFO (our hero object; no TAE equivalent - borrow King Shark statue + stall quality)
| Aspect | Rule |
|---|---|
| Shape | One strong silhouette (disc + dome) that can be read at 100 studs; tiers change **colour + trim + extra pieces** (fins, flame, ring), not the base silhouette. Chunky bevel-free blocks/cylinders, Studs on every part. |
| Size | ~16 studs wide, 4-5 studs of dome above the pilot; reads 3x avatar width. |
| Rarity/tier read | Trim colour + dome + light ring + engine glow (Neon only on lights/engine); top tier adds a swirl/halo. |

### A5. Stalls / machines (Weights, Trails, Fuse, Rewards chest, Speed upgrade)
Cite: TAEMOD_19 (two awning stalls, mats, ring), 03/44 (Fuse Machine), 20 (Hacker weight machine), 12/13 (King Shark red plinth), TAEVIS_09, TAEMAP_26.
- **Stall:** red counter + 2 corner posts + **5-stripe awning tilted forward (red/white, blue/white, green/white)** + pink/lilac studded **mat** + coloured **floor ring** with the stall name; a small voxel mascot behind the counter (TAEMOD_19). ~12-14 wide x 10 deep x 8-10 tall. VERIFIED.
- **Machines:** boxy console built of 6-10 blocks, 2-3 colours (blue body + grey pipes + white screen + magenta glowing base ring), a name label above with counter ("Fuse Machine 0/3", TAEMOD_44). Hacker weight = charcoal frame + neon-green "001 110" binary panels (TAEMOD_20). Floor mats/rings give each machine a coloured base. VERIFIED.
- **Plinth:** limited-pet statue on a **red stepped plinth with two stanchion posts + gold rope**, crown on the shark, name + countdown billboard (TAEMOD_12, 13). VERIFIED.

### A6. Trees
Cite: TAEMOD_31/40/43 area frames, TAEVIS_01, 08, 21, 47, MAP2_16, 17, 30, TAEMAP_17-21.
Stacked square tiers alternating two greens (7-8 tiers + visible 2-block trunk), snowy tiers white + ice blue, sakura pink blossom blocks + torii, desert/candy/sakura have their own hero props (see Visual Bible section 2/8). 10 parts, 10-16 tall, studs on all. **Density is the quality** (8-10 trees per 100 studs of lane). VERIFIED (older frames).

### A7. Rocks
2-3 offset purple slabs (wide low slab + smaller block + tiny cube), per-biome recolour (desert orange, snow white-blue, volcano brown), 4-7 wide, 2-4 tall (TAEVIS_46, 47). In zone borders: tilted stud slabs (crater). VERIFIED.

### A8. Fences / gate / equip pad / sign
Cite: TAEMOD_40 (fence corner, gate board, yellow EQUIP BEST pad), TAEMOD_22, TAEVIS_04, 05.
Fence = red-brown square posts every ~4 studs + 2 rails + X-brace panels at the gate; navy "Upgrade Pen" board on a thick post; **yellow floor pad "EQUIP BEST ANIMALS!"** (flat 0.2 plate); orange mailbox. One colour family (#8A4A32 base). VERIFIED.

### A9. Signs / leaderboards
Navy boards with white bold text + green/red price pill, billboards with black text stroke; leaderboards = tall grey-lilac stone slabs with stepped tops and a dark list inset (TAEMAP_25). Signs always on a thick post, never floating. VERIFIED (TAEMAP_25, TAEMOD_40).

---
## (b) What makes them look good - ranked principles
1. **Big and few > small and many.** Pets are 1-4x avatar and dominate the pen; every pet is a silhouette you can name from 40 studs (TAEMOD_17, 22, 41).
2. **One-glance silhouette per species** - wings, crest, spikes, plates, ears, crown are separate wedge/slab pieces that break the box outline (TAEMOD_01, 05, 43).
3. **Two to three flat colours, one dominant** + lighter belly + dark accent. No gradients, no outlines, no gloss (TAEMOD_02, 35).
4. **The eye recipe**: big black rectangle + one white square glint, set high and wide, no brows. It makes everything read cute and alive for 1/10 the cost of detail (TAEMOD_42, 47).
5. **Studs on every surface at one scale** - pets, eggs, stalls and floor share the same stud so everything feels like one toy set (TAEMOD_42, 43, 45).
6. **Rarity = size + silhouette extras + label colour** (+ mutation recolour); glow reserved for the moment of hatch/Divine (TAEMOD_08, 23, 29).
7. **Eggs scale with luck and gain geometry with rarity** (crown, wings, crystals) so a landing is readable before the label (TAEMOD_21, 24, 29).
8. **Every shop object has a coloured base**: mat + ring + awning stripes + name label; flat colour blocks of different hue next to lime floor (TAEMOD_19, 44).
9. **Colour harmony by complement**: purple/lilac/blue pets and stalls on lime floor, red frame walls, orange/yellow accents; max 3 hues per view (TAEMOD_22, 40).
10. **Props sit in a rhythm** (pens in a row, stalls in a row, trees on wall feet) - repetition and density do the work, no single detailed hero except the plinth statue (TAEMOD_12, 13).
11. **Motion is simple but present**: pen wander + leg swing, wing flap, bobbing arrows, egg wobble; no complex rigs (TAEMOD_45).
12. **Scale ladder by progression**: the further the zone, the bigger the animal/guardian, same style, so late game feels huge without a new look (TAEMOD_41 vs 35).

---
## (c) Gap table vs OUR models
Ours: screenshots `Models_Fixed5`, `Models_Guardians_6_8`, `UFO_vs_icon`, `Alien_vs_icon`, `AlienEgg_nest`, `V9_2_pen_walk_follow_pet`, `V8_11/12/13`; code `UfoModelBuilder.luau` (guardians, saucer, animals, eggs), `UfoWorldBuilder.luau` (props, stalls, fence). Studio was locked by another seat (`studio.lock` "modeler-guardian-meshes", 12:00) so **no new Studio captures** were taken; "we do" is from screenshots + code, marked.
Priority H/M/L. "Fits?" = fits our UFO/alien theme (Y = keep as is in spirit; adapt = same shape language, our theme).

### C1. Animals (57 species in `C.ANIMALS`; one row per shared issue, then per-zone notes)
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| ALL animals - eyes | Large black rect eye + white glint (20-25 % head width), no brows | small black cubes, ~15 % head width, no glint (V9_2, Models_Fixed5 ASSUMED from Look text "small black block eyes") | Eye = 1 black block 0.22 x head W, 0.28 x head H + 1 white 0.08 x head W glint at upper-inner corner (KeepColor), set 0.18 x head W from the head centre, 0.6 up the head | H | Y | TAEMOD_42, 47 |
| ALL animals - size | Common ~avatar (4-5), mid 6-10, big 15-30 | `A_SCALE` 1.25 x zone 1-1.6 x rarity 1-1.36 (Wobblechick ~5.5 by code but reads knee/hip height in V9_2 -> MEASURE) | Re-measure `GetExtentsSize` for 5 species; target Common 4.5-5.5, Uncommon 5-6, Rare 6-8, Epic 8-11, Legendary 11-16, Mythic 15-22, Secret 20-30 studs tall/long; widen the rarity ladder (Common 1.0 -> Secret 2.4 instead of 1.36) | H | Y | TAEMOD_02, 17, 41, 45 |
| ALL animals - silhouette | Wings/crest/spikes/ears as separate wedge slabs | box + 2-4 accessories; many read as "cube with legs" (Models_Fixed5 Honkzilla-ish ones fine, small ones plain) | Every species gets >= 2 non-box pieces (wedge ears, tail wedge, crest) + Epic+ 4; keep part caps 30/40/55 | H | Y | TAEMOD_01, 05, 43 |
| ALL animals - surface/colour | studs, 2-3 flat colours | Studs + 2-4 colours (matches) | keep; add lighter belly/inner-ear piece to every species lacking it (Look text lists it for most) | L | Y | TAEMOD_35 |
| Wobblechick (Farm Common) | cat/chicken-class pet, avatar size, big eye blocks | round yellow chick, tiny in pen (V9_2) | scale to 5 tall, head 40 %, eye recipe above, orange 2-block beak, red comb wedge; waddle tilt +-6 deg | H | Y (first pet seen by everyone) | TAEMOD_35, TAEVIS_06 |
| PuddlePiglet, ButtercupCalf, FluffleLamb (Farm C/U) | cow/pig/koala = box + ears, 2 tones | similar blocky (V9_2 calf looks right) | calf/lamb: add wedge ears + tail wedge; piglet snout 1 stud slab + 2 nostril blocks; size 5-6 | M | Y | TAEMOD_31, 35 |
| HoppityHare (Rare) | rare pets 6-8 tall with extra silhouette | long ears - ok | ears 40 % of body height, 2-tone inner ear; size 7 | M | Y | TAEMOD_03 |
| Honkling (Epic) | epic = 8-11, 3+ colours | baby Honkzilla in straw hat | keep hat (nice), size 9, add webbed foot wedges | M | Y (Honkzilla now backlog) | TAEMOD_08 |
| Zorblet (Farm Mythic, alien baby) | mythic = 15+ with unique silhouette | small lime alien (Alien_vs_icon style) | size 14-16, 2 antennae with Neon tips, magenta glinted eyes copy of Zorblax; this is our best-matching style - keep | M | Y | TAEMOD_29 (crown idea) |
| StarhoofPony (Farm Secret) | Pegasus mythic = wings + white/pink, ~6-7 tall | lilac pony, star hooves | add 2 big stepped wing slabs (Neon-edge optional), size 18-22; mane = stepped blocks | H | Y | TAEMOD_03, 45 |
| Forest: AcornSqueak, PricklePup (C); Hootlet (U); Fernfox (R); ToadstoolToad (E); GlimmerStag (L); MoonmossSprite (S) | same rules | similar blocky builders | per-species: squirrel tail = 3 stacked wedges (50 % of body height), hedgehog spikes = 8-10 wedge slabs, owl eyes = 2 big rect eyes with glint (owl TAEMOD_22 style), stag antlers = 2 x 3 stacked slabs with Neon tips, sprite = wings; sizes by ladder above | M | Y | TAEMOD_22 |
| Desert: DuneFennec (C), PricklyGecko (U), HumpyCamel (R), Scorpip (E), SunbeamSphinx (L), MirageJackal (M), SunstoneScarab (S) | same | Scorpip seen in Models_Fixed5 = thin low purple scorpion, small | scorpion body x1.8, claws 2x chunkier, heart tail tip bigger; fennec ears 60 % of head height; sphinx headdress 2-tone stepped; jackal see-through = Transparency 0.35 only on 2 parts (keeps studs) | M | Y | TAEMOD_05, 10 |
| Frozen: SnowballSeal, PebblePenguin (U), FlurryFox (R), MittensWalrus (E), AuroraOwl (L), GlacierMammoth (M), CrystalYeti (S) | same | similar | mammoth = elephant recipe (head + big ears + trunk blocks + 2 tusk wedges), size 14-18; yeti horns as ice-blue Neon-edge wedges; penguin scarf = 3 striped slabs | M | Y | TAEMOD_02, 42 |
| Dino: StompyTrike, PebbleRaptor (R), LeafyLongneck, SpikySteggo (E), RumbleRex (L), LavaPtero (M), MeteorRex (S) | trike/steg/T-Rex are huge pen-fillers with big eye blocks + plates | similar builders, probably smaller | Steggo plates = 8 big orange/rainbow wedge plates (TAEMOD_05 pattern), trike frill 3-tone, Rex size 20-26 with 2 rows of teeth + small arms; MeteorRex comet tail Neon | H | Y | TAEMOD_04, 05, 08, 41 |
| Lagoon (7) / Jungle (7) / Candy (7) wave 1 (BobberFrog ... SundaeSupreme) | same rules | wave-1 models just built per brief (<= 30/40/55 parts, 5.5 studs + Secret x1.2) | **raise size** to the ladder; keep colours per brief; check eye recipe; Jungle panther Neon eyes keep (good); Candy Secret sundae = tallest | M | Y | TAEMOD_17, 22 |
| Golden mutation | whole pet gold, flat (wyvern, lions) | `UfoPlot` PET_LOOK: 3-tone gold + sparkles (V9) | keep 3-tone; make eyes/mouth KeepColor (done); no extra change | L | Y | TAEMOD_01, 11 |
| Rainbow mutation | ruby/toxic/rainbow = flat recolour variants | shared 15 Hz hue loop | fine; keep | L | Y | TAEVIS_11 |
| Pen wander | big pets wander with leg swing | `UfoPetWalk` wander (done V9) | add wing flap / tail swing for winged species | L | Y | TAEMOD_45 |

### C2. Eggs
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| Egg_Farm / Forest / Desert / Frozen / Dino (stepped voxel egg, 8 tiers, 3 x 4 studs + pattern slabs) | stepped pine-cone egg, **egg grows with luck multiplier**, rarity adds geometry | stepped egg per zone + runtime rarity look (UfoEggLook), size via SizeX (CARRY_SCALE clamp 0.8-2.0) | keep base; per rarity add geometry: Rare+ small crystal shards, Epic crystal cluster on top, Legendary 4 gold spikes, Mythic **crown of 6 red wedge spikes**, Secret **wing pair** (2 stepped slabs, Neon edge) (UfoEggLook, runtime parts, <= 30 total) | H | Y | TAEMOD_21, 24, 29 |
| Egg_Lagoon / Jungle / Candy | zone colour per egg | wave-1 patterns (rings, stripes, sprinkles) | OK; keep; sprinkles slightly bigger (0.3) | L | Y | TAEMOD_15 |
| Egg_Alien (Mythic Farm, owner thumbnail) | divine/mythic = white/red hero egg | alien egg per owner thumbnail (AlienEgg_nest) | keep (owner art); crown/wings not needed - it already has its own look | L | Y | TAEMOD_29 |
| EggNest / pen disc | brown wooden disc | nest (AlienEgg_nest) | keep the nest; ensure a brown stud disc 4-5 across under growing eggs | L | Y | TAEVIS_06 |
| Growing egg (in pen) | **black spike blob + timer billboard + red arrow** | stepped egg w/ rarity look, timer billboard | optional: unhatched mystery state = dark egg with 8 wedge spikes (cheap tint + 8 slabs), shows hatching state clearly | M | adapt (alien: dark egg + green spikes) | TAEMOD_25, 34, 36 |
| Thrown/carried egg scale | grows with multiplier (37x fills screen) | SizeX scale clamp 0.8-2.0 + SHOUT Titan | raise carried clamp MAX 2.0 -> 3.0 for Giant+ so big eggs read as big (flight/landing FX only, not hitbox) | M | Y | TAECHASE_08, 09 |
| Landing crater | tilted floor-coloured stud slabs | exists (V8) | keep | L | Y | TAEMOD_38 |

### C3. Guardians
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| Zorblax (Farm alien, 33 tall, 80 parts) | big hero chaser, thumbnail T-Rex style: wide stance, mouth open | lime cube head, magenta glint eyes, jagged mouth, 4 long limbs (UFO_vs_icon: strong, matches owner icon) | **keep** - best model we have. Optional: thicken limb joints 15 %, add belly colour piece | L | Y | TAEA_store_thumb2 |
| Grumblehoot (owl, 19 tall) | big pets = chunky, big eye blocks | angry brows + small eyes (Models_Fixed5/6_8) | remove brows (TAE has none), replace with big rect eyes with glint; mouth = beak wedge; keep wings; Grumpy look via telegraph FX not brows | H | Y | TAEMOD_42, 47 |
| Sandswoop (vulture) | same | sunglasses/scarf idea ok | same eye note on the exposed eyes; scarf as 4 striped slabs; size 20 ok | M | Y | TAEMOD_01 |
| Blizzbeak (puffin) | same | white/navy chubby | head 40 %, eye recipe, icicle brows -> ice wedge crest instead (no brows) | M | Y | TAEMOD_02 |
| Screechasaurus (ptero) | T-Rex thumbnail: orange body, stripes, cream belly, teeth rows | orange ptero teal crest | add 2 rows of block teeth + darker stripes slabs; eye = rect + glint | M | Y | TAEA_store_thumb2 |
| Splashneck, Tigerfly, Lollibat (wave 1, 30-45 parts) | same | purple/green/pink guardians show **angry brows + red mouth** (Models_Guardians_6_8) | drop brows; eyes -> glint rect; Lollibat wings candy-stripe is good (keep), Tigerfly stripes good; +4 studs height each | M | Y | TAEMOD_43, 47 |

### C4. UFO tiers + skins
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| TinSaucer ("Alien Saucer", tier 1) | clean silhouette, 2-3 colours | black saucer, lime rim, green ring lights, open cockpit (UFO_vs_icon: reads well, matches owner icon) | keep; make the 12 light panels 15 % larger for read at distance | L | Y | UFO_vs_icon |
| ZippyDisc ... NovaMothership (tiers 2-6) | rarity via silhouette extras + colour | one silhouette, trim/dome/light colours first then parts (code comment) | add per tier a distinct extra: T2 two side fins, T3 gold star slabs, T4 flame wedge trail (Neon), T5 halo ring over the dome, T6 rainbow banded rim + 3 satellite mini-pods; keep <= 60 parts, scale 1.0 -> 1.25 | M | Y | TAEMOD_12 (plinth/crown idea) |
| 7 skins (Moonbeam ... BlackHole) | colour swaps on mutation-like logic | per-skin Looks only in config | build as recolour + 1 accessory each (not new meshes) | L | Y | - |

### C5. Stalls, machines, plinth, signs
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| SellStall (Hub) | red counter + striped awning + mat + ring + mascot | built V8 (red counter, 5-stripe green awning, lilac mat, ring); screenshot V8_11 | add a voxel mascot (Wobblechick) on the counter; vary awning colours across stalls (blue/white, red/white, green/white) | M | Y | TAEMOD_19 |
| Trainers (Speed treadmill, Thrust trainer; V9_2) | machine = blocks, 2-3 colours, mat + ring + label | black belt + white stripes + orange/blue frames (V9_2) | tier skin per upgrade, add coloured floor ring + name label; keep silhouette difference (treadmill vs rocket stand) | M | adapt | TAEMOD_44, 20 |
| Showcase plinth (V8_13) | red stepped plinth + 2 posts + gold rope + crown statue | built (V8) | add the gold rope + 2 stanchions + counter billboard; statue = the alien Zorblax or UFO tier statue | M | adapt | TAEMOD_12, 13 |
| Leaderboard slabs | grey-lilac stone slab, stepped top | built (V6/V8 lilac) | OK; check stud scale | L | Y | TAEMAP_25 |
| Signs / boards ("Unlock", "Upgrade ...") | navy board on thick post + green price pill | good (V9_2) | keep | L | Y | TAEMOD_40 |
| Podium | n/a | built V8 | keep | L | Y | - |

### C6. Trees, rocks, pens, walls
| model | TAE does | we do | fix | pri | fits? | frame |
|---|---|---|---|---|---|---|
| Stepped pine (`H.PROP.pine`) | 7-8 alternating-green tiers + 2-block trunk | built to recipe 8.1 (V9_2 trees fine) | keep; add a 2nd greens contrast (tiers alternate #99C463/#86AE56 - slightly more difference) | L | Y | TAEMOD_31 |
| Purple rock (`H.PROP.rock`) | 2-3 offset slabs | built | keep | L | Y | TAEMOD_31 |
| Zone props (hay, bush, log, mushroom, cactus, bones, snowman, ice, jungle, fern, palm, lily, lollipop, cupcake, cane, gumdrop) | stacked boxes, 2-3 colours, big landmarks 15-30 tall | built, <= 8 parts, 8 zones | add 1 hero landmark >= 20 tall per zone if missing (already in H.LANDMARK); raise density per Visual Bible | M | Y | MAP2_*, TAEVIS_19, 24, 36 |
| Pen fence (`H.fence`) | posts + 2 rails + X-braces + gate board + yellow pad | built (V8_12 vs TAEVIS05) | verify yellow EQUIP pad exists at each gate | M | Y | TAEMOD_40 |
| Hub walls | red face + grass lip | built | keep | L | Y | TAEVIS_22 |

---
## (d) Blender vs part-build, per category (we have Blender MCP -> FBX -> Open Cloud, alien pilot = 10 MeshParts, smooth, coloured in Studio, owner Studs MaterialVariant)
| Category | Recommendation | Why |
|---|---|---|
| Animals (57) | **Blender for Epic+ (about 20 species) and all with wings/tails/curved silhouettes; part-build for Common/Uncommon/Rare** | TAE's dragons/elephant read as one low-poly chunky mesh with facets; hand-stacked Parts can't make wedge-faceted wings cheaply. Keep 10-30 MeshParts per animal (one per colour region) so they can be recoloured for Golden/Rainbow and take Studs; reuse the alien pipeline. Commons are fine as blocks (cheap, 30 parts). |
| Eggs | **Part-build (current stepped tiers)** + add rarity geometry as small Part clusters at runtime | already in UfoEggLook; crown/wings/crystals are 6-10 wedge slabs, no mesh needed |
| Guardians | **Blender (mesh) for all 8**, keep the alien pattern | 33-80 parts of Parts hit the part cap; a 10-20 MeshPart guardian with welded hinges (wings) is cheaper and looks cleaner; reuse existing bone/hinge attrs |
| UFO tiers | **Hybrid: Blender hull per tier (1 MeshPart, smooth dome/rim) + Parts for lights, Seat, Neon** | the owner icon saucer is smooth; one clean hull mesh beats 12 cylinders |
| Stalls/machines | **Part-build** | blocky is the style, awning stripes recolour per stall, cheap, easy to retheme |
| Trees/rocks/props | **Part-build** (current kit) | density matters more than detail; Parts anchored + Studs |
| Fences/signs/plinth | **Part-build** | straight lines |
| Rule | Blender models: FBX with one mesh per colour region, origin at feet, scale 1 stud = 1 unit, <= 3k tris each, no textures (colour + Studs in Studio), `Studs` MaterialVariant on all, eyes/glow as separate Neon parts added in Studio. |

---
## Unknown / still to verify
- No dedicated "all pets" video found by YouTube search (results are Steal An Egg); TAE Secret/Prismatic Divine pets as full models not captured. Footage that would settle it: a Divine Index walk-through at 720p+.
- Exact TAE pet studs/tri count, eye size ratio at 1080p; sizes ASSUMED +-30 %.
- Wandering/walk-cycle details (leg swing amplitude) ASSUMED from 4-10 fps frames.
- Our current pet sizes: code says Wobblechick 5.5 tall, screenshot V9_2 reads smaller -> measure in Studio (read-only `GetExtentsSize` of ReplicatedStorage.UfoAssets.* when `studio.lock` is free; the lock was held by `modeler-guardian-meshes` at 12:00 so no captures were taken).
- Whether TAE mutation recolours keep eyes (VERIFIED eyes stay black on the gold wyvern/lions TAEMOD_01, 11).

## Frame index (new this round, `TAEMOD_nn_*`)
01 gold wyvern wings | 02 elephant + eye block | 03 pegasus + fuse machine + stalls | 04 triceratops + phoenix | 05 stegosaurus plates | 06 pen phoenix + blue egg hatch | 07 snake hatch | 08 prismatic pterodactyl hatch | 09 blue raptor | 10 ankylosaurus | 11 gold lions | 12 King Shark plinth | 13 King Shark podium + pens | 14 green dino hatch | 15 rare blue egg | 16 big blue egg hatch | 17 bats + elephant pen | 18 pen billboards | 19 stalls | 20 hacker weight machine | 21 diamond epic egg | 22 pens llama/tiger/kitsune | 23 winged egg ready | 24 divine egg 28x | 25 black growing egg 10x | 26 divine egg wave | 27 diamond divine landing | 28 Index cards | 29 mythic red crown egg | 30 mythic egg landing + King Shark | 31 pegasus + hawkfish pen | 32 common olive egg | 33 tutorial complete | 34 mystery egg blob | 35 Index cat/guinea pig/koala | 36 growing egg skip timer | 37 toxic pen | 38 landing crater | 39 weights window | 40 pens + elephant + equip pad | 41 giant red T-Rex legs (scale) | 42-48 crops: elephant head, wyvern head, fuse machine, pegasus scale, stall awning, triceratops head, black egg blob.
