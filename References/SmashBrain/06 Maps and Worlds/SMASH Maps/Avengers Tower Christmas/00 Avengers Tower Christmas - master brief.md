---
title: "Avengers Tower Christmas X329: master brief"
tags: [map, christmas, avengers, brief, x329]
date: 2026-10-25
status: pre-production draft (research and plan only; no models built)
---
# Avengers Tower Christmas X329: master brief

Related: [Maps](../INDEX.md) · [References and lessons](../../../91%20Shared%20References/Reference%20Collections/Avengers%20Tower%20Christmas%20references.md) · [Sources](../../References/avengers-tower-christmas-20261025/SOURCES.md) · [Pumpkin Hollow H328 brief (previous map, its process and rules)](../Pumpkin%20Hollow/00%20Pumpkin%20Hollow%20H328%20-%20master%20brief.md) · [Watchtower](../Watchtower.md) · [Metropolis](../Metropolis.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

## 0. Owner's request (verbatim, 2026-10-25)
> "make a perfect avengers tower map, but christmas themed. Large christmas tree in the center, VFX glistening effects on the ornaments and the star, perfectly shaped model."

**Timing.** Building starts **after the Halloween map (H328) is integrated**. This brief is research and plan only. No models, Studio or Blender work has been done.

**Owner rules that bind this map** (from [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), newest wins):
- **High detail, not simple shapes.** No part-built blocks. Real modelled meshes with bevels and layered detail (2026-10-10, 2026-10-11).
- **Zero faceting.** Every curved surface is smooth and sculpted: 24+ segments, shade smooth, weighted normals. Reviewers zoom into crops (2026-10-11).
- **VFX.** Spatial non-mesh only: ParticleEmitters, Beams, Trails, flipbooks. Physical things (ornaments, bulbs, the star body) are meshes (2026-10-17).
- **No text, letters or digits in any texture, and no letter-shaped geometry.** The account had a ToS warning. The [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md) say real IP is allowed, but this map renders **no "A" logo and no lettering**.
- **No "AI-look" UI.** No rounded rectangle with a thin glowing outline and corner glints (2026-10-25). It applies to any Figma flat art made for this map.
- **No blinding white or heavy bloom**, and characters stay readable.
- **Map edge** is a plain animated ForceField barrier. No void anywhere. Everything stays loaded.
- **The pipeline was too slow on Halloween** (2026-10-25). So: ship playable early, polish in place, use a capped review (section 13).

## 1. The concept and why
**Fight space: the Avengers Tower podium sky-plaza at Christmas.** The fight happens on the snowy roof of the tower's MetLife-style podium, high above Midtown at night. The giant tree stands on a round island in the centre, ringed by a sunken ice-rink ring. The Avengers Tower rises right behind it, close enough to fill the sky. Its curved spine, crown fin, cantilevered top pad and emblem ring are all in view.

Around the tree:
- a two-storey **glass lounge and bar** sits at the tower's foot;
- two **snowy terraces** (+12) sit on the west and east;
- a playable **Quinjet pad** disc (+34) cantilevers off the tower's west face;
- a **snow garden** lies to the south.

**Why this layout, not "fight on top of the tower":**
1. **The tree is the centrepiece and readable from everywhere.** It sits at (0,0), the geometric centre. Every spawn faces it, and the sunken rink ring draws a bold circle around it in every overhead and third-person view. The star is the brightest point on the map, as in [b02](../../References/avengers-tower-christmas-20261025/trees/b02_rockefeller_tree_closeup_2018.jpg).
2. **"Perfect Avengers Tower" means seeing the tower.** If players stand on the crown, they never see its silhouette, the curved spine and the cantilevered disc ([a02](../../References/avengers-tower-christmas-20261025/tower/a02_sf_the_avengers_tower.jpg)). From the podium, the whole iconic shape is the backdrop of every northward fight.
3. **It copies the strongest reference composition:** a giant lit tree centred in front of a dark skyscraper ([b01](../../References/avengers-tower-christmas-20261025/trees/b01_rockefeller_tree_2011.jpg), [b05](../../References/avengers-tower-christmas-20261025/trees/b05_rockefeller_tree_2023_wide.jpg)). The ice-rink ring echoes Rockefeller's lower plaza.
4. **The landing pad is still playable.** The Quinjet pad is the top fight plane, built in the MCU pad vocabulary ([a01](../../References/avengers-tower-christmas-20261025/tower/a01_sf_avengers_tower_001.jpg)). The real top pad stays on the silhouette at y 255.
5. **The tree stays open to the sky.** A tree under an atrium roof shrinks visually and fights the structure ([b08](../../References/avengers-tower-christmas-20261025/trees/b08_kyoto_station_atrium_tree.jpg)). Open sky also keeps juggles and knockback free (Track N 07).

The alternative (fighting on a scaled-up crown pad at the top) is offered to the owner as a closed choice (section 15).

**Mood words:** cozy, festive, heroic, crisp, sparkling, snowy, warm windows against a cool night. Stylised high-detail PBR in the cozy-diorama snow language ([c05](../../References/avengers-tower-christmas-20261025/stylized/c05_sf_christmas_diorama.jpg), [c06](../../References/avengers-tower-christmas-20261025/stylized/c06_sf_christmas_ball.jpg)). Never low-poly ([c03](../../References/avengers-tower-christmas-20261025/stylized/c03_sf_winter_scene.jpg) is the anti-reference).

## 2. Files and owners: 6 builder groups plus Figma (Halloween had 11)
Everything lives in `Blender/AvengersXmas329/<Group>/`. Each builder works only in its own folder.

| Group | Folder | Builder delivers |
|---|---|---|
| Plan | `Plan/` | `layout.json`, `plan_top.png`, `make_layout.py` (lead, **drafted**) |
| Common kit | `Common/` | lead, before builders start: shared PBR set (section 7), `xmas_lib.py` (snow cap and drift generator, bead-light string along a curve, catenary, rail and baluster helpers, built on `Blender/props_lib.py`), the BUILDER_COMMON for X329 |
| Tower shell | `Tower/` | upper tower (glass core, W and E spines, crown, fin, top pad and its rail, emblem ring with wreath, spine light strings, ledge snow) and the podium facade below the parapet |
| Plaza | `Plaza/` | deck, rink ring, tree island planter, stairs and ramps, parapet with glass balustrade and snow, W/E terraces, the playable **Quinjet pad** and its stair and bridge, all world collision |
| Lounge | `Lounge/` | two-storey glass lounge: shell, glass, frost-edge panels, bar, mezzanine, roof terrace, interior props, a small interior tree (shares HeroTree's ornament meshes) |
| Hero tree | `HeroTree/` | trunk, bough tiers, snow clumps, ~300 ornaments, ~2,500 bulbs, garland ribbon, the star; **ornament and star anchor data for VFX** |
| Decor kit | `DecorKit/` | shared props placed many times: gift set and stacks, snowmen, lamp posts, benches, topiary planters with fairy lights, wreaths, garland ropes, light catenaries, snow drifts, icicle strips, cocoa kiosk, fairy-light pergola, giant plaza baubles, wire reindeer light sculptures |
| Skyline | `Skyline/` | backdrop kit: 12 building modules, 3 generic landmark spires, rooftop water tanks, far-ring simplified blocks, placement JSON |
| Figma | `Figma/` | 6-face painted skybox, window emissive atlases, gift-wrap patterns, frost vignette, VFX sprite sheet (section 10) |
| Reviewers | `Review/` | one graded report per group per round (the lead dispatches them) |
| Integration | `Integrate/` | the lead only, in Studio |

## 3. Coordinates, scale and planes
- Local map coordinates in Roblox axes: +X east, +Z south, Y up. Blender: X = Roblox X, Y = −Roblox Z, Z = Roblox Y. 1 unit = 1 stud.
- **Deck top Y = 3.0.** R6 is about 5 studs tall. Jump apex is 10.4. Sprint is 26 studs/s. Zip/grapple reach is 50.
- **Proposed MapOffset (6000, 900, 6000).** That slot is free in [Map placement and loading](../Map%20placement%20and%20loading.md). The +900 lifts the podium above the skyline streets. The integrator checks it in Studio before use. If the offset carries Y, scripts that assume Y 0 must add it, as Watchtower uses `DeckElevation`.
- **Bounds:** an elongated chamfered octagon, the shape of the MetLife slab roof ([a04](../../References/avengers-tower-christmas-20261025/tower/a04_sf_metlife_building_base.jpg)). It spans x −215..215 and z −205..195, with 55-stud chamfers.
  - Barrier walls sit on the parapet line. The ForceField ceiling is at **Y 125**, which clears the star tip (y about 110). Flyers keep the flight meter.
- **Area (grid estimate in `layout.json`):**
  - gross 165k studs²; walkable ground about 153k; upper planes another 28k;
  - about 1.25× Metropolis and about the Watchtower outer radius of 210;
  - per fighter for 6 that is about 25k, above Track N 01's proposed 8–15k band. The mitigation is pockets (the rink ring, terraces, lounge, south garden and cover stacks) and short contact times. The farthest spawn reaches the rink edge in about 5.6 s at sprint.
  - If the greybox playtest shows contact over 8 s, pull the barrier in to a compact octagon (x ±185, z −185..175). That is a JSON edit, not new art.

**Three fight planes plus the rink** (Track N 07):

| Plane | Y | Access | Role |
|---|---|---|---|
| Rink ring | 0 | 4 stairs + 4 ramps from the plaza | the circle around the tree; a slight pit |
| Plaza and tree island | 3 / 5.5 | everywhere | main brawl ring |
| Terraces + lounge mezzanine | 15 | 2 terrace stairs, lounge interior stair, side doors linking terrace↔mezzanine↔terrace | overlook and ambush |
| Lounge roof | 27 | mezzanine stair | link to the pad |
| Quinjet pad | 37 | curved stair from the W terrace + ramp bridge from the lounge roof | contested power position; 3 open rail gaps to drop |

Every upper plane has at least two ways up and three ways down. Drops land on clear floor of at least 10×10.

| Zone | Centre / extent (local) | Notes |
|---|---|---|
| Tree island | (0,0) r 30, top 5.5 | tree origin (0, 5.5, 0); presents ring under the lowest boughs |
| Rink ring | r 30..62, top 0 | ice look; **normal friction** by default; stairs at N/E/S/W 12 wide, ramps on the diagonals at 1:4 |
| Tower core | x −60..60, z −205..−130 | blocked; tower origin (0, 3, −168), top y about 335 |
| Lounge | x −56..56, z −130..−92, curved glass front to z −86 | levels 3 / 15 / 27; front doors at x −36, 0, 36 (10 wide) |
| West terrace | x −205..−120, z −150..−30, top 15 | stair down at (−160, −24); curved stair up to the pad |
| East terrace | x 120..205, z −150..−30, top 15 | fairy-light pergola, cocoa kiosk; stair at (160, −24) |
| Quinjet pad | (−92, −170) r 34, top 37 | thin ring deck, radial struts, rail with 3 drop gaps |
| South garden | x −150..150, z 120..195 | hedges, benches, snowmen, lamps; hero view V1 |
| Cover | gift stacks at (±92, 48) and (±78, −52); gift mountain (0, 112); planter trees (±150, 90); snowmen (±120, 150) | 7–12 studs tall; break lines across the plaza, never closer than 12 to a spawn |

**Spawns (9 = 6 + 3):** (−170,120), (170,120), (−185,40), (185,40), (0,165), (−82,−78), (82,−78), and the terraces (−165,−95,Y15), (165,−95,Y15).
- All face the tree. Each is at least 70 studs' walk from the island edge, with 12 studs clear.
- The tree blocks line of sight between opposite spawns (Track N 09).
- Nobody spawns on the pad.

**Sightlines (the acceptance screenshots):**
- **V1:** (0, 8.5, 165), looking north. The tree is centred, the tower rises behind it, and the emblem ring and top pad are framed. This is the Rockefeller composition and **the hero shot**.
- **V2:** from the Quinjet pad (−92, 42, −170), looking south-east over the tree to the skyline.
- **V3:** from the lounge mezzanine (0, 20, −110), looking south through the glass at the tree.
- **V4:** from the east terrace (165, 20, −70), looking west: the tree against the curved west spine.
- **V5:** low, from the rink edge (0, 2, 58), up at the star. This is the VFX close check.

The draft data is in `Blender/AvengersXmas329/Plan/layout.json` (zones, landmarks, spawns, cover, vistas, conventions, areas). The plan image is `plan_top.png` (2 px = 1 stud, with Metropolis ±182 and Watchtower r 210 overlaid for scale).

## 4. The groups in detail

### 4.1 Hero tree (the centrepiece: "perfectly shaped")
- **Form:** a stylised, near-perfect cone that is cleaner than a real spruce ([b04](../../References/avengers-tower-christmas-20261025/trees/b04_rockefeller_tree_2022.jpg) shows how lumpy reality is).
  - Foliage runs from y 11 to y 97.5. Base radius 28 gives width:height about 0.65.
  - The profile is very slightly convex.
  - There are **9 sculpted bough tiers**. Each is a drooping skirt with a scalloped, tipped edge, so the outline sparkles with tips, not a smooth cone.
  - Needle detail comes from the normal map plus a sparse fringe of opaque cut-out needle tufts at the tier edges. Never more than 2 cards deep, for overdraw (Track N 55).
  - The snow is a light dusting of rounded clumps on the tier tops ([c01](../../References/avengers-tower-christmas-20261025/stylized/c01_sf_xmas_tree_cartoon.jpg)). It is kept light so the lights read.
  - The trunk shows from y 5.5 to about 11, under the lowest boughs.
- **Ornaments (about 300; physical meshes):**
  - **Sizes:** 90 large (r 1.6), 130 medium (r 1.1) and 80 small (r 0.75). They sit on bough tips with caps and short hooks, never floating. Spacing is Poisson-disc, denser toward the bottom.
  - **Shapes (5)**, from [c07](../../References/avengers-tower-christmas-20261025/stylized/c07_sf_christmas_ornaments.jpg): gloss ball, glitter ball, lattice ball, frosted pinecone, scalloped bell.
  - **Materials (3):** mirror, glitter and satin ([e06](../../References/avengers-tower-christmas-20261025/vfx/e06_tree_detail_lights.jpg), [e02](../../References/avengers-tower-christmas-20261025/vfx/e02_baubles_highlights.jpg)).
  - **Colours:** Avengers-red `#C81E2B`, gold `#E8B04A`, silver `#D7DDE6` and ice blue `#7FC8F0`.
  - **Geometry:** spheres use at least 24×16 segments (large) and 20×14 (small), shade smooth. Ornaments are merged by material, colour and size into about 14 MeshParts.
- **Bulbs (about 2,500):**
  - Tiny bead meshes (r 0.35, low segment count, smooth) on bough tips, spread to the silhouette edge, about one per 2.2 studs.
  - **Colours:** the multicolour Rockefeller mix: warm white, amber, red, green, blue ([b02](../../References/avengers-tower-christmas-20261025/trees/b02_rockefeller_tree_closeup_2018.jpg)).
  - **Parts:** 5 colours × 2 twinkle phases = 10 MeshParts, Neon.
  - The wires are hidden in the foliage.
- **Garland:** one satin ribbon spiral or a bead garland, about 3 turns. It is a smooth swept tube, not a flat strip.
- **Star:** a **starburst** of about 48 smooth tapered spikes, each a 20-segment cone, shade smooth.
  - The spikes are 4–7.5 studs long, around a core of r 2.2. Overall diameter is about 14. The star centre is at y 103 and the tip at about 110.
  - Gold-white glossy spikes with a Neon core ([b02 crop](../../References/avengers-tower-christmas-20261025/trees/b02_rockefeller_tree_closeup_2018.jpg)).
  - It is not a 5-point "letter-like" star, and not a crystal with flat facets.
- **Tree skirt:** a snow-covered round planter wall on the island edge. Presents from DecorKit sit in a ring at r 22–29, lit by the coloured bulb spill ([d06](../../References/avengers-tower-christmas-20261025/decor/d06_tree_and_presents.jpg)).
- **Anchor data (no geometry):** in `manifest.json`, the builder lists:
  - `ornaments`: per ornament, `centre`, `radius`, `shape`, `material` (mirror, glitter or satin), `colour`, `outward` unit vector, and `tier`;
  - `star`: `centre`, plus the spike tip directions for the 12 longest spikes;
  - `bulbGroups`: the MeshPart names per colour and phase.
- **Collision:** a trunk box set, plus 8 stacked octagonal tiers following the visible cone within 1 stud.
  - Standing on the tree's tiers is allowed (as roofs are). No tier top flatter than 40° may be wider than 3 studs.
  - The tree is not enterable.
- **Light rigs:** one warm PointLight in the star (Range 40, Brightness 1.5, no shadow). Two broad PointLights inside the foliage at y 30 and y 60 (Range 45, Brightness 0.8) spill coloured light onto the rink. These count toward the light budget.

### 4.2 Tower shell (the landmark, not walkable)
- **Silhouette** ([a02](../../References/avengers-tower-christmas-20261025/tower/a02_sf_the_avengers_tower.jpg)):
  - The glass core tapers from 120 wide at the deck to about 70 at y 230.
  - The **west spine** is a dark gunmetal curved shell about 22 wide. It springs from the deck at x −60, sweeps up and rolls over the crown at y about 270, and continues east as the bracket under the top pad.
  - A thinner east spine leg rises from x 60.
  - The crown lounge box (glass ribs, warm lit) spans y 262–282. The **fin** reaches y 335.
  - The **top pad** is at (62, 255, −150), r 26: a thin disc with a dark landing ring, radial struts and a rail ([a01](../../References/avengers-tower-christmas-20261025/tower/a01_sf_avengers_tower_001.jpg), [a11](../../References/avengers-tower-christmas-20261025/tower/a11_rooftop_helipads_in_use.jpg)).
  - **Silhouette test:** from V1, as a black silhouette, it must read as the Avengers Tower: one S-curve spine, one disc, one fin.
- **Emblem, with no letter:** an **arc-ring rosette** at (0, 285, −131), facing the tree.
  - A thick circular steel ring, 22 across, with 8 short radial fins inside, a soft ice-blue inner face, and a **giant wreath with a red bow** around it.
  - It holds the logo's place on the crown without any "A", chevron or triangle.
  - There is no "STARK" lettering anywhere.
  - Alternatives are offered to the owner in section 15.
- **Christmas dressing:**
  - lit window grid on the core, about 70% warm, 15% cool, 15% dark, from a Figma emissive atlas ([a08](../../References/avengers-tower-christmas-20261025/skyline/a08_manhattan_night_north_of_rockefeller.jpg));
  - a warm bead-light string along both spine edges;
  - rounded snow lips on every ledge and the crown ([d01](../../References/avengers-tower-christmas-20261025/decor/d01_snow_on_roof_brastad.jpg), [c09](../../References/avengers-tower-christmas-20261025/stylized/c09_sf_handpainted_winter_cabin.jpg));
  - a subtle red-green accent on the fin cap (the holiday spire signal from [a09](../../References/avengers-tower-christmas-20261025/skyline/a09_nyc_skyline_night_2007.jpg)).
- **Podium facade** (seen when looking over the parapet): ribbed precast with two dark mechanical bands, chamfered corners ([a04](../../References/avengers-tower-christmas-20261025/tower/a04_sf_metlife_building_base.jpg), [a05](../../References/avengers-tower-christmas-20261025/tower/a05_metlife_building_photo.jpg)). Modelled down to about 120 studs below the deck, then fog.
- **Collision:** one box set for the core footprint up to y 60. The rest is visual only, beyond flight reach (ceiling 125).

### 4.3 Plaza (the floor everything stands on)
- **Deck:** snow-dusted granite pavers. Slush and wet patches near the rink and lamp bases have low roughness, so lights reflect ([d08](../../References/avengers-tower-christmas-20261025/decor/d08_town_square_tree_garlands.jpg)).
- **Rink ring:** an ice look with scratches and a frosted edge, a stone kerb with rounded snow, 4 stairs and 4 ramps.
- **Island planter:** a stone drum with a rolled snow cap.
- **Light catenaries:** radial strings from the tree's lower tier out to 8 lamp posts at r 64, echoing [c02](../../References/avengers-tower-christmas-20261025/stylized/c02_sf_stylized_new_year_tree.jpg). Above head height: the lowest sag is at y 14.
- **Parapet:** a stone kerb, a glass balustrade with steel posts, snow drifts and planters. The ForceField barrier sits just outside it.
- **Terraces:** stone with snowy planters and a glass rail. Stairs are 16 wide.
- **Quinjet pad:**
  - a ring deck 1.5 thick with a dark landing ring and an inner light ring;
  - radial struts underneath into a spine bracket that grows from the tower's west face;
  - a slim rail with 3 open gaps, snow lips on the rail posts.
- Plaza owns **all world collision**, following BUILDER_COMMON §12 of H328, which is reused verbatim.

### 4.4 Lounge (the Avengers bar at Christmas)
- **Shell:** a curved glass front (smooth arc, 48+ segments) under a dark steel canopy. It echoes the crown lounge's horizontal glass ribs.
- **Frosted glass:** **frost-vignette** panels at the glass edges and frame corners only, from a Figma texture based on [d03](../../References/avengers-tower-christmas-20261025/decor/d03_frost_on_window.jpg) and [d04](../../References/avengers-tower-christmas-20261025/decor/d04_frosty_evening_window.jpg). The centre stays clear so fighters inside stay readable.
  - **Transparency rule:** only the front glass is see-through (Transparency 0.55 to 0.65). Every other glazing is reflective and opaque (Track N 55).
- **Interior:**
  - ground-level bar with a backlit bottle wall (bottle silhouettes only, no labels), stools, low sofas and a rug;
  - a 14-stud interior tree that reuses HeroTree's ornament and bulb meshes;
  - garland and lights on the mezzanine rail; stockings with **no names**;
  - a big window seat facing the plaza.
- **Mezzanine:** at Y 15, with a glass rail. Side doors open to both terraces.
- **Roof terrace:** at Y 27, with a snowy planter edge and the ramp bridge to the pad.

### 4.5 Decor kit (shared, placed from JSON)
- **Gift set:** 6 box shapes (cube, tall, flat, round hatbox, cylinder, stacked tiers) × 3 bows. Ribbons are wrapped 3D bands, with the bow covering the crossing so no flat "+" shows. Paper is tintable, with 6 Figma patterns.
- **Gift stacks:** assembled from the set.
- **Snowmen:** 2 poses, proportions from [d07](../../References/avengers-tower-christmas-20261025/decor/d07_snowman_foggy.jpg): 3 smooth spheres, scarf, hat, stick arms. Faces are carved pebble dots, not letters.
- **Lamp posts:** wreath and snow mushroom cap ([d02](../../References/avengers-tower-christmas-20261025/decor/d02_snow_piled_roof_chimneys.jpg)).
- **Benches** with snow.
- **Topiary planters** wrapped in fairy lights ([e04](../../References/avengers-tower-christmas-20261025/vfx/e04_sunstar_lights_street.jpg)).
- **Wreaths** in 2 sizes, with leaf clusters breaking the ring ([d05](../../References/avengers-tower-christmas-20261025/decor/d05_wreath_front_door.jpg)).
- **Garland ropes** in 3 lengths and **light catenaries**.
- **Snow drifts** (4) and **icicle strips** (3).
- **Cocoa kiosk**, **fairy-light pergola module**, **giant plaza baubles** (4 studs, the same 5 shapes) and **wire reindeer light sculptures** (2 poses, smooth tubes).
- **No candy canes by default.** The J shape fails the letter rule (section 15).

### 4.6 Skyline backdrop and skybox
- **Three depth rings below and around the podium** (Halloween §9 pattern):
  1. **r 260–600:** about 30 kit towers whose roofs sit from −150 to +120 relative to the deck, with lit window atlases, rooftop water tanks and snow on the roofs;
  2. **r 600–1400:** about 60 simplified instances;
  3. **r 1400+:** low blocks fading into fog, with the painted skybox skyline behind.
- **Modules:** 12 building modules (glass slab, deco setback, pre-war brick, super-thin tower × 3 heights) and **3 generic landmark spires** (a deco spire with a lit crown, a needle spire, a stepped crown lit red-green). Each is "inspired by" New York and is never a copied building or sign ([a07](../../References/avengers-tower-christmas-20261025/skyline/a07_midtown_skyline_night_2006.jpg), [a10](../../References/avengers-tower-christmas-20261025/skyline/a10_chrysler_and_metlife.jpg)).
- **Rules:** no billboards with words. Any ad screens show abstract colour only.
- **Skybox (Figma, 6 × 1024², painted, high quality, not simple shapes):**
  - a deep blue-violet night;
  - a soft snow haze band;
  - amber city glow at the horizon ([a09](../../References/avengers-tower-christmas-20261025/skyline/a09_nyc_skyline_night_2007.jpg));
  - layered clouds lit from below by the city;
  - a faint moon behind cloud;
  - a painted far skyline silhouette in the lowest band, with tiny window lights.
  - Seams match. No text. The horizon sits at or below the backdrop line.

## 5. Budgets (whole map; totals count every placed instance)
Target 1.2–1.8M triangles and at most 1,600 MeshParts. Unique triangles at most 500k.

| Group | Triangles (placed) | MeshParts | Notes |
|---|---|---|---|
| HeroTree | 360k | 60 | foliage 150k, ornaments 130k, bulbs 40k, star 25k, garland and trunk 15k; per object at most 20k (landmark rule) |
| Tower | 220k | 140 | core 60k, spines 50k, crown and lounge box 35k, pad 20k, emblem and wreath 15k, podium facade 40k |
| Plaza | 160k | 220 | deck tiles, rink, stairs, parapet and balustrade, terraces, Quinjet pad |
| Lounge | 140k | 200 | shell and glass 40k, bar and interior 70k, interior tree 30k (shared meshes) |
| DecorKit | 250k | 500 | each prop at most 3k; hero props (snowman, kiosk, pergola, reindeer) at most 6k |
| Skyline | 380k | 400 | near ring 220k, mid 120k, far 40k; modules under 6k each |
| **Total** | **1.51M** | **1,520** | about 290k of headroom under 1.8M; about 80 MeshParts spare |

- **Textures:** at most 30 shared sets.
- **Lights:** at most 50, at most 4 shadowed.
- **Sounds:** at most 10 looping (wind, distant city, a soft music box in the lounge, crowd murmur far below).
- **VFX:** see section 10.
- **Performance target:** 60 fps on a mid PC at max graphics with 6 fighters at the tree. Persistent streaming (the owner's keep-loaded rule).

## 6. Art direction and colour script

| Role | Hex | Use |
|---|---|---|
| Night zenith | `#0C1330` | skybox top |
| Horizon city glow | `#5A3F55` → `#B07A4A` | skybox horizon, Atmosphere decay |
| Snow lit / shadow | `#EEF3FA` / `#9FB3D1` | snow albedo and shadow tint |
| Tree green | `#1E4D3A` / `#2F6B4A` | foliage |
| Ornament red / gold / silver / ice | `#C81E2B` / `#E8B04A` / `#D7DDE6` / `#7FC8F0` | ornaments, bows |
| Tower gunmetal / rib silver | `#353D49` / `#A9B2BE` | spines, panels |
| Glass night | `#2A3E57` | core glass between lit cells |
| Warm window | `#FFC877` | lit cells, lounge |
| Ice accent | `#8FD3FF` | rink, emblem inner face, cool glints |
| Granite deck | `#6E6A68` | pavers |

**Shape language:**
- **Architecture:** long smooth curves (the spines, lounge glass, pad ring) against a strict glass grid. Crisp only where real hard edges exist (35° auto smooth, beveled).
- **Christmas:** round, soft, plump (snow lips, baubles, bows).
- **Never boxy.**

## 7. Materials and texture keys (PBR from Python/PIL, made once by the lead in `Common/tex/`)

| Key | Description |
|---|---|
| `TowerPanel` | dark brushed gunmetal panels with seams and fasteners (normal + roughness) |
| `TowerRib` | silver brushed steel for ribs, rails, struts |
| `CurtainGlassLit` | core curtain wall: dark glass with a Figma emissive window atlas (random lit, unlit and cool cells) |
| `GlassClear` | lounge front glass (Roblox Glass) |
| `FrostGlass` | frost-vignette edge panels (Figma frost-fern texture, alpha cut-out) |
| `DeckGranite` | granite pavers with seams |
| `DeckSnowDust` | pavers with snow in the joints (blend variant) |
| `SnowPack` | rounded snow: soft normal, sparkle micro-normal, blue-tinted AO |
| `Ice` | rink: scratches, frosted edges, low roughness |
| `PrecastRib` | podium facade |
| `WoodWalnut` | bar, benches, kiosk |
| `Leather` | sofas and stools |
| `Brass` | bar trim, lamp details |
| `PineNeedle` | foliage tiers (normal-driven needles) + opaque cut-out tuft card |
| `BarkDark` | trunk |
| `OrnGloss` | tintable mirror and gloss (metal 1, roughness 0.08) |
| `OrnGlitter` | tintable glitter (high-frequency normal noise, roughness 0.3) |
| `OrnSatin` | tintable satin (roughness 0.35) |
| `StarGold` | star spikes (gold-white, metal 0.8, roughness 0.15) |
| `RibbonSatin` | bows and garland ribbon (tintable) |
| `GiftPaper` | tintable; 6 Figma patterns: stripes, plaid, dots, stars, six-arm snowflakes, sheen solid; **no letters** |
| `EvergreenRope` | garlands and wreaths |
| `BulbNeon` | bulbs (Roblox Neon, colour per group) |
| `MetalDark` | lamp posts, pergola frames |

## 7a. Moderation (the account had a ToS warning)
**Nothing with text:**
- no "A" logo, no "STARK", no building names or signs, no clock numerals;
- no gift tags with writing, no "Merry Christmas", "Noel" or "Joy";
- no North Pole signs, no stocking names, no labels on the bar bottles, no billboards or ad words, no licence plates;
- no URLs, handles, phone numbers or brands in any texture.

**No letter-shaped geometry** (H328 BUILDER_COMMON §11): no X, I, A, M, S, J, L or crosses.
- Candy canes are excluded by default (J).
- Gift ribbons must not show a flat "+".
- Snowflakes are six-armed, never four-armed "X"s.
- Window muntins must not form crosses.
- The emblem is a ring rosette, never a triangle or chevron.

Check every Figma export before upload. Imports upload textures even when the import fails.

## 8. Lighting and mood (the integrator's zone preset)
**Christmas Eve night, light snow, warm windows against a cool, glowing city.** Built from Track N 35 (night that stays readable) and 39 (atmosphere).

- **Time and sky:** ClockTime about 21. GeographicLatitude is tuned so the faint moon sits behind the tower's east side.
- **Lighting properties:**
  - Brightness 1.6;
  - Ambient (30, 34, 52); OutdoorAmbient (46, 52, 78);
  - ColorShift_Top (200, 220, 255), a cool rim on fighters;
  - EnvironmentDiffuseScale 0.4;
  - EnvironmentSpecularScale **0.65** (ornaments, ice and glass need reflections);
  - ExposureCompensation 0, trimmed in steps of ±0.1 only after the lights are set.
- **Atmosphere:** Density 0.32, Offset 0.1, Color (150, 165, 200), Decay (176, 122, 74) (amber city glow), Glare 0.15, Haze 1.4.
- **Post-processing:**
  - Bloom: Intensity 0.5, Size 22, **Threshold 1.4**, so only bulbs, glints and the star bloom, and nothing blinds.
  - ColorCorrection: Contrast 0.1, Saturation 0.12, Tint (255, 248, 240).
  - No SunRays.
- **Local lights (at most 50, at most 4 shadowed):**
  - star 1 + tree spill 2;
  - 8 rink lamp posts: warm SpotLights pointing down, Range 30, 2 shadowed;
  - lounge interior 6 (PointLights, warm);
  - terrace lamps 8;
  - pad landing-ring SurfaceLights 4 (ice blue, low);
  - parapet uplights 12 (SurfaceLights, no shadow);
  - spares 6.
  - Window glow uses emissive textures, not Light objects.
- **Readability:** dark-map character separation without glowing avatars. Floor light pools of 30–60 luma in every pocket. The tree and its coloured spill sit behind fighters in V1, so fighters read as silhouettes against it. Test at a low graphics level, where shadows switch off.

## 9. Snow layer (non-mesh)
- **Falling snow:** a client-side, camera-anchored box emitter (70 × 30 × 70 studs, centred 25 above the camera). Inside the lounge's bounds it switches off; the exposure test is a single box (Expansion 02 weather recipe).
  - Desktop: Rate 110, Lifetime 6–8, Speed 3–5 downward, Drag 0.4, Acceleration (0.6, −1, 0.2) so it drifts. Mobile rate 35.
  - Textures `T_Flake_A/B/C` (Figma, 64²), Size 0.12–0.32. RotSpeed ±40. LightEmission 0.15, LightInfluence 1, so flakes only "appear" in light ([e05](../../References/avengers-tower-christmas-20261025/vfx/e05_snowfall_streetlight.jpg)).
- **Lamp-cone motes:** at each rink lamp, a cone emitter with Rate 6 inside the light cone and slightly brighter (LightEmission 0.4). 8 emitters.
- **Ground puffs:** none ambient. Combat dust stays the heroes' job.

## 10. VFX spec: glistening ornaments and star (non-mesh only)
Built on Track D [36 Recipe gold shine and glare](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/36%20Recipe%20gold%20shine%20and%20glare.md) and [25 Performance budget and mobile limits](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/25%20Performance%20budget%20and%20mobile%20limits.md). **Shine reads from brief moving glints, not a constant glow.** Irregular, calm timing.

### 10.1 Sprites (Figma `Figma/VFX/`, white on transparent, with padding, reviewed at display size)
| Sprite | Size | Look |
|---|---|---|
| `T_Glint4` | 256² | 4-point star: long hair-thin rays, tiny hot core (the mirror glint) |
| `T_Glint6` | 256² | 6-point small star with a softer core (glitter sparkles) |
| `T_LensStar8` | 512² | 8-ray lens star with uneven ray lengths (the star flash) |
| `T_Ray` | 128×512 | soft tapered ray with a bright root, for Beams |
| `T_SoftDot` | 128² | soft round halo |
| `T_Flake_A/B/C` | 64² | three snowflake silhouettes (six-arm, plate, clump) |

### 10.2 Ornament glints (the "glistening")
- **Attachment placement:**
  - For each ornament in HeroTree's `ornaments` data, the integrator creates one Attachment `VFX_Glint_<n>` parented to that ornament's MeshPart.
  - Position: `centre + radius × 0.92 × normalize(outward + 0.45·up + 0.25·towardKeyLight)`. That is the light-facing upper shoulder where the real hot spot sits ([e03](../../References/avengers-tower-christmas-20261025/vfx/e03_ornaments_glints.jpg)), not the centre.
  - Attachments cost no triangles and render nothing alone.
- **Carriers:** **12 shared "roaming" ParticleEmitters** (`Rate 0`, `LockedToPart false`, `Speed 0`), not 300 emitters. A client script picks a valid ornament attachment, moves the emitter's attachment there and calls `Emit(n)`. The particles stay where they were born because they are in world space.
  - **Mirror** ornaments use `T_Glint4`:
    - Emit 1; Lifetime 0.35–0.55;
    - Size keys (0, 0) → (0.25, 1.1 × size class) → (1, 0); size class L 1.0, M 0.75, S 0.5;
    - Rotation 0–45; RotSpeed ±25;
    - LightEmission 1, LightInfluence 0, Brightness 3;
    - Color: white → ornament tint at 30%;
    - ZOffset 0.4.
  - **Glitter** ornaments use `T_Glint6`: Emit 2–3 with ±0.15-stud jitter, Lifetime 0.18–0.3, Size peak 0.45 × size class, Brightness 2.5.
  - **Satin** ornaments get glints at 30% of the frequency and Brightness 1.8.
- **Twinkle timing (irregular, calm):**
  - **Idle:** across the whole tree, one glint every 0.07–0.16 s, randomised (about 9 per second). That gives **6–8 live glints** at any moment.
  - **Wave:** every 7–12 s a gentle "sparkle wave" climbs from the bottom tier to the star over 1.6 s, at double rate inside a moving band 10 studs tall.
  - **No fixed rhythm.** The same ornament cannot fire again within 1.2 s.
  - **Hero moment:** when a G ultimate is triggered on this map, the wave may fire once. This is optional, owner choice later, and adds no gameplay meaning.
- **Bulb twinkle (physical bulbs, not VFX):** the two phase groups per colour slowly swap brightness every 0.8–2.2 s. Change Color/Transparency on 10 MeshParts, never per bulb. A ±12% "breathing" keeps them alive without strobing.
- **Ambient tree motes:** one Cylinder Volume emitter around the tree (r 32, h 90) with `T_SoftDot`, Size 0.12–0.25, Rate 5, Lifetime 2.5–4, rising at 0.3 studs/s with a flicker transparency key, LightEmission 1, warm gold. It reads as floating sparkle in the air.

### 10.3 The star flare
A smooth-spiked mesh star (physical) carries 5 non-mesh layers on the Attachments `VFX_Star_Core` and `VFX_Star_Tip_1..12`:

| # | Layer | Carrier and settings | Timing |
|---|---|---|---|
| 1 | Rotating ray flare | **6 Beams** from the core to 6 tip attachments on a slowly rotating attachment ring (0.03 rev/s). `T_Ray`, FaceCamera true, Width0 1.4 → Width1 0.1, length 12–20 studs (alternating), LightEmission 1, LightInfluence 0, Brightness 2, Color warm gold-white, Transparency keys 0.25 → 0.6 along the length | rays breathe (Transparency ±0.15) on a 5–7 s irregular cycle; never strobe |
| 2 | Core glow | ParticleEmitter at the core: `T_SoftDot`, Size 9, Rate 1.5, Lifetime 2.5, LockedToPart true, Transparency 0.55 → 1, LightEmission 1 | steady |
| 3 | Lens-star flash | `T_LensStar8`: Emit 1, Size (0, 0) → (0.15, 15) → (1, 0), Lifetime 0.45, Rotation random, Brightness 3.5; plus an anamorphic streak (`T_SoftDot`, Squash −0.85, Size 14) | every 4–9 s, irregular; during a sparkle wave, timed as the wave reaches the top |
| 4 | Spike-tip glints | the roaming-glint pattern on the 12 tip attachments, `T_Glint4`, Size peak 1.2, Lifetime 0.4 | one every 0.4–0.9 s |
| 5 | Gold dust fall | Disc emitter under the star: `T_SoftDot` Size 0.1–0.2, Rate 4, Acceleration (0, −0.8, 0), Lifetime 3–4, flicker transparency, LightEmission 1 | steady; settles into the top tiers |
| — | Light | the star PointLight (section 8); +0.6 Brightness pulse on the flash, 0.3 s | with layer 3 |

### 10.4 Budgets and client culling
- **Emitters on the map:** at most 60. Tree 12 roaming + 1 motes; star 4; snow 1 + lamp motes 8; about 30 spare (lounge ambience, terrace pergola sparkles, later needs).
- **Beams:** at most 12 (the star uses 6).
- **Live particles:** at most 1,200 on desktop at max and 450 on mobile. The tree and star together stay at most 60 live, so heroes keep the headroom (Track N 55: hero VFX must win).
- **Culling** (`Integrate/lua/xmas_vfx.client.luau`, a LocalScript):
  - It runs only while the local player is on X329, using the active-map check from `Map placement and loading`.
  - Camera distance to the tree over 450: only the star layers 1–2 run. Over 250: glint rate halved, no wave. Within 250: everything.
  - **Back-face skip:** skip any ornament where `dot(outward, camDir) > -0.1`, so only glints facing the camera fire. Also skip ornaments outside the view frustum (`WorldToViewportPoint`).
  - **Quality tier:** at low graphics, glint rate × 0.4, no motes, snow rate × 0.35, no lens-star streak. The API choice (`SavedQualityLevel` or measured frame time) is unverified until tested.
  - **Combat overlap:** when at least 3 fighters are within 40 studs of the tree, glint rate × 0.6.
- **Readability guards:**
  - every glint is at most 1.2 studs at peak;
  - nothing above Bloom Threshold for longer than 0.5 s except the steady star core;
  - no screen-filling sprites;
  - snow never larger than 0.32 studs.

## 11. Production plan: built to finish faster than Halloween
1. **Lead, before builders start (one sitting):**
   - Write `Common/BUILDER_COMMON.md` (copy H328 §1–13 and change the names and paths).
   - Generate the shared PBR set and `xmas_lib.py` (snow lip and drift, bead string, catenary, rails).
   - Lock `layout.json`.
   - **Greybox the layout in Studio from layout.json** (Part blockout with spawns, barrier and planes), with a bot playtest for contact time and pad camping. This happens only once the owner authorises Studio work after H328.
2. **Builders r1 in parallel:**
   - Tower, Plaza, Lounge, HeroTree, DecorKit, Skyline and Figma.
   - HeroTree starts first, because it is the centrepiece and the longest job.
   - DecorKit and Skyline are kits: build once, place many.
   - Each runs ONE headless Blender at a time, pinned to E-cores, as in the H328 rules.
3. **One review per group** (the reviewer inspects the delivered FBX renders beside the named references). Then **one fix round** (r2). Accept at 7.5 or above with no blocker (section 13).
4. **Integration in parallel:**
   - Plaza and the skybox go in first, then Tower (the silhouette, even before detail), then HeroTree. VFX and lighting go on as soon as the tree lands.
   - Grey stand-ins hold the place of groups still in fixes.
5. **Play test:** V1–V5 screenshots, a 10-second normal-speed capture of the tree glints and star, a performance census, and owner review.

**Speed levers versus H328:**
- 6 groups instead of 11;
- shared textures and helper library made once;
- kits instead of unique props;
- greybox playtest before art;
- capped reviews;
- one hero asset with explicit anchor data, so VFX does not wait on guesswork.

## 12. Hard rules (reused from H328 §10 and BUILDER_COMMON §11–13; any violation fails the build)
- **Blender:** headless only (`-b --factory-startup`), `MSYS_NO_PATHCONV=1` in Git Bash, E-core affinity. Never the live Blender MCP. Never touch Studio. Never kill processes by image name.
- **Export:** FBX, mesh only, `axis_forward='-Z'`, `axis_up='Y'`, embedded textures.
  - Objects are named `X329_<Group>_<Thing>_<MatKey>`, split by material.
  - At most 10k triangles per object (landmarks and the tree: 20k).
- **Mesh health:** normals outward; 0 ZFIGHT and 0 NEAR (`Blender/HoJ187/zfight_check.py`); `truth.json` from `Blender/Metro186/tools/fbx_truth.py`; collision boxes in the H328 §12 convention.
- **Zero facets** on curved surfaces. **Collision follows the visible mesh**, with no invisible guard slabs more than 1 stud out. **No letter shapes.** **Renders come from the final FBX.**
- **Deliverables:** FBX, `manifest.json` (plus the `ornaments` and `star` anchors for HeroTree, and the window-cell anchors for Tower and Lounge if flicker is wanted later), `truth.json`, `collision.json`, renders (front, 3/4, back, close-up, 20-stud, silhouette), `compare_*.png` beside the named references, `SELF_GRADE.md`, `RECEIPT.md`, `README.md`.
- **Reference-first:** every builder opens the named images in [Avengers Tower Christmas references](../../../91%20Shared%20References/Reference%20Collections/Avengers%20Tower%20Christmas%20references.md) with Read before modelling and records them in `RECEIPT.md`.

## 13. Acceptance criteria (capped review rule)
- **Per group:** **7.5/10 or above with no blocker. At most 2 review rounds** (r1, then r2 final).
  - **Blockers:** faceting on a curved surface; letters or text (texture or shape); collision not following the mesh, or a fall-through; budget over; z-fighting; missing anchor data (HeroTree); a black-silhouette fail (Tower from V1 must read as the Avengers Tower: one S-curve spine, one disc, one fin).
  - After r2, anything still below 7.5 escalates to a lead ruling. It does not get a third round.
- **Map:**
  1. V1–V5 look like a cozy, festive, high-detail Avengers Tower Christmas at night that matches the reference mood: the lit cone tree with a bright starburst in front of the dark curved tower, snow lips everywhere, warm windows, the amber city glow, and no void.
  2. **Tree:** a clean tiered cone from every side (no lumps or holes). Ornaments sit on boughs. The star is the brightest point on the map.
  3. **VFX (motion evidence required, not stills):**
     - a 10 s normal-speed capture of the tree and star at V1 and V5 distance, showing irregular glints on the light-facing shoulders and the breathing rays and flash;
     - no strobing, no constant glow and no glints in the air off the ornaments;
     - a capture with 6 fighters fighting at the tree, where the hero VFX stay readable;
     - a low-quality capture.
  4. All planes are reachable as designed; spawns are safe; contact time is under 8 s; nothing falls out.
  5. 60 fps target with 6 fighters at the tree. Budgets are met (census).
  6. No text, letters or digits anywhere; all Figma art checked.
  7. The owner says it's great.

## 14. Vault and RAG notes read for this brief (2026-10-25)
RAG queries run (`Tools/StudioKnowledge/knowledge.py --any-term`): arena map layout landmark skyline rooftop; VFX sparkle glint ornament twinkle; Christmas lighting festive night city; snow weather particles; christmas tree winter holiday (no relevant hits); glass interior lounge transparency.

Read:
- Track N [01 Arena size versus player count](../../Claude%20Research/Arena%20Maps%20Lighting/01%20Arena%20size%20versus%20player%20count.md): the 8–15k studs² per fighter band and contact time.
- Track N [07 Verticality and floor planes](../../Claude%20Research/Arena%20Maps%20Lighting/07%20Verticality%20and%20floor%20planes.md): three planes, 2 up and 3 down, ceiling at roof +30–40, open sky over plazas.
- Track N [09 Spawn safety](../../Claude%20Research/Arena%20Maps%20Lighting/09%20Spawn%20safety%20and%20spawn%20placement.md): 70-stud protection radius, sightline shields, players + 2.
- Track N [35 Night lighting that stays readable](../../Claude%20Research/Arena%20Maps%20Lighting/35%20Night%20lighting%20that%20stays%20readable.md): sky brighter than the skyline, floor pools, cool rim, specular.
- Track N [55 Transparency overdraw and foliage](../../Claude%20Research/Arena%20Maps%20Lighting/55%20Transparency%20overdraw%20and%20foliage.md): see-through glass only where needed; at most 2 card layers.
- Track N [58 Modular kit design](../../Claude%20Research/Arena%20Maps%20Lighting/58%20Modular%20kit%20design%20for%20Roblox%20maps.md) and [66 Recipe Watchtower orbital deck](../../Claude%20Research/Arena%20Maps%20Lighting/66%20Recipe%20Watchtower%20orbital%20deck.md): kits from JSON; deck luma, edge uplights.
- Track D [36 Recipe gold shine and glare](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/36%20Recipe%20gold%20shine%20and%20glare.md) and [25 Performance budget and mobile limits](../../../03%20VFX/Claude%20Research/Nonmesh%20VFX%20Craft/25%20Performance%20budget%20and%20mobile%20limits.md).
- [Weather layers that respect the arena](../../../03%20VFX/Non-mesh%20Production/Expansion%2002/Design%20Recipes/06%20Weather%20layers%20that%20respect%20the%20arena.md): exposure, camera-anchored regions, reduced tier.
- Also: [Pumpkin Hollow brief](../Pumpkin%20Hollow/00%20Pumpkin%20Hollow%20H328%20-%20master%20brief.md); `Blender/Halloween328/BUILDER_COMMON.md` §11–13 and `Plan/`; [Watchtower](../Watchtower.md); [Metropolis](../Metropolis.md); [Reference-first workflow](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md); [Rules](../../../99%20Vault%20Administration/Rules/INDEX.md); [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## 15. Open decisions for the owner (closed choices; the default is used unless the owner says otherwise)
1. **Fight space:** **(A) podium sky-plaza with the whole tower behind the tree (default)**, or (B) a giant crown deck on top of the tower (the tower silhouette is then seen only from below the edges).
2. **Emblem with no letter:** **(A) arc-ring rosette wrapped in a wreath (default)**, (B) a plain ring with a wreath, or (C) no emblem.
3. **Tree lights:** **(A) Rockefeller multicolour (default)**, or (B) warm-white and gold only ([b06](../../References/avengers-tower-christmas-20261025/trees/b06_trafalgar_tree_2022.jpg)).
4. **Star:** **(A) spiky starburst (default)**, or (B) a classic 5-point star.
5. **Rink ring:** **(A) ice look with normal friction (default)**, (B) slippery ice, or (C) a plain plaza with no sunken ring.
6. **Snowfall during fights:** **(A) light (default)**, (B) heavy, or (C) off.
7. **Candy canes:** **(A) excluded, because of the J letter shape (default)**, or (B) allowed as decor.
8. **Availability:** **(A) a permanent map in the rotation (default)**, or (B) a December-only seasonal map.

## 16. Status
- 2026-10-25: pre-production research and this brief. 41 references viewed and filed. `Plan/layout.json` and `plan_top.png` drafted and viewed.
- 2026-10-26 (owner: "use all of obsidians potential"): production started while the owner slept. Section 15 defaults are in use.
  - `Blender/AvengersXmas329/BUILDER_COMMON.md` was written. It is H328's rules plus a mandatory whole-vault step: RAG, Tracks O, N and D, workflows, prior-map lessons and owner preferences, all logged in each builder's RECEIPT.
  - The lead re-viewed the key references a02, b02, c05 and c07.
  - Builders running in parallel: HeroTree, Tower, Plaza, Figma (skybox, window atlas, gift paper, frost, VFX sprites), Lounge and DecorKit. Skyline follows.
  - A **greybox is in Studio** as `ServerStorage.UniverseMaps.AvengersTowerXmas` (MapOffset (6000, 900, 6000), 9 spawns, octagon ForceField barrier, ceiling 125). It holds the deck with the sunken rink, the island and stand-in tree, the terraces and stairs, the lounge levels and bridges, the Quinjet pad with its stair and roof bridge, the tower stand-in and the cover blocks.
  - V1 and top-down views were checked.
  - It is not registered in the vote yet, and not in Release192.

- 2026-10-26 X329: Figma-group art done in Python (numpy/PIL) instead of Figma (exact seamless tiling and alpha); moderation zoom-checked. Lead ruling: T_Glint4 unused (no cross shapes); mirrors use T_Glint6. Skybox + VFX sprites uploaded, ids in `Blender/AvengersXmas329/Integrate/asset_ids.json`. Skyline builder launched.
- 2026-10-26 X329: HeroTree r1 delivered (506k tris; lead ruling: landmark exception within the 1.8M map cap; self-grade 7.5-8). Imported via a scratch Studio (X329Import.rbxlx), ids dumped, built into AvengersTowerXmas.HeroTree with `Integrate/lua/build_group_x329.lua` (truth sizes/positions, 180 deg import turn, Neon bulb colours, untextured ornaments tinted from the brief palette by name with mirror/glitter/satin finishes, tuft-card texture via `Integrate/tex_overrides.json`, 3 light rigs, 116 collision boxes). Seen in Studio at night: correct. Independent review r1 running.
- 2026-10-26 X329: Tower r1 delivered (164.5k tris, 42 parts, self 8/10, silhouette passes) and built into the map (215 collision boxes); greybox tower removed; V1 seen in Studio at night: S-curve spine, pad, fin, wreath emblem behind the tree. HeroTree review r1 FAIL 7.0 (octagon collision up to 2.18 studs, 10-sided bulbs): r2 fix round sent (tree budget raised to ~530k). Tower review r1 running.
- 2026-10-26 X329 VFX: `StarterPlayerScripts.XmasVFX329` (source `Blender/AvengersXmas329/Integrate/lua/xmas_vfx.client.luau`, anchors module `ReplicatedStorage.SpiderCombat.XmasAnchors329` generated from the HeroTree manifest): 12 roaming T_Glint6 ornament glints (camera-facing, on-screen, 1.2 s reuse lock, 0.07-0.16 s cadence, sparkle wave every 7-12 s), star core glow + 6 rotating breathing ray beams + lens-star flash with light pulse + tip glints + gold dust, tree motes, bulb phase swap (10 parts), camera-anchored snow off in the lounge, distance and quality tiers. Play-checked stills: star flare and snow render; glint motion NOT verified at normal speed (needs a real-time capture).
