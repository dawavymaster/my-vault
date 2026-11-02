> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: audit
updated: 2026-10-16
tags: [ufo-for-eggs, audit, eggs, icons, ui-art]
---
# Egg + icon + UI-art spec (2026-10-16, read-only audit)
Sources: frames `SAEV_02/04/16`, `SAE - Forest nests...`, `SAE - hatch reveal...`; [[references/Owner-Animal-Models]], [[references/Owner-Look-Assets]], [[references/Steal-An-Egg-Look]]; code `UfoWorldBuilder.luau` 811-822, `UfoRun.luau` 128-136, `UfoRunServer.luau` 260-276, `UfoPlotServer.luau` 361-410, `UfoUI.luau` 56-77, `UfoHud.luau`; screenshots `V2_hud_*`, `Models_Animals_Z1`.

## 0. What we have now (VERIFIED by reading code)
- ONE egg model for the whole game: `UfoAssets.Egg` = smooth sphere-mesh oval 3 x 4 x 3, cream, 4 brown SmoothPlastic ball spots + `EggLid` (smooth oval cap). Built by `UfoWorldBuilder` (placeholder). `UfoModelBuilder` builds NO eggs.
- Off-style: smooth sphere mesh, no Studs MV - our animals are already blocky (Models_Animals_Z1), the egg is not.
- Extraction egg (client `R.ensureEgg`): the one Egg, Shell tinted to the rarity colour. Zone ignored.
- Carried egg (server `R.carry`): same Egg, NOT tinted, welded in front of the root part (SAE holds it overhead).
- Growing egg (server `P.spawnEgg` -> `placeModel(..., "Egg", slot, 1)`): same Egg, no tint, scale 1 - Size (Small..Huge) and Mutation not shown; no nest disc.

## 1. How eggs look in Steal An Egg (frames)
- **Shape:** stepped "voxel" egg - 6-8 stacked square-ish tiers, widest just below the middle, narrow top; looks like a pixel-art egg turned 3D. Studs texture visible. No smooth surfaces.
- **Pattern:** 2 colours: base + a diamond / zigzag / X-lattice line pattern (white egg = grey X lines, gold egg = orange zigzag, dark egg = blue-grey blocks). Pattern reads as stripes/chevrons around the tiers, not round spots.
- **Size:** small zone eggs ~1-1.5 studs (held overhead in one hand), normal ~3-4, giant eggs 8-15 studs tall (slow to carry).
- **Placement:** sits on a small brown nest disc (twig ring) on the pen floor; billboard "Egg / 9m 55s" -> "Ready!".
- Owner's models (`OwnerReference.Animals`): no egg meshes, only an `EggPoint` seat (1-2 stud flat part) where the guard holds the egg. Style rules = chunky blocks, every colour region its own part, Plastic + `Studs` MV, Neon only for glow, 2-4 flat colours.

## 2. EGG MODEL SPEC (for the model agent)
Build in `UfoModelBuilder.luau` (register group "Eggs"), one Model per zone; rarity / mutation / size are applied at RUNTIME by one shared function, so 5 models cover 5 x 7 x 3 x 4 looks.

### 2.1 Shared shell (Normal size = 3.0 W x 4.0 H, same box as today so lid/extract/carry offsets still work)
All parts: `Part` Block, Plastic + MaterialVariant `Studs`, Anchored, CanCollide false, CastShadow false. Faces -Z. Pivot = bbox centre, PrimaryPart `Shell` (the widest tier).
| Tier (bottom->top) | Name | Size X x Y x Z | Y centre |
|---|---|---|---|
| 1 | T1 | 2.0 x 0.5 x 2.0 | -1.75 |
| 2 | T2 | 2.7 x 0.6 x 2.7 | -1.20 |
| 3 | Shell | 3.0 x 0.7 x 3.0 | -0.55 |
| 4 | T4 | 3.0 x 0.6 x 3.0 | 0.10 |
| 5 | T5 | 2.7 x 0.6 x 2.7 | 0.70 |
| 6 | T6 | 2.2 x 0.5 x 2.2 | 1.25 |
| 7 | T7 (lid) | 1.5 x 0.4 x 1.5 | 1.70 |
| 8 | Cap (lid) | 0.8 x 0.3 x 0.8 | 2.05 |
- Chamfer feel: each tier also gets a 45-degree-rotated copy (Y rotation 45, size 0.85 x width) so the silhouette reads round from every angle (SAE look). 16 shell parts total.
- Pattern parts = thin slabs 0.06 proud of the face (no z-fight: offset >= 0.05), tagged `Pattern` (so mutations recolour them).
- `EggLid_<Zone>` = T7 + Cap (+ its pattern), separate Model, for the extraction crack-open.
- Budget: <= 30 parts per egg.

