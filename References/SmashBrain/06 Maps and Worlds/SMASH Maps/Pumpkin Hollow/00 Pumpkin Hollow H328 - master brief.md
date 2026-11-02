---
title: "Pumpkin Hollow H328: Halloween trick-or-treat neighborhood (master brief)"
tags: [map, halloween, brief, h328]
date: 2026-10-25
---
# Pumpkin Hollow H328: Halloween trick-or-treat neighborhood (master brief)

## 0. Owner's request (verbatim, 2026-10-25)
> "Use RAG and use the obsidian vault to its fullest extent. Deploying a lot of subagents for grading, quality, detail, and accuracy. I want you to make a Halloween trick or treating neighborhood, i want it to be much larger than the previous maps. Ensure nice background, make a custom figma skybox, make sure you dont just make simple shapes in figma ensure high quality art. Ensure you look at references. Model everything individually deploying subagents on everything. Make a super ultra detailed high quality Halloween neighborhood street map."

Must-haves:
- much larger than any existing map;
- a nice background, and a custom Figma skybox drawn as high-quality painted art (not simple shapes);
- references inspected;
- every model built individually by helper agents, with grading agents checking quality, detail and accuracy;
- ultra-detailed.

## 1. Files and owners
Everything lives in `Blender/Halloween328/<Group>/`. Each builder works only in its own folder.

| Group | Folder | Builder delivers |
|---|---|---|
| Plan/blockout | `Plan/` | `layout.json`, `plan_top.png` (made by the lead) |
| Ground and street | `Ground/` | terrain-like lawns/hill meshes, roads, curbs, sidewalks, driveways, crosswalks, alley, plaza, retaining walls, ramps, stairs, manholes, drains |
| Houses A | `HousesA/` | 6 unique houses HA1–HA6 |
| Houses B | `HousesB/` | 6 unique houses HB1–HB6 |
| Mansion and chapel | `Landmarks/` | crooked haunted mansion, chapel with steeple, barn and farm stand, mansion gate and iron fence |
| Cemetery and park | `CemeteryPark/` | tombstone set, mausoleum, cemetery gate arch, gazebo, festival stalls, hay maze, pumpkin patch pieces, corn maze walls |
| Street and yard kit | `StreetKit/` | streetlamps, power poles and wires, mailboxes, hydrants, fences, hedges, bins, cars, bikes, porch lanterns, benches, signposts without text |
| Halloween decor | `Decor/` | jack-o'-lanterns (8 carvings), pumpkin piles, inflatables, skeletons, giant spider and web, yard tombstones, ghosts, witch-crash, cauldron, luminarias, string lights, cobwebs, scarecrows |
| Nature and backdrop | `Nature/` | bare spooky trees, autumn trees, pines, bushes, leaf piles, corn rows, backdrop hills, tree-line silhouettes, water tower, distant house lights |
| Figma art | `Figma/` | 6-face painted skybox, window silhouettes and curtain decals, flat banner and poster art without text, leaf and dirt decals, particle sprites |
| Reviewers | `Review/` | graded reports per group against the references (the lead dispatches them) |
| Integration | `Integrate/` | the lead only, in Studio |

## 2. References: open these images with Read before modelling, and keep looking back
Folder: `SmashBrain/06 Maps and Worlds/References/halloween-neighborhood-20261025/`. The table of sources and licences is in `Blender/Halloween328/ref_tables.md`.

**Style target (stylised, "cozy-spooky"):**
- `stylized/s46_*`: purple slate haunted house. Chunky bevels, crooked walls that lean and bulge, curled witch-hat spire, warm amber windows with arched frames, pink-purple door, stone stair. **This is the house-modelling style for every house, pushed less on normal houses and fully on the mansion.**
- `stylized/s12_*`: haunted house on a mound with a giant moon, bats, dead tree with a face, wrought-iron fence and gate. Use it for the mansion hill and skybox composition.
- `stylized/s14_*`: night pumpkin patch, fence, tombstones, light shaft, ground fog, floating glow motes. Use it for the park and cemetery lighting.
- `stylized/s31_*`: dark brick haunted house, broken fence, dead trees, yellow-green window glow.
- Also: `s00`, `s05`, `s06`, `s47` (Victorian mansions); `s26`, `s27` (moon composition); `s57`, `s59`, `s61`, `s63` (tombstones and mausoleum); `s29`, `s30` (cartoon bats and ghosts, for particles).

