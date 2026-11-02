---
title: "Batcave 322 - master brief"
tags: [maps, batcave, training-grounds, brief, blender, figma, lighting, water]
date: 2026-10-21
status: production-brief
---
# Batcave 322: the new Training Grounds (master brief)

This is the master production brief for the **Batcave** map that replaces the retired Training Grounds 315. It is the first file of a multi-chapter brief (about 50,000 words in total). Every builder reads this whole file first, then the chapter for their zone. Where a chapter and this file disagree, this file wins. Where the owner's newest words and any file disagree, the owner wins.

## 0. The owner's request (verbatim, 2026-10-21)

> "you know what, nah, delete the trainings grounds map. It sucks. Take 15 hours or however long it needs to perfect every inch of this. Make a batcave map and make that the training grounds. I want it to have the stalactites or whatever, the eerie, creepiness, the aura, the lighting from above, waterfalls in the background, a huge computer setup somewhere. and then platforms connected by stairs and as such. A huge penny somewhere, a large driveway that leads to a platform with the batmobile. Just write yourself a huge 50k word prompt going into extreme detail to tell yourself how to design it. Make sure it is SPOT SPOT SPOT on use figma, use blender. use your strongest skills. use our obsidian vault to its maximum extent."

Read that paragraph again before every work session. It is a short list of non-negotiable **must-haves**:

1. **Stalactites.** Lots, at many scales, hanging from a vast ceiling. Matching stalagmites and rock spires below.
2. **Eerie, creepy aura.** It must feel like a place few people should be. Darkness that has depth, not darkness that is just black.
3. **Lighting from above.** Cold shafts of light falling from cracks and fixtures high in the ceiling, cutting through haze.
4. **Waterfalls in the background.** Several, falling from high cracks into an abyss, misting, with sound.
5. **A huge computer setup.** The Bat-Computer: a wall of screens, a console, a chair, cables, server racks, flanked by tall steel pylons and lamps.
6. **Platforms connected by stairs.** A multi-level steel world floating over the abyss: decks, bridges, stair runs, catwalks, railings, trusses.
7. **A huge penny.** The giant copper penny trophy, tilted on its stand, on a rock ledge.
8. **A large driveway to a platform with the Batmobile.** A huge circular tunnel in the cave wall, a long ramped driveway descending from it, a turntable platform at the bottom, the Batmobile parked on it.
9. **Spot-on match to the references** (section 2).
10. **Tools:** Blender for every model, Figma for every flat art (screens, decals, signage, emblem), and the vault's knowledge to its maximum extent.

It is also the **training grounds**: the new-player tutorial happens here (see chapter 08). The map must be a great place to learn to fight: a big readable, clean, well-lit fighting deck sits inside all this atmosphere.

## 1. How to use this brief

| File | Owner (builder) | Contents |
|---|---|---|
| `00 Batcave 322 - master brief.md` (this file) | everyone | vision, references, site plan, coordinates, zone list, palette, materials, rules, budgets, pipeline, acceptance |
| `01 Cavern shell, rock and stalactites.md` | Shell builder | the cave volume, walls, ceiling, abyss, rock language, stalactites, stalagmites, spires, overhangs, sculpting technique |
| `02 Platforms, stairs, trusses and railings.md` | Structure builder | the steel world: decks, bridges, stairs, catwalks, railings, supports, trusses, edge LEDs, grating |
| `03 The Bat-Computer terrace.md` | Computer builder + Figma | the computer wall, console, chair, pylons, lamps, servers, cables, robotic arm, screen art |
| `04 Vehicle bay - tunnel, driveway, turntable, Batmobile.md` | Vehicle builder | the tunnel ring, driveway ramp, turntable, Batmobile staging, lighting |
| `05 Suit vault and trophy ledge (the penny).md` | Vault builder | suit tubes, gadget walls, workbench, cases, the giant penny and its ledge |
| `06 Water - waterfalls, abyss, mist, drips.md` | Water/VFX builder | waterfalls (mesh + non-mesh), abyss water, mist, spray, drips, wet surfaces |
| `07 Lighting, atmosphere, colour script and audio.md` | Lighting/integration | every light, haze, sky, shafts from above, colour script, sound, bats |
| `08 Gameplay, tutorial, collision, performance and acceptance.md` | Integrator | the training deck, tutorial anchors, collision, readability, camera space, budgets, QA |

Phase D output (Figma file, every PNG with its rbxassetid and layer/animation notes): [Figma art](Figma%20art.md).

Phase F/G as built in Studio (what is where, ids, scripts, budgets, known gaps): [Integration 322](Integration%20322.md).