### 2.2 Per zone (colours already de-saturated for the owner's Saturation +0.7)
| Zone | Asset | Base shell | Pattern | Pattern layout | Extra |
|---|---|---|---|---|---|
| Farm (Pip Pasture) | `Egg_Farm` (alias `Egg`) | cream #F2E6CF | barn brown #9C6B3E | 5 cow-spot slabs 0.7 x 0.5 on tiers 2-5, uneven, all 4 sides | - |
| Forest (Mossy Hollow) | `Egg_Forest` | moss #93B87A | leaf #5E8C4C + bark #7A5A3A | zigzag band of 0.4 cubes on T4 (leaf), thin bark band on T2 | 2 leaf slabs 0.6 x 0.1 x 0.4 on Cap, tilted 20 deg |
| Desert (Sunny Dunes) | `Egg_Desert` | sand #E9C58E | terracotta #C46F48 | 2 full-ring stripes (T2, T5) + diamond chevrons on T4 | - |
| Frozen (Frosty Peaks) | `Egg_Frozen` | ice white #E2EEF6 | frost blue #7FAFD8 | cross/snowflake slabs on 4 faces of T4 | Cap = Neon #9FD3EE, Transparency 0.35 (ice tip glow) |
| Dino (Stomp Valley) | `Egg_Dino` | olive #8A9354 | dark olive #5B6236 + cream #D8C49A | dark spot slabs T2-T5, cream band on T1 | 3 bone-white #F2EEE2 spikes 0.4 x 0.6 x 0.4 on T6/Cap |

### 2.3 Rarity (runtime decor, shell keeps the zone look - colours from `C.Rarities`)
| Rarity | Added |
|---|---|
| Common | nothing |
| Uncommon | Neon ring under the egg, rarity colour #5AD25A, 0.15 tall, dia = egg W + 0.4 |
| Rare | ring #46A0FF + PointLight (rarity colour, Brightness 1, Range 8) |
| Epic | ring #AA5AFF + light + sparkle ParticleEmitter (Rate 3, Size 0.3, LightEmission 1) |
| Legendary | ring #FFBE28 + light + sparkles + Cap/T7 recoloured gold #F2C14E |
| Mythic | ring #FF466E + light + sparkles + Pattern parts Neon in rarity colour (slow pulse 2 s, client) |
| Secret | shell #1E1E24, Pattern Neon white #E7E7EC, ring black + white light |

### 2.4 Mutation + Size
- Golden: every shell part #F2C14E, Pattern #D9952E, + sparkles. Rainbow: tiers T1..Cap = #E8574F #F2A04A #F2D35A #7BC86A #5AAEE0 #8A72D8 #D872C0 (bottom->top), Pattern white.
- Size: `ScaleTo(C.EGGS.Sizes[].Mult)` (Small 0.8 / Normal 1 / Large 1.35 / Huge 1.8) on all three states. SAE giant eggs are 8-15 studs: owner may want Huge = 3.0 -> TUNING first.