**Real neighbourhood detail (photos):**
- **Porches and houses:** `c00` colonial porch, `c06` door with pumpkins on the steps, `c20` Victorian farmhouse porch with webs and a power pole, `c11` cottage with a picket fence, skeletons and leaves.
- **Yard decor:** `c23` giant spider on a brick ranch with tombstones on a leafy lawn, `c12` yard monsters, `c38` and `c54` yard graveyards, `c02` scarecrow and corn stalks, `c24` hay bales and pumpkin piles, `c03` glowing inflatable pumpkins.
- **Night mood:** `c30` skull-arch house in purple and red light, `c35` inflatables at night, `c36` luminaria bags along the path, `c43` purple string lights, `c70` purple-lit house with a crowd, `c37` trick-or-treaters on the street, `c25` picket fence and torches at night.
- **Jack-o'-lanterns:** `c76`–`c83` carving variety.
- **Haunted attraction:** `c107` corn-stalk entrance.

## 3. Vision in one paragraph
A whole American suburb on Halloween night, at about 3.8× Metropolis's area. A wide main street (Maple Hollow Road) of lit, decorated houses runs west from the Festival Park to the foot of Mansion Hill, where a crooked three-storey haunted mansion with a twisted spire towers over everything. A huge orange-white moon hangs low behind it. A cross street (Raven Court) crosses at a four-way stop, the central fight pocket. North it ends in a cul-de-sac of five houses; south it ends at the arched gate of Old Hollow Cemetery. Behind the houses are a back alley, a crooked old chapel with a steeple, a red barn with a corn maze, and the cemetery. Every porch glows amber, jack-o'-lanterns line the steps, string lights sag between eaves, and fog pools in the lawns. Purple, teal and orange light paints the night, and a dark ring of bare forest and hills with distant lights sits under a painted skybox. **Stylised but detailed:** crooked, chunky, beveled shapes, hand-painted-feeling PBR, never blocky Roblox parts.

## 4. Coordinates and scale
- Local map coordinates, Roblox axes: +X east, +Z south, Y up. Builders use Blender axes (X = Roblox X, Y = -Roblox Z, Z = Roblox Y). 1 Blender unit = 1 stud.
- The integrator applies **MapOffset** (planned `(0, 0, 6000)`, checked in Studio before use).
- **Street top Y = 3.0.** Sidewalks are +0.5 (curb 0.5 high). Lawns sit at Y 3.6, with gentle rolls of ±1.5.
- R6 character about 5 studs. Storey 12 studs. Door 7.5 × 4 studs. Porch deck 1.5–3 studs above the lawn, with 3–4 steps.
- **Bounds:** X -400..400, Z -362..300 (about 530k studs²; north bound extended 2026-10-25 for the cul-de-sac). The edge is the plain animated ForceField energy barrier (owner rule 2026-10-10). Beyond it sits the backdrop (section 9). **No void anywhere.**

| Zone | Centre (local) | Size | Notes |
|---|---|---|---|
| Maple Hollow Rd | z 0, x -250..262 | road 30 + 2× sidewalk 8 + 4 grass verge | parked cars, streetlamps every 44 studs, alternating sides |
| Raven Ct | x 60, z -250..250 | road 26 + sidewalks 7 | |
| Crossroads | (60, 0) | 80 × 80 | 4-way stop, crosswalk stripes, pumpkin-stand island at the NE corner, central fight pocket |
| Cul-de-sac | (60, -250) | r 46 bulb | centre island with a dead tree, leaf pile and inflatables; 5 houses |
| North Alley | z -190, x -300..250 | 12 wide | garages, fences, bins, power lines |
| Mansion Hill | (335, -10) | 130 × 200, top Y 21 | the mansion; switchback ramp plus stair from the TurnAround; iron fence and gate |
| TurnAround | (262, 0) | r 32 | |
| Festival Park | (-325, 10) | 150 × 320 | pumpkin patch, gazebo, hay mini-maze, stalls, bonfire pit, string lights |
| Old Hollow Cemetery | (255, 215) | 290 × 170 | crooked fence, arched gate at Raven Ct's south end, mausoleum, 60+ tombstones, dead trees |
| Corn Maze and farm | (-110, 225) | 280 × 150 | red barn, farm stand, corn maze (walls 9 tall, 3 entrances), scarecrows |
| Chapel | (-150, -250) | 140 × 90 | crooked chapel with a steeple, small churchyard |