Every chapter follows the same skeleton: intent → references → layout and dimensions (in this file's coordinate system) → shapes and modelling technique → materials and textures → lighting and VFX hooks → collision → budget → acceptance checklist.

## 2. References (open every image with the Read tool before modelling; keep looking back)

Folder: `C:\Users\hayks\OneDrive\Documents\RobloxGames\Blender\Batcave322\ref\`

| File | What it is | What we take from it |
|---|---|---|
| `bc_ref1_platforms_penny_waterfalls.webp` | Telltale *Batman* concept painting of the Batcave | The **whole composition**: a vast dark cave whose ceiling hangs over the scene like a fist of rock; **waterfalls** falling far left from high cracks; the **giant copper penny** at the far left on its own platform; **multi-level slab platforms** floating over an abyss, joined by **diagonal stair runs** with **small cyan LEDs** along their edges; the **computer alcove** recessed into the back rock wall at the centre, flanked by **tall steel pylons** carrying **clusters of white globe lamps**; a glowing console with a **chair**; on the right a **massive steel tower** of box-section beams with **X-bracing** and **downlights**; dark reflections in the abyss; jagged rocks framing the foreground. Palette: blue-grey, near-black, cold cyan accents, the penny the only warm colour. Ink-like edges (Telltale's graphic-novel style): we translate that into crisp silhouettes and strong bevel highlights, not outlines. |
| `bc_ref2_suit_vault.webp` | Batcave suit room concept | The **suit vault**: **cylindrical glass pods** with a dark top cap, a **cyan light ring**, a lit interior and a stepped base, each holding a suit on display; **gadget display boards** (pegboard panels on steel frames with gadgets laid out); a **steel workbench** with drawers; **wall screens** with suit blueprints; **rugged hard cases** stacked; **perforated floor grates**; dark metal floor plates with seams; **steel ceiling trusses** with **twin square floodlights**; a **railing** in the foreground; raw rock walls behind steel framing. |
| `bc_ref3_tunnel_driveway.webp` | Telltale *Batman: The Enemy Within* Batcave 2.0 level | The **vehicle bay**: an enormous **circular tunnel** in the rock, built from **concentric ring segments** and lit from inside; a long **ramp/bridge driveway** with a panel pattern descending from the tunnel towards us; the **Batmobile** parked at the bottom; a **waterfall** to the left of the tunnel; a **huge rock column** in the middle; heavy **stalactites** across the top; on the right a raised **computer platform** with a **robotic crane arm**, stairs, screens and **floodlights on poles**; purple-blue haze. |
| `bc_ref4_computer_platforms.png` | In-engine screenshot of a modern Batcave | The **camera's first view** and the **mood we must hit in Roblox**: the computer alcove at the far centre as the brightest point (blue-white screen between two pylons), **stairs** descending towards the viewer in the centre, platforms left and right, **purple-blue haze**, dark rocks in the foreground, and small cool lights everywhere. This is the image the owner will compare the first in-game view against. |

**Receipts are mandatory.** For every object group, write a line in `Blender/Batcave322/out/RECEIPTS.md`: the reference file, the region of the image (e.g. "ref1, left third, the penny"), and what you took. "Spot on" means the owner can hold a reference next to a game screenshot and recognise every major element in the same place and proportion.

**Do not copy:** the Telltale watermark/logo, any text in the references, or the exact artwork. We rebuild the design language with our own geometry and textures.

## 3. The vision in one paragraph

You walk out of a portal onto a wide steel deck, and the world drops away around you. Far ahead, past bridges and stair runs, a wall of blue-white screens glows inside a recess in the rock, guarded by two steel pylons crowned with lamps; it is the brightest thing you can see and your eye goes to it at once. Above, a ceiling you can barely see is a forest of stalactites, and through cracks in it a few cold shafts of light fall through slow-moving haze and land in pools on the steel. To the left, waterfalls pour out of the dark and vanish into an abyss you cannot see the bottom of; their roar fills the cave and their mist drifts across the far platforms, where a giant copper penny catches a warm light. To the right, a steel tower climbs into the dark, and beyond it a gigantic circular tunnel opens in the rock wall: a long ramped driveway runs down from it to a turntable, and on the turntable, lit from above like a museum piece, sits the Batmobile. Behind you, glass pods hold suits in cold light. Water drips. Something squeaks in the dark, and a cloud of bats crosses a light shaft. It is eerie, enormous and quiet, and it is exactly the Batcave.

## 4. Coordinate system, site and scale

- **Map name in Studio:** `workspace.TrainingGrounds` (keep this name; the tutorial reads it). Attribute `MapOffset = Vector3(6000, 0, 0)`. All coordinates below are **local** (add 6000 to X for world).
- **Axes:** Roblox X = east (right when looking north), Y = up, **-Z = north** (deeper into the cave, towards the computer). Blender X = Roblox X, Blender Y = -Roblox Z, Blender Z = Roblox Y. 1 Blender unit = 1 stud.
- **Scale:** R6 character = 5 studs tall. Monumental scale like the references: the cave reads as a cathedral. A standard stair riser is 1 stud, tread 1.6 studs. Railings are 3.5 studs tall. Doorways are at least 10 studs tall.
- **Datum:** the **Training Deck top is Y = 3**. That matches every other map and the tutorial anchors.
- **Cavern envelope (rough):** X -200..200, Z -190..150, abyss floor at Y about -90, ceiling from Y 110 at the edges up to Y 170 at its highest vault. The player never sees the true bottom of the abyss.

### 4.1 Site plan (local coordinates; everything is approximate to ±10 studs unless stated)

```
                 N (-Z)
     ┌───────────────────────────────────────────────────────────┐
     │  WATERFALLS (west/north-west wall)   COMPUTER TERRACE       │  z -190
     │  ≈ x -190..-110, crests y 120         x -45..45, z -150..-110 │
     │         ░░ falls into abyss ░░        top y 21              │
     │                                                 GANTRY TOWER│
     │   PENNY LEDGE           CAUSEWAY + STAIRS       x 95..135    │
     │   x -150..-95             x -20..20             z -130..-90  │
     │   z -70..-20, y 15        z -110..-15           levels 3/27/51│
     │                                                              │
     │                 ┌───────── TRAINING DECK ─────────┐  TURN-   │
     │                 │ x -70..70, z -15..85, top y 3    │  TABLE   │  TUNNEL (east wall)
     │   WEST WING     │ spawn (0,3,70) faces north      │  centre  │  ring centre (190, 40, -40)
     │   BRIDGE        │ dummies ~z 20..35               │  (115,3,-35) r 26  driveway ramp
     │                 └──────────────────────────────────┘          │  from y 40 at x 170 to y 3 at x 140
     │                                  SUIT VAULT (south-east)     │
     │                                  x 80..150, z 55..120, y 3   │
     └───────────────────────────────────────────────────────────┘  z 150
     x -200                                                      x 200
```

| Zone | Centre (local) | Size | Floor top Y | Chapter |
|---|---|---|---|---|
| **Training Deck** (spawn, tutorial, dummies) | (0, 3, 35) | 140 × 100 | 3 | 02, 08 |
| **Central Causeway** (bridges + 2 stair runs up to the terrace) | (0, *, -60) | 36 wide, z -15..-110 | 3 → 21 | 02 |
| **Computer Terrace** (the Bat-Computer) | (0, 21, -128) | 90 × 40 | 21 | 03 |
| **Gantry Tower** (3 levels, X-braced, floodlights) | (115, *, -110) | 40 × 40, 70 tall | 3, 27, 51 | 02 |
| **Vehicle Bay turntable** (Batmobile) | (115, 3, -35) | r 26 | 3 | 04 |
| **Driveway ramp** | from (170, 40, -35) to (141, 3, -35) | 24 wide, ~50 long plus a flat run | 40 → 3 | 04 |
| **Tunnel ring** (in the east wall) | axis along X, mouth centre (190, 40, -35) | inner radius 34, outer 46, depth 60+ | n/a | 04 |
| **Suit Vault** annex | (115, 3, 88) | 70 × 60, ceiling truss at y 30 | 3 | 05 |
| **Penny Ledge** | (-122, 15, -45) | 55 × 50 rock + steel ledge | 15 | 05 |
| **West Wing Bridge** (deck → penny ledge, with stairs) | x -70..-95, z -10..-40 | 14 wide | 3 → 15 | 02 |
| **Waterfalls** (3 main + 1 by the tunnel) | crests at (-175,120,-120), (-150,128,-160), (-190,110,-60), (160,95,-95) | each 14-30 wide | fall to y -90 | 06 |
| **Abyss** water surface (far below, barely visible) | whole cave | n/a | -85 | 01, 06 |
| **Exit / lobby portal** (tutorial exit) | (0, 3, 82) on the deck's south edge | 12 wide | 3 | 08 |

Sight lines that must work (camera at head height, 5.5 studs above the deck):
- **From Spawn (0, 8.5, 70) looking north (-Z):** the computer screen wall is centred and is the brightest object; the causeway stairs lead the eye up to it; the waterfalls fill the left background; the gantry tower fills the right middle; stalactites frame the top edge. This reproduces **ref4** and the centre of **ref1**.
- **From the deck's east edge (65, 8.5, 0) looking east:** the turntable with the Batmobile lit from above, the driveway rising behind it into the giant tunnel ring. This reproduces **ref3**.
- **From the deck's west edge (-65, 8.5, 20) looking north-west:** the penny ledge in the foreground-middle, waterfalls behind it. This reproduces the left third of **ref1**.
- **From the Suit Vault entrance (90, 8.5, 60) looking south-east:** the row of suit pods. This reproduces **ref2**.

### 4.2 Heights and the vertical story

- Deck level Y 3 (training, turntable, vault).
- Penny ledge Y 15 (a short climb).
- Gantry level 2 at Y 27, level 3 at Y 51 (vertical interest; reachable by stairs).
- Computer terrace Y 21 (the summit of the central route).
- Driveway top Y 40 (tunnel mouth floor).
- Ceiling 110-170. The light shafts start there.
- Abyss water Y -85 (mostly in darkness, catches glints and reflections).

## 5. Art direction

### 5.1 Mood words

Cathedral, abyssal, cold, wet, damp stone, steel, sparse precise light, haze, silence broken by water. "Batman's lair," not "tech showroom." The steel is engineered and clean but lived-in (scuffs, grime in seams, cable runs). The rock is old, wet, dark and enormous.

### 5.2 Colour script

| Role | Colour | Hex | Use |
|---|---|---|---|
| Rock base | near-black blue-grey | `#16191F` | cave walls and ceiling in shadow |
| Rock lit | cool grey-blue | `#3A4250` | rock faces catching light shafts |
| Rock wet highlight | pale steel | `#7C8796` | specular wet streaks (roughness map, not base colour) |
| Steel dark | gunmetal | `#22262D` | deck plates, trusses |
| Steel mid | worn steel | `#4A5059` | railings, stair stringers, pylons |
| Steel edge | brushed highlight | `#8A939E` | bevel edges (normal/roughness, not paint) |
| Screen glow | blue-white | `#BFE6FF` | the computer, the vault pod interiors |
| Accent cyan | Bat-tech cyan | `#38D2FF` | edge LEDs, pod rings, small indicators (sparingly) |
| Haze | deep violet-blue | `#2A2F4A` | Atmosphere colour |
| Shaft light | cold moonlight | `#C9D8FF` | light from above |
| Floodlight | warm white | `#FFF1DC` | pylon lamps, tower floods, Batmobile key light |
| Penny | copper | `#B4643A` → `#E08A55` | the only warm hero colour |
| Danger/edge | dull amber | `#C98B2B` | hazard stripes on drop edges (very little) |

Rules: no saturated colours except the cyan accents and the copper penny. Never blinding white (owner rule): the brightest things are the screens and floods, and they must not clip to pure white on a default display (screen emission ≤ 1.5 equivalent, Bloom threshold ≥ 1.2).

### 5.3 Shape language

- **Rock:** massive, layered, vertical. Stalactites in clusters with one dominant spike and smaller satellites; tapering cones with slight curvature and stacked "drip ring" bands; ceiling with deep pockets. Overhangs that frame the views (ref1 top-left, ref3 top).
- **Steel:** rectilinear, box-section beams, chamfered corners, X-bracing, gusset plates, bolted flanges, perforated grating, chevron-free (no cartoon stripes). Everything looks load-bearing: platforms rest on truss girders, girders rest on columns that disappear into the abyss.
- **Tech:** thin bright strips and panels in dark housings, screens with bezels, cables in bundles following the steel.

### 5.4 Not blocky

The owner rejected "blocky, Minecraft" looks across the whole game. Everything is modelled with bevels, thickness, layered detail and real proportions. No default Roblox parts in the visual layer (collision boxes are invisible).

## 6. Materials and textures

One PBR texture set per material (colour, normal, roughness, metalness at 1024 px, 512 px for small props), procedural from Python/PIL like `Blender/HoJ187/pbr_gen.py`, applied as SurfaceAppearance through the importer. Material keys (names must match across builders so atlases can be shared):

| Key | Description |
|---|---|
| `RockCave` | dark layered limestone/shale, damp; normal with strata + fractures; roughness low in wet streaks |
| `RockWet` | rock near water: darker, glossier, algae-free (no green) |
| `RockSpike` | stalactite/stalagmite calcite: slightly lighter, smoother, banded |
| `SteelPlate` | dark deck plate with seams, scuffs, dirt in seams |
| `SteelGrate` | perforated grating (alpha cutout; collision stays solid) |
| `SteelBeam` | box-section beams, painted gunmetal, worn edges |
| `SteelBrushed` | brushed mid steel for railings, pylons |
| `RubberBlack` | cables, tyres, cases |
| `GlassPod` | the suit pods (transparent, slight blue tint; MeshPart Transparency) |
| `ScreenGlass` | screen surfaces (Figma art goes on SurfaceGui or Decal, not baked into PBR) |
| `CopperPenny` | the penny: copper with patina in the relief, bright worn high points |
| `ConcreteTunnel` | tunnel ring segments, ribbed concrete with steel bands |
| `LEDCyan` | small emissive strips (Neon material in Roblox, tiny) |

Figma (load the figma-use skill first): screen content for every display (chapter 03 lists them), the bat-emblem for the turntable floor and the tunnel crown, floor decals (hazard edges, platform numbers as glyphs, not words), suit blueprints for the vault screens. **Moderation:** no URLs, handles, phone numbers, or real-world brands. DC's own marks (the bat symbol, "Wayne") are allowed.

## 7. Lighting overview (details in chapter 07)

- **Global:** a zone lighting override applies while the local player is inside the Batcave: ClockTime 0 (night), very low Ambient and OutdoorAmbient (`#0E1018`), Brightness 0.6, EnvironmentDiffuseScale 0.25, a violet-blue Atmosphere (Density about 0.45, Color `#2A2F4A`, Haze 1.5, Glare 0), a black or very dark sky (no sun, no moon, no stars). The cave must read even with "Lighting quality low" (so the key lights are PointLights/SpotLights, not only Future-lighting effects).
- **From above:** 5-7 **light shafts** from ceiling cracks: each is a SpotLight high in the ceiling aimed down (cold `#C9D8FF`, shadows on for at most 3 of them) plus a **Beam volume** (soft-edged, low transparency gradient, slowly drifting dust particles inside) so the shaft is visible in haze. Shafts land on: the training deck (2), the turntable (1, the Batmobile's "museum light"), the penny (1, warm-tinted), the causeway stairs (1), the abyss (1-2 for depth).
- **Practicals:** the computer screens (SurfaceLight blue-white), the pylon lamp clusters (warm PointLights), gantry floodlights (SpotLights), the deck edge LEDs (tiny Neon + a few weak PointLights), the suit pod rings, the tunnel's interior ring lights.
- **Light budget:** at most 28 light objects, at most 5 with shadows.

## 8. Water overview (details in chapter 06)

Four waterfalls: three on the west/north-west wall (the big background trio of ref1), one beside the tunnel (ref3). Each is built as: a rock lip mesh at the crest (Blender) + a **layered Beam curtain** (2-3 Beams with a scrolling falling-water texture made in Figma/PIL, different speeds) + **ParticleEmitters** for spray at the crest, falling streaks, and mist where the water disappears into the dark; + a **SurfaceLight or PointLight** of cold blue near the base to give the mist a glow. Sound: a looping water roar at each fall (Sound with RollOff), plus distant echo. The abyss water far below: a large dark glossy plane with a slowly scrolling ripple Texture, catching reflections of the lights. Drips: occasional drip particles from stalactite tips over the deck, with a tiny splash and sound (rate-limited).

## 9. Hard rules (from the vault; violating any is a failed build)

1. **Blender headless only** for builders: `"C:/Program Files/Blender Foundation/Blender 4.4/blender.exe" -b --factory-startup --python <script.py> -- <args>`. Never use the live Blender MCP from a helper. Work only in `Blender/Batcave322/<Group>/`.
2. **Never touch Roblox Studio** as a Blender builder. Only the integrator touches Studio. At most 2 agents in Studio, and **nobody but the lead starts or stops Play.**
3. **Export:** FBX in world (local-map) position, `axis_forward='-Z'`, `axis_up='Y'`, mesh only, embedded textures (`path_mode='COPY'`, `embed_textures=True`). Objects split by material, prefix `B322_<Group>_<Thing>_<Material>`. Each object under 10k triangles (rock shell chunks and the Batmobile up to 20k).
4. **Single-sided rendering:** Roblox culls back faces. Recalculate normals outward; give every sheet real thickness; preview with backface culling on, from inside the cave (we are always inside the rock!). **The cave shell's normals point INWARD**, towards the player. This is the single most likely mistake in this build: verify it.
5. **No z-fighting (owner imperative):** run `Blender/HoJ187/zfight_check.py` on every FBX; target 0 ZFIGHT and 0 NEAR. Objects touching the floor penetrate it by ≥ 0.05 or float ≥ 0.05; never coplanar.
6. **Truth sizes:** run `Blender/Metro186/tools/fbx_truth.py` to write `out/truth.json`; Studio's importer rescales (100×) and rotates (180° yaw per mesh). The integrator applies truth sizes and the per-mesh 180° rotation.
7. **Collision JSON** for every walkable/blocking thing: boxes `{name, centre, size, ry, pitch}` in local coordinates. Visual meshes are CanCollide false. Stairs get a ramp box (smooth to walk) plus no tread boxes. No gaps a player can fall through except deliberate abyss edges, which get railings or invisible walls (chapter 08).
8. **Moderation:** no URLs, handles, real brands (except DC marks), numbers that look like phone numbers, or any text that could be flagged, in any texture.
9. **Reference-first:** read `SmashBrain/14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`. Render previews from the four sight lines in 4.1, put them next to the references, and iterate. Write an honest `out/SELF_GRADE.md`.
10. **No mid-line `--` comments** in Luau; no runtime writes of plugin-only properties (CollisionFidelity, RenderFidelity, SurfaceAppearance maps).

## 10. Budgets

| Item | Budget |
|---|---|
| Visible triangles (whole map) | ≤ 650k (rock shell ≤ 260k, structures ≤ 180k, props ≤ 120k, vehicle ≤ 25k, other ≤ 65k) |
| MeshParts | ≤ 260 |
| Unique textures | ≤ 40 sets of 1024² (shared by material key) |
| Lights | ≤ 28 (≤ 5 with shadows) |
| ParticleEmitters | ≤ 40, total live particles ≤ 2,500 at max quality, halved on low |
| Beams | ≤ 60 |
| Sounds | ≤ 14 looping emitters (water, hum, ambience), rest one-shots |
| FBX imports for the owner/integrator | ≤ 5 files, each < 50 MB |
| Frame time | 60 fps on a mid-range PC at max graphics; the training deck must stay above 60 fps with 6 players fighting |

## 11. The tutorial contract (summary; details in chapter 08)

`workspace.TrainingGrounds.Anchors` holds invisible Parts the tutorial reads **by name**: `Spawn` (0, 11, 72) facing -Z (on the spawn balcony; revision 1, section 15); `Dummy1` (-18, 3, 20), `Dummy2` (0, 3, 14), `Dummy3` (18, 3, 20), all facing +Z (towards spawn); `ExitPortal` (0, 11, 86) facing -Z. Keep any extra anchors the tutorial builder adds (e.g. `ParryDummy`, `UltimateDummy`) and anything marked `KeepOnRebuild=true`. The training deck between z 0 and z 48 (revision 1) is the **clean fighting zone**: no clutter, no low ceilings, no light shafts that blind, and readable characters against the floor (chapter 08).

## 12. Production plan

| Phase | Work | Who | Output |
|---|---|---|---|
| A | Read this brief, the chapters, the vault notes listed in each chapter, and the refs | every builder | receipts started |
| B | Blockout: simple volumes for the whole site in Blender at true scale; render the four sight lines; compare to refs; fix composition **before** detail | Structure builder (with Shell) | `out/blockout_*.png`, approved by the lead |
| C | Detail in parallel by group (Shell, Structure, Computer, Vehicle, Vault+Penny, Water meshes) | up to 3 Blender builders at once | FBX per group + manifest + truth + collision + zfight report |
| D | Figma flat art (screens, emblem, decals, water strip textures) | Figma builder | PNGs + Figma file link |
| E | Merge into ≤ 5 import bundles; zfight on the merged set | lead | bundles |
| F | Import into Studio (the lead, via Asset Manager / Import 3D), apply truth, collision, anchors | lead | `workspace.TrainingGrounds` |
| G | Lighting, water VFX, haze, sound, bats, zone lighting override | integrator | live map |
| H | Tutorial integration and Play test, performance pass, owner review | lead | acceptance |

## 13. Acceptance (the map is not done until all are true, with evidence)

1. The four sight-line screenshots in Studio sit next to the four references and every must-have from section 0 is visibly present in the right place.
2. The first view from Spawn reproduces ref4's composition: computer glow centred and brightest, stairs leading to it, haze, foreground rocks.
3. 0 ZFIGHT / 0 NEAR on every FBX and on the merged import set; no back-face holes from any walkable position (walk the whole map in Play).
4. Collision: you can walk the deck, causeway, stairs, terrace, gantry levels, penny ledge, vault, turntable and driveway; you cannot fall into the abyss from any walkable surface except by deliberately jumping a railing, and if you do, you are returned to Spawn (GroundGuard311 handles void; check it).
5. The tutorial runs end to end on this map (punch 5, moves, combo, parry, dash, ultimate, back to lobby with the PLAY arrow).
6. 60 fps at max graphics on the deck with dummies; memory reasonable; the loading screen's world-ready phase covers this map (it is Persistent like the others).
7. Lighting: eerie and dark, but characters on the deck are always readable (vault note: *Dark-map character separation without glowing avatars*). No blinding white.
8. The owner says it is spot on.

## 14. Vault notes every builder must read (use the vault to its maximum)

General: `99 Vault Administration/Rules/INDEX.md`, `99 Vault Administration/Rules/Owner preferences.md`, `05 Models and Materials/Production Guides/Blender pipeline.md`, `13 Tools and Plugins/Production Guides/Importing into Studio.md`, `11 UI and UX/Production Guides/Figma textures and moderation.md`, `14 Studio Production/Workflows/Reference-first creation and visual acceptance.md`, `06 Maps and Worlds/SMASH Maps/Map placement and loading.md`, `06 Maps and Worlds/SMASH Maps/Gotham City.md` (dark-map lighting lessons), `06 Maps and Worlds/SMASH Maps/Hall of Justice Lobby.md` (the zfight tooling).

World design (`14 Studio Production/Knowledge/Development/World design/`): *Atmospheric depth without erasing navigation cues*; *Clearance envelopes for walking turning and dashing*; *Clutter clusters that leave movement and target silhouettes clear*; *Dark-map character separation without glowing avatars*; *Landmark hierarchy from skyline to local doorway*; *Reserving camera space inside detailed architecture*; *Reusable world kits with controlled local variation*; *Vertical routes need readable landing and exit space*; *Spawn approaches that reveal choices before exposure*; *World acceptance routes before a detailed art sign-off*; *Streaming research under the complete-world preference*.

Modelling (`05 Models and Materials/Development Studies/Modeling and materials/`): *Bevel width and weighted normals as separate choices*; *Collision proxies that respect visible openings*; *Distance simplification that protects the silhouette*; *Keeping lighting out of the base-color map*; *Modular joins without shading or texture discontinuities*; *Pivots and true dimensions through the importer*; *Roughness variation at the scale of the material*; *Separating reversed faces from broken custom normals*; *Smooth shading cannot repair a faceted silhouette*; *Texel allocation by visible information value*; *UV padding that survives distant views*.

Performance (`10 Optimization and QA/Development Studies/Performance/`): *Render cost versus visual complexity*; *Texture memory and reuse decisions*; *Transparency overlap investigation*; *Graceful visual quality tiers*; *Streaming readiness and distant arenas*.

Audio (`12 Audio and Voice/Development Studies/Audio/`): *Environmental transitions without mix jumps*; *Loop lifecycle and cancellation*; *Cold audio starts and loading priorities*.

Onboarding (`07 Game Design and Combat/Development Studies/Player onboarding/`) for the training deck: *The first actionable moment*; *Teaching regular attacks and confirmed outcomes*; *Learning defense through readable outcomes*; *Contextual Q movement instruction*; *Teaching PLAY readiness and map voting*.

Existing assets to reuse: the **Batmobile** `Blender/Batman257/env/batmobile.py` (BM257, ~22 studs long, tumbler/Arkham mass, body + 4 wheels, manifest in `Blender/Batman257/out/BM257_Batmobile_manifest.json`). Check Studio for already-uploaded BM257 meshes before re-exporting. Reuse its armour texture approach.

## 15. Revision 1: blockout-approved layout (2026-10-21)

The lead approved the Phase B blockout (`Blender/Batcave322/Blockout/`) with the changes below. **`Blender/Batcave322/Blockout/out/blockout_layout.json` is the coordinate authority.** Where a chapter, or an earlier section of this file, disagrees with it, the JSON and this section win. The JSON lists every element (name, centre, size, and a box per part), the anchors, the levels, the sight-line cameras and the lights.

Evidence:
- renders: `Blockout/out/blockout_{spawn,east,vault,west}.png`
- side-by-sides with the references: `Blockout/out/compare_*.png`
- notes: `Blockout/out/BLOCKOUT_NOTES.md`
- grades: `Blockout/out/SELF_GRADE.md`
- scene: `Blockout/out/B322_blockout.blend`

### 15.1 Tutorial anchors (these replace the values in section 11)

| Anchor | Position (local) | Facing |
|---|---|---|
| `Spawn` | (0, 11, 72), on the spawn balcony | -Z |
| `Dummy1` | (-18, 3, 20) | +Z |
| `Dummy2` | (0, 3, 14) | +Z |
| `Dummy3` | (18, 3, 20) | +Z |
| `ExitPortal` | (0, 11, 86), on the spawn balcony | -Z |

The clean fight zone is the training deck at x -70..70, z 0..48, top Y 3. Nothing goes in it except the dummies and two soft shaft pools.

### 15.2 Levels

| Surface | Top Y |
|---|---|
| Abyss water | -85 |
| Vault floor | -1 |
| Deck, turntable, gantry L1, vault landing | 3 |
| Spawn balcony | 11 |
| Causeway landing, penny ledge, west bridge | 15 |
| Computer terrace, gantry L2 | 27 |
| Driveway top / tunnel floor | 40 |
| Gantry L3 | 51 |
| Ceiling | 100..175 |

### 15.3 Changes

P = blockout proposal, L = lead revision. All of them are applied in the blockout.

| # | Element | Was (sections 4-11) | Now | Why |
|---|---|---|---|---|
| P1 | Computer terrace | top Y 21 | **top Y 27** (x -45..45, z -148..-108) | From the spawn eye the causeway was a 4° sliver. Y 27 also equals gantry L2, so the bridge between them is level. |
| P2 | Causeway | landing Y 12 | Stair x -12..12, z -30..-49.2 (3→15); landing z -49.2..-74 at **Y 15**; stair z -74..-93.2 (15→27); bridges 36 wide | The landing matches the penny ledge, which allows the Y-15 west bridge (x -95..-18, z -67..-57) and a loop. |
| P3 | Turntable | (115, 3, -35) | **(115, 3, 15)**, r 26, top 3.1; deck bridge x 70..89, z 8..22 | The driveway now recedes into the tunnel as in ref3, instead of being seen side-on. |
| P4 | Driveway + tunnel | (170, 40) → (141, 3): a 52° slope; mouth x 190 | Flat run x 141..150, then a **25° slope (150, 3, 15) → (228, 40, 15)**, 24 wide; it continues into the tunnel at Y 40. **Mouth plane x 228, axis z 15** | A real driveway; "a large driveway" is in the owner's request. |
| P5 | Tunnel waterfall | crest (160, 95, -95) | **(214, 100, -52)**, 10 wide | It sits just left of the ring, as in ref3. |
| P6 | West wing stair | diagonal x -70..-95, z -10..-40 | Stair **x -55..-41 from the deck's north edge (z -15) up to Y 15 at z -34.2**, then a landing to the Y-15 west bridge | The old position blocked the west sight line and the penny. |
| P7 | Penny | not sized | Disc centre **(-135, 30, -55)**, Ø 24, faces the spawn, tilted back 12°. The ledge stays x -150..-95, z -70..-20, Y 15 | Far left at mid-height, as in ref1. |
| P8-P11 | Sight-line aims | "looking east / NW / SE / N" | See 15.4 | Each view matches its reference's left-to-right order. |
| P12 | Rock column (ref3) | none | **(214, -120..175, 110)**, waist r 17 | It sits right of the tunnel ring. |
| P13 | Waterfalls A / B / C | (-175, 120, -120), (-150, 128, -160), (-190, 110, -60) | **(-186, 120, -126) w 26; (-142, 128, -152) w 30; (-198, 110, -61) w 18** | Projected onto the wall, so no fall floats. |
| P14 | Bat-Computer | pylons not fixed (ch07 nominal ±24) | Pylons **x ±40, z -138, Y 27..115** with lamp clusters at Y 96..112; screen wall 58 × 22 centred (0, 46, -146.5); housing to Y 100 | "A huge computer setup"; the lamps sit high, as in ref1 and ref4. |
| P15 | Ceiling "fist" | none | Rock mass (-110, 108, -95), about 115 × 52 × 72 | ref1's top-left overhang; it also frames the spawn view. |
| L1 | Spawn | Spawn on the deck at (0, 3, 70) | **Spawn balcony x -22..22, z 62..90, top Y 11**, with railings on its drops. **Stair x -12..12, z 49.2..62**, 8 risers × 1, tread 1.6. Anchors per 15.1. Clean zone z 0..48. Spawn eye Y 16.5 | ref4 and ref1 are elevated shots; from the deck the lower half of the frame was empty floor. |
| L2 | Foreground rock frame | none | Corner masses at **x ±(44..76), z 70..106**, spikes to Y 39. Rim teeth at z 87.5, x ±26..41, up to Y 10. **Spurs over the abyss at (-96, ≤13, -4) and (92, ≤41, -20)** | The corner masses lie behind and beside a camera at z 72, so the spurs are what frame the spawn view. The west spur is kept low so it does not hide the penny from the west sight line. |
| L3 | Floating deck | not specified | Truss skirts under the deck's west and east edges: x ±68.5, Y -11.8..0, webs every 10 studs. Flank rocks are 14+ studs off the deck sides. Low abyss mist Y -88..-32 | The deck reads as floating. The shell is at least 44 studs from every walkable edge; the exception is behind the vault (22 studs, where the rock wall is intended). |
| L4 | Suit vault | floor Y 3; vault centre (115, 3, 88), 70 × 60 | **Floor Y -1.** Entrance landing x 80..96, z 58..76, top Y 3, at the bridge end. Stair x 84..96, z 76..82.4, 4 risers down. Railings on the landing, the stair and the drop edges. Pods at (95 / 115 / 135, z 101) plus (86, 88) | ref2's foreground railing and step-down. |
| L5 | Tunnel ring | inner 34 / outer 46 | **Inner 54, outer 70, flange to 74**, centre (228, 40, 15); the 25° ramp is unchanged | The ring is about 66% of the east frame height (ref3 about 65%). |

### 15.4 Sight lines (revision 1)

All use a 70° vertical FOV.

| View | Camera | Look-at | Reference |
|---|---|---|---|
| Spawn | (0, 16.5, 72) | (0, 1, -140) | ref4 |
| East | (65, 8.5, 0) | (180, 22, 52) | ref3 |
| Vault | (90, 8.5, 60), on the landing | (120, 1, 112) | ref2 |
| West | (-65, 8.5, 20) | (-54, 24, -110) | ref1 |

### 15.5 Master inconsistencies and how they were resolved

1. **Tunnel ring centre:** z -40 in the ASCII plan, z -35 in the table. Both are superseded: the vehicle-bay axis is now z 15 (P3, P4).
2. **Driveway:** described as "~50 long", but its endpoints give 29 horizontal studs for 37 of drop (52°). Resolved as a 25° slope from (150, 3) to (228, 40), plus a flat run at x 141..150 (P4).
3. **West sight line:** section 4.1 and chapter 07 say "north-west, the left third of ref1", but the lead asked for the full ref1 composition. Resolved with look-at (-54, 24, -110) (P9).

### 15.6 Knock-on edits for the chapters

- **ch03:** terrace Y 27, pylons and screen per P14.
- **ch04:** everything on the z 15 axis, ring per L5.
- **ch05:** penny per P7, vault per L4. (The lead is briefing ch05 directly.)
- **ch06:** waterfalls per P5 and P13. Fall mist L26 goes under fall D at about (214, -12, -52).
- **ch07:**
  - S3 → (0, 15, -62)
  - S4 → (115, 3, 15)
  - L17 kicker at (152, 34, 9)
  - L18 / L19 at x 253 / 303 on z 15
  - pylon lamps at (±40, 107, -133)
  - vault lights 4 studs lower
- **ch08:**
  - anchors, balcony and clean zone per 15.1 and L1
  - the vault's drop edges now carry railings
- **ch02:** the lead is briefing ch02 directly.

### 15.7 Cross-chapter rulings (lead, after all eight chapters landed)

1. **Vault and penny positions:** chapter 05 wins over chapter 02. Chapter 05 sets the pod row, hero pod (89, 96.5), fifth pod (143.4, 89), bench, vault entrance stair (x 84..96, z 76..82.4) and penny landing. Chapter 02's old vault door (z 57..69) and penny landing (z -46.6..-32.6) are superseded. The structure builder takes the stair and landing geometry from chapter 05.
2. **Vault lights:** chapter 05's corrected positions (same light IDs) replace chapter 07's for the vault zone.
3. **Penny collision:** use a cylinder collider (chapter 05), not chapter 08's rotated box.
4. **Chapter numbers vs this section:** where any chapter's number disagrees with section 15 or `blockout_layout.json`, those two win. Chapter 05 counts as part of section 15 for the vault and the penny.
5. **Swing anchors (found in the tutorial play-test):** Spider-Man's and Batman's Q swing (`SSS.Swing310`) only attaches to an **anchored, CanCollide** surface **1–95 studs above** the player, found by a raycast that respects CanCollide. The cave ceiling (100–175) is out of range and has no collision, so without help nobody can swing over the deck and the tutorial's dash step fails for swingers.
   - **Structure (ch02):** add a steel **lighting truss** over the training deck at Y 45–55 (part of "the lighting from above"; it carries chapter 07's shaft fixtures). Keep it outside the shaft beams and the camera space chapter 08 reserves. Give it a collision box, so it doubles as the swing target.
   - Also give collision boxes to the gantry's top frame, the computer-pylon heads, the vault roof truss and the tunnel-mouth lip.
   - **Shell (ch01):** give the large stalactites whose tips hang below Y 90 over walkable zones a simple collision box at the tip (the visual mesh stays CanCollide false).
   - The integrator removes the placeholder `TrainingGrounds.SwingCeiling321` once these exist.
   - **Tag every swing collider with the attribute `SwingTarget=true`.** The client anchor search (`RS.SpiderCombat.Swing310` FindAnchor) skips parts with Transparency ≥ 0.95. Collision proxies are invisible, so without the tag no swing can attach (fixed 2026-10-21: the tag overrides the transparency check).