### 2.5 The three states
| State | Where | Spec |
|---|---|---|
| Extraction egg | client `UfoRun R.ensureEgg` | clone `Egg_<zone>`, apply rarity/mutation; rises in the beam; `EggLid_<zone>` pops off on capture. Ring + light shown. |
| Carried egg | server `UfoRunServer R.carry` | clone `Egg_<zone>` + same decor (no ParticleEmitter for perf), held OVERHEAD like SAEV_02/04 (pivot 1 stud above head, welded to Head/UpperTorso), scale by Size. |
| Growing egg | server `UfoPlotServer P.spawnEgg` | clone `Egg_<zone>` + decor, scaled by Size, on a nest disc `EggNest` (cylinder #8A5A3C, 0.35 tall, dia = W x 1.3, + 6 twig slabs #6E4630 around the rim). Growing: slow wobble (client, +-4 deg, 1.5 s). Ready: sparkles + bounce. |
- Code seam: one pure-ish `UfoEggLook.apply(model, rarity, mutation, size, opts)` ModuleScript in ReplicatedStorage used by all three (no inline colours; colours in `UfoConfig.EGG_LOOK`). Asset lookup `Egg_<Zone>` falling back to `Egg`.

## 3. Icons (U.ICON = owner's Free Icon Pack v3.1 "2nd Outline", vault Asset IDs)
| Element | Current | Replacement |
|---|---|---|
| Store tile | Shop 95045525334657 (pack) | keep |
| Index tile | Index 89266684216305 (pack) | keep |
| Eggs tile (right) | Egg 131735323828144 (pack, peach) | keep; SAE = white egg on red - optional ImageColor3 white |
| Animals tile (right) | emoji text "🐾" | PLACEHOLDER - no Paw in our U.ICON; check pack folder for a Paw file, else build a 256 px white paw PNG (Pillow) and upload |
| UFO tile (right) | Rocket 99177275919996 | build a UFO saucer icon (Pillow / Blender render 256 px) |
| Thrust stat row | Rocket | keep (SAE uses shoe; rocket fits UFO) |
| Cash stat row | Cash 100354820407849 | keep |
| Main button (Launch / Stop / Place) | Rocket / Close / Egg | keep |
| Quests tab | Scroll 118991905625462 | keep |
| Settings | Settings 134492666401499 | keep |
| Locks / Rays | Lock 121778610478797 / Rays 121739948461622 (Claude-made) | keep |
| Growing Eggs rows | generic Egg icon | build: ViewportFrame of `Egg_<zone>` with rarity tint |
| Guardian threat widget | text only (`PLACEHOLDER_Icon_Guardian_<Zone>`) | build: ViewportFrame head-shot of the guardian model |
| Drop button (if added, SAE) | - | Trash 126477561231526 (Build a Nest, 1st Outline) |
| Egg reset / night timer (if added, SAE moon) | - | Moon 110021187896510 (Build a Nest) |
| Upgrade sign / button | - | Upgrade 119125916844234 (1st Outline) |
| Pass icons in Store | Crown / Coin / Clover, template passes `Id = 0`, "2x Coins" name | owner art (below); rename to Cash |
| Egg crack decals (`PLACEHOLDER_Decal_EggCrack1-3`) | none | build: crack lines as thin dark parts on the shell, or Pillow PNG + group upload |

## 4. Owner art requests
| Art | Size | Notes |
|---|---|---|
| Game icon | 512 x 512 PNG | UFO beam lifting a stepped egg; we can make a Studio-render draft |
| Thumbnails x3-5 | 1920 x 1080 (16:9) | run + escape chase, pen of animals, giant egg |
| Badge images (Welcome, First Hatch, each zone reached) | 512 x 512 (shown as a circle) | |
| Game pass icons (VIP, 2x Cash, 2x Luck, + any egg passes) | 512 x 512 (circle) | ids + names not decided yet |
| Dev product icons (Skip Growth, Instant Hatch, Cash packs) | 512 x 512 | |
Everything else (eggs, nests, zone signs, guardian/egg icons via ViewportFrame, paw/UFO icons, crack decals, VFX) = we build in-engine or with Pillow/Blender + the group upload key.

## 5. HUD visual fixes (ranked)
1. Animals tile shows an emoji paw (renders differently per platform, not owner style) -> pack/built icon.
2. Pen billboards (V2_hud_pen_billboards) are huge (3 lines, ~2x SAE), overlap each other and the objective banner -> ~50 % size, MaxDistance ~60, SAE order rarity / name / $/s with small rarity line.
3. Bottom-left "+$2" cash pop lands on the Thrust/Range row (overlap) -> pop beside the Cash number, above nothing.
4. Escape HUD (V2_hud_escape): "SAFE IN 0 m" shown while still escaping; threat widget = 3 muddy equal boxes with tiny text -> one big state pill coloured by threat; zone bar label "PIP PASTURE" covered by the player marker ("MP PASTURE").
5. Count badge "0/4" overlaps the paw tile's left edge and is wider than the "2" badge -> same offset/size rule for both.
6. Egg icon peach-on-red is low contrast vs SAE white-on-red -> white tint.
7. Settings gear floats alone top-left next to the Roblox top bar -> move into the left column or top-bar style row.