Lots: 21 houses. Main street: 8 north lots (front faces +Z, centre z -78) and 8 south lots (front faces -Z, centre z +78) at x = -222, -168, -114, -60, -6, 116, 170, 224. Each lot is 52 × 100: front lawn 22, house footprint up to 40 × 38, backyard. The cul-de-sac has 5 lots facing the bulb. The exact list is `Plan/layout.json` (house type, colour variant 0–2, mirror flag, decor set 0–5).

Spawns (8, players + 2): (40,-35), (80,35), (-300,10), (60,-200), (60,250), (250,0), (-150,225), (-140,-230). Keep 12 studs of open ground around each.

**Sight lines (the acceptance renders and screenshots):**
- **V1:** crossroads spawn (40, 5.5, -35) looking east down Maple Hollow Rd. The mansion and the moon close the vista.
- **V2:** from the mansion gate (318, 26, -10) looking west down the whole street (moved from 300 on 2026-10-25, after the pad was narrowed).
- **V3:** Festival Park (-300, 6, 10) looking east.
- **V4:** cul-de-sac (60, 6, -250) looking south down Raven Ct to the cemetery gate.
- **V5:** cemetery interior (240, 6, 220) looking north-east.

## 5. Art direction
**Mood words:** cozy-spooky, festive, crooked, glowing, foggy, autumn, storybook. Fun for kids, eerie at the edges. Not gory.

**Colour script:**

| Role | Hex | Use |
|---|---|---|
| Night sky top | `#0E1230` | skybox zenith |
| Sky horizon glow | `#3A2A5C` → `#7A4A6A` | skybox horizon band behind the mansion |
| Moon | `#FFE9B8`, halo `#FFB866` | skybox |
| Fog | `#3B4366` (cool violet-blue) | Atmosphere and low fog |
| Window/porch glow | `#FFB347` (amber) | windows, porch lights, jack-o'-lanterns `#FF8A1F` |
| Accent purple | `#8A4FFF` | string lights, some porch bulbs, inflatable glows |
| Accent green | `#7CFF6B` | sparing: cauldron, witch-house lights, 2–3 houses only |
| Slate roof | `#3E3A55` / `#2E2B40` | shingles |
| Siding palette (instance tint) | `#C9B9A0` cream, `#7F8F9A` grey-blue, `#6B4E6E` plum, `#B0705A` brick, `#4F6B5A` sage, `#D8D0C0` white, `#8A6A3F` mustard | house walls |
| Trim | `#EDE6D6` / `#2A2430` | window frames, fascia |
| Asphalt | `#2B2C30` | roads |
| Concrete | `#7A7670` | sidewalks |
| Lawn | `#3A4A2C` with leaf litter `#8A4A1C`, `#B5651D`, `#6E2B1A` | lawns |
| Autumn leaves | `#D9661A`, `#B23A1A`, `#E3A72F` | trees |

**Shape language:**
- Normal houses are 5–12% crooked (corrected 2026-10-25 to match BUILDER_COMMON): a slight lean, a sagging ridge, uneven eaves, chunky trims, deep window reveals, beveled everything.
- The mansion is fully crooked: a twisted witch-hat spire, a leaning turret, balconies, a widow's walk and a broken shutter.
- Trees are gnarled with spiral trunks. Fences are uneven.

**Not blocky (owner rule):**
- Every visible object is a real modelled mesh with bevels, thickness and layered detail: siding boards, shingles in rows, window muntins, porch columns with bases and capitals, railings with balusters.
- No default Roblox parts in the visual layer.

## 6. Materials (PBR from Python/PIL, like `Blender/HoJ187/pbr_gen.py`; 1024 px for large surfaces, 512 px for props)
Shared keys. Names must match across builders.

| Key | Description |
|---|---|
| `SidingLap` | horizontal lap boards; **colour map near-white**, so the integrator tints each instance with `SurfaceAppearance.Color` / `MeshPart.Color`; normal and roughness carry board edges and grain |
| `SidingShake` | cedar shake shingles, near-white tint base |
| `Brick` | red-brown brick with mortar (baked colour) |
| `Stone` | fieldstone foundations and chimneys |
| `Shingle` | asphalt/slate roof shingles in rows, slate purple |
| `TrimPaint` | smooth painted wood, near-white (tinted) |
| `WoodDeck` | porch boards, worn |
| `WoodOld` | weathered grey wood (fences, barn, maze stalls) |
| `GlassWindow` | dark glass. The glow comes from a separate interior card with a Figma silhouette/curtain texture plus Neon/emissive. |
| `Asphalt` | road with cracks and patches; separate stripe meshes, yellow and white paint |
| `Concrete` | sidewalk slabs with seams and cracks |
| `Lawn` | grass with fallen-leaf litter |
| `Dirt` | paths, pumpkin patch |
| `IronBlack` | wrought iron |
| `PumpkinSkin` | orange ribbed skin |
| `Hay` | hay bales and straw |
| `Bark` | dark gnarled bark |
| `Leaves` | autumn foliage clusters (alpha cutout allowed for leaf cards) |
| `GraveStone` | mossy grey tombstone stone |
| `CarPaint` | car bodies (tinted) |

**Moderation (account had a ToS warning):** no text, letters, numbers, logos, URLs, handles or brands in any texture. House numbers are shapes only (plaques with no digits). Signs are pictograms only (a pumpkin, a bat, an arrow).

## 7. Lighting (integrator; summary)
- Zone lighting while inside the map: ClockTime about 0.5 (night).
- Ambient `#1A1D33`, OutdoorAmbient `#2A2F52`, Brightness 1.2, EnvironmentDiffuseScale 0.35, EnvironmentSpecularScale 0.5.
- Atmosphere: Density 0.38, Offset 0.15, Color `#3B4366`, Decay `#5B3A6A`, Glare 0.2, Haze 1.6.
- ColorCorrection: Saturation 0.1, Contrast 0.12, TintColor `#E6E0FF`. Bloom: Intensity 0.6, Size 24, Threshold 1.6.
- Moonlight is a cool directional light (the sun object set as the moon) from the east, low.
- **Light budget:** at most 60 Light objects (at most 6 shadowed). Porch lights use PointLights. Window glow uses emissive cards, not lights, to save budget. Streetlamps are SpotLights.
- **Non-mesh VFX:** low fog banks (particles), glow motes, falling leaves, bats circling the mansion, cauldron bubbles, bonfire, candle flicker in jack-o'-lanterns. Rules: [VFX and animation compliance checklist](../../../14%20Studio%20Production/Workflows/VFX%20and%20animation%20compliance%20checklist.md).
- **Characters must stay readable** (`Dark-map character separation without glowing avatars`).

## 8. Skybox (Figma, high quality)
Six 1024² faces (Bk, Dn, Ft, Lf, Rt, Up) that fold into a seamless cube. They are painted, not flat-shaped:
- a huge textured moon with craters and a soft halo, east and low;
- layered moonlit cloud banks with rim light;
- a gradient night with stars of varying size and a faint Milky Way band;
- a warm horizon glow behind the mansion;
- distant silhouettes painted into the lowest band (rolling hills, pine and bare-tree treelines, a church steeple, faint town window lights);
- a few bats near the moon.

Seams must match across the edges. No text or logos. The lead uploads, checks every face from a rooftop, and fixes seams.

**Flat art status (2026-10-25):** done as files in `Blender/Halloween328/Figma/FlatArt/out/`. The set is window interior cards, stained glass, festival boards, bunting, poster, garage decoration, leaf, chalk and puddle decals, and particle sprites. The README lists uses and sizes. Figma: https://www.figma.com/design/bxukzwaqjkSxE4OSOSYfVT.

## 9. Background (no void)
Beyond the barrier there are three depth layers of meshes before the skybox:
1. 20–60 studs out: dense bare and pine treeline meshes, fence remains, a few houses with lit windows.
2. 100–300 studs out: rolling hill meshes with tree silhouettes and the water tower.
3. 500+ studs out: mountain or hill cards.

Fog sells the depth. The skybox horizon must sit at or below the backdrop line.

## 10. Hard rules (any violation is a failed build)
1. **Blender headless only:** `"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python <script> -- <args>`. Pin to E-cores if it crashes (see `Blender/GL326Head/run.cmd`). Never use the live Blender MCP. Never touch Roblox Studio. Never kill processes by image name. Work only in your own folder.
2. **Export:**
   - FBX, mesh only, `axis_forward='-Z'`, `axis_up='Y'`, `path_mode='COPY'`, `embed_textures=True`.
   - Map pieces at world (local-map) position; reusable props and houses at the origin with the base centre at (0,0,0) and the front facing **-Y in Blender (= +Z Roblox)**. The integrator places instances from `layout.json`.
   - Objects split by material, named `H328_<Group>_<Thing>_<MatKey>`.
   - At most 10k triangles per object, 20k for landmarks.
3. **Normals:** recalculate outward, give sheets real thickness, preview with backface culling on.
4. **No z-fighting:** run `Blender/HoJ187/zfight_check.py`, target 0 ZFIGHT and 0 NEAR. Touching objects penetrate by at least 0.05.
5. **Truth sizes:** run `Blender/Metro186/tools/fbx_truth.py`, which writes `out/truth.json`. The importer brings things in at 100× scale and turned 180° in yaw per mesh; the integrator fixes both.
6. **Collision JSON** for walkable and blocking things: boxes `{name, centre, size, ry, pitch}`. Visual meshes are CanCollide false. House interiors are not enterable: block the doors. Porches and steps are walkable, with ramp boxes on steps. Fences block. Small props don't collide.
7. **Moderation:** see section 6.
8. **Reference-first:** read `SmashBrain/14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`. Render previews (front, 3/4, back, close-up, 20-stud view), put them **side by side with the named references** in `out/compare_*.png`, iterate, and write an honest `out/SELF_GRADE.md`.
9. **Hair, characters, mesh VFX:** none. Physical props are meshes; effects are non-mesh (the integrator's job).
10. **Deliverables per group:**
    - `out/<Group>.fbx` (or several, each under 50 MB);
    - `out/manifest.json`: object, size, tris, material key, intended Roblox material, tintable flag, CastShadow, role;
    - `out/truth.json`, `out/collision.json`, the zfight report, renders and comparisons;
    - `out/SELF_GRADE.md`;
    - `README.md` with the scripts used.

## 11. Budgets (whole map)
- **Triangles:** at most 1.2M visible counting instances; at most 450k unique.
- **Houses:** at most 22k triangles each (split into 6–14 objects).
- **Mansion:** at most 60k. Chapel and barn: at most 25k each.
- **Props:** at most 3k each. Hero props (giant spider, inflatables, cars): at most 6k.
- **MeshParts:** at most 1,600 instances. Unique meshes: at most 400.
- **Textures:** at most 40 shared sets.
- **Lights:** at most 60, at most 6 shadowed.
- **Particle emitters:** at most 80. Live particles at most 3,000 at max quality, halved on low.
- **Sounds:** at most 16 looping (wind, distant howl, crickets, porch music box, bonfire).
- **Performance:** 60 fps on a mid PC at max graphics with 6 fighters in the crossroads. The world stays loaded (Persistent), per the owner rule.

## 12. Production plan
- **A.** Each builder reads this brief, the references and the vault notes (section 14), and runs the RAG queries in their chapter.
- **B.** Builders build in parallel (Ground, HousesA, HousesB, Landmarks, CemeteryPark, StreetKit, Decor, Nature, Figma). Reviewers grade each group against the references. Builders fix until reviewers pass.
- **C.** The lead merges the import bundles and imports to Studio (second-Studio route if the Import Preview goes blank), then rebuilds with `CreateMeshPartAsync` per `06 Maps and Worlds/SMASH Maps/Batcave/Integration 322.md`, places instances from `layout.json`, and applies tints, collision, spawns, barrier, lighting, VFX and sound.
- **D.** The lead does a Play test, screenshots V1–V5 next to the references, and runs a performance census. A final independent review, then owner review.

## 13. Acceptance
1. The V1–V5 screenshots look like a lush Halloween neighbourhood at night that matches the reference mood: amber porches, jack-o'-lanterns, fog, the moon behind the crooked mansion, and no void.
2. Every group passes its reviewer at at least 8/10, with evidence images.
3. 0 ZFIGHT / 0 NEAR, no back-face holes, and the whole map is walkable without falling out.
4. Characters are readable everywhere; no blinding white.
5. 60 fps target; budgets met.
6. The owner says it's great.

## 14. Vault notes to read (use the vault and RAG to the fullest)
RAG: `python Tools/StudioKnowledge/knowledge.py --query "<terms>" --limit 8 --any-term`.

- **General:** `99 Vault Administration/Rules/Owner preferences.md`; `05 Models and Materials/Production Guides/Blender pipeline.md`; `13 Tools and Plugins/Production Guides/Importing into Studio.md`; `11 UI and UX/Production Guides/Figma textures and moderation.md`; `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`; `06 Maps and Worlds/SMASH Maps/Map placement and loading.md`; `06 Maps and Worlds/SMASH Maps/Batcave/00 Batcave 322 - master brief.md` (the previous big map, for its process and lessons).
- **Track N (maps and lighting):** `06 Maps and Worlds/Claude Research/Arena Maps Lighting/INDEX.md`, especially:
  - `01` arena size;
  - `05` sightlines;
  - `08` lanes and chokepoints;
  - `09` spawn safety;
  - `13` landmarks;
  - `16` spatial composition;
  - `33` hero-versus-background contrast;
  - `39` atmosphere recipes;
  - `40` sky and skybox;
  - `58` modular kits;
  - `70` map review checklist.
- **Track O (modelling):** `05 Models and Materials/Claude Research/Stylized Modeling Texturing/INDEX.md`, especially:
  - `19`–`25` silhouette, shape language, bevels;
  - `33`–`40` texturing and palette;
  - `56` modular building kit;
  - `58` reference matching;
  - `66` Valve readability;
  - `72` export checklist;
  - `73` Blender MCP prompt pack (adapt it for headless use).
- **Track D (VFX):** for the lead.
- **Track E:** `29` anti-AI-look checklist, for the Figma builder.

Related: [Maps](../INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Batcave 322 brief](../Batcave/00%20Batcave%20322%20-%20master%20brief.md) · [Track N](../../Claude%20Research/Arena%20Maps%20Lighting/INDEX.md) · [Track O](../../../05%20Models%20and%20Materials/Claude%20Research/Stylized%20Modeling%20Texturing/INDEX.md)
- 2026-10-25 (lead ruling): mansion re-massed taller. Tower walls to about 70, curl tip at about 92–96, skyline about 40 → 55 → 90, silhouette height:width at least 1.5. Reason: Mansion review 6.4 (it read as a squat box from 150–400 studs).
- 2026-10-25 (lead ruling): **whole-map triangle budget split per group.** Totals count every placed instance; the cap is raised from 1.2M to 1.8M because meshes are shared across instances and Roblox simplifies distant meshes automatically. It will be confirmed with a Studio performance capture before sign-off.

  | Group | Budget |
  |---|---|
  | Houses (21 × 22k) | 460k |
  | Ground | 135k |
  | Landmarks (mansion, chapel, barn and small pieces) | 130k |
  | StreetKit | 300k |
  | Decor | 21 lots × at most 15k = 315k (core tier; extras optional) |
  | Nature (including the backdrop) | 300k |
  | CemeteryPark | 160k |
- 2026-10-25 (lead ruling, recorded after the Ground r2 review): the mansion pad is narrowed to x 314.5–390, the mansion gate moves to (315, -10), the mansion origin is (322, 21, -10), and V2 moves to (318, 26, -10). `Plan/layout.json` is updated to match. Ground r2 scored 6.8 (FAIL): the far-ring leaf patches have hard edges, and the model is 2.9k triangles over its 135k budget.
- 2026-10-25 (lead ruling): spawn (60,250) moves to (60,268) to clear the cemetery gate opening. The CemeteryPark builder flagged it. CemeteryPark placed core must fit 160k, so the fence run (about 105k now) has to be thinned; that is part of the review fix list.
- 2026-10-25 (lead ruling): the chapel steeple moves to (-150, -248), so the chapel rear stays inside its zone. Texture keys: the shared `Stone` key stays the HousesA/Mansion map; ChapelBarn's repainted stone becomes key `StoneField` at integration, unless the reviewer finds it clearly better, in which case it replaces `Stone` everywhere.
- 2026-10-25 (lead ruling, after Mansion r2 at 7.4): the curl top at about 97 and the vane at 101.5 are accepted, and layout.json is updated. The mansion fence segment is capped at about 900 triangles so the Landmarks budget of 130k holds.
- 2026-10-25 (lead ruling, after ChapelBarn r2 at 6.0): the Landmarks 130k placed budget is split: ChapelBarn at most 60k placed (wall copies included), mansion plus gate and fence about 70k. Shared `Stone` = ChapelBarn's repainted map after one fix pass, which supersedes the earlier StoneField line.
- 2026-10-25 (lead ruling, after HousesA r2): crookedness for normal houses is 5–12% and must be visible in renders, not only in code. Collision must follow the visible mesh. No invisible guard walls or slabs more than about 1 stud outside or above visible geometry; remove porch and roof guard walls. Roof standing is allowed in this fighter.
- 2026-10-25 (owner request): **flickering lights in some lit windows, and ghosts rarely drifting past windows.**
  - **Builders:** export per-window anchors (BUILDER_COMMON §13).
  - **Figma:** ghost sprites `ghost_pass_A`, `ghost_pass_B` and `ghost_peek` (FlatArt).
  - **Runtime:** `Integrate/lua/window_fx_setup.lua` (Edit-time panels: about 22% of lit windows flicker; about 12% may show a ghost, about 40% on the mansion) and `Integrate/lua/window_fx.client.luau` (a client LocalScript).
  - **How it works:** a SurfaceGui panel just in front of the glow card holds a "Dim" frame for stutter bursts every 5–16 s, and a ghost image clipped to the window.
  - **Ghost timing:** one ghost sighting every 35–90 s per player, only in view at 25–120 studs, with a 20% peek-from-the-sill variant. The room light stutters as the ghost passes.
  - **Limits:** non-mesh, no Light objects. Both scripts compile in Studio. The runtime look is untested until the map is integrated and the ghost sprites are uploaded.
- 2026-10-25 (owner correction): the window ghosts are **dark silhouettes** against the lit room, with eye holes letting the light through, not glowing figures. Sprites: `Figma/FlatArt/out/particles/ghost_sil_{A,A_flip,B,B_flip,peek}_512.png`. Script tint is (24,14,20) at ImageTransparency 0.1. This supersedes the glowing-tint line above.
- 2026-10-25 (owner: "taking too long"): **the review loop is capped.** The fix round now in progress is the last full round. After it, a group is accepted at 7.5 or above with no blocker: collision, letter shapes, budget or faceting. Studio integration starts now in parallel: ground, street kit, decor, skybox and lighting go in first, with grey stand-ins for houses still in fixes, which are swapped for the final FBX as each group clears.
- 2026-10-25 (lead rulings at integration): the MeshPart cap is raised from 1,600 to 2,200 for this map (about 2,000 core; repeated props share mesh assets; extras off by default). Spawn (-140,-230) moves to (-110,-235) to clear the chapel steps by 23 studs. The cul-de-sac house overhangs of 2–8 studs past their lots are accepted. The compiler's landmark placements and deterministic tint palette are accepted (Integrate/build). HA3, HB1 and HB3 (and HB5 if it has no blocker) are integrated below the 7.5 bar for a playable version, to be polished and swapped later.
