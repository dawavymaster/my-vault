> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: reference
updated: 2026-10-16
tags: [ufo-for-eggs, reference, animals, guardian, style, security-scan]
---
# Owner animal models (style reference) - scan + style 2026-10-16
Source: owner's `Animals-Steal A EGG STRXPE (1).rbxm` -> `.tools\UFOForEggs\incoming\owner_animals.rbxm` (357,622 bytes). Owner: "i want animal models to look like this basically".

## 1. SCAN RESULT: CLEAN (VERIFIED)
How: Lune 0.10.5 `roblox.deserializeModel` walk of all 8,069 instances (scratch scripts outside `incoming\`), then re-checked in Studio after `GetObjects` (0 LuaSourceContainers).
- Scripts / LocalScripts / ModuleScripts: **0**. So no `require(id)`, getfenv/setfenv, loadstring, HttpService, MarketplaceService, TeleportService, string.char/byte, encoded blobs.
- RemoteEvent / RemoteFunction / Bindables: **0**. Archivable=false objects: **0**. SurfaceAppearance / Highlight / SpecialMesh: **0**.
- Odd names (harmless, Blender/plugin leftovers): `[UnionOperation] Union` (a Part), `Meshes/Crown`, `T-Rex_Armature|Walk`, `T-Rex_Armature|Idle` (KeyframeSequences).
- Non-geometry content (inert data, no code): 38 Sounds, 11 ParticleEmitters (Zzz sleep VFX `89043828550826`), 11 BillboardGui "AlertGui" + ImageLabel (`84645395159769`, the "!" alert), 2 KeyframeSequences, Humanoids/AnimationControllers, ObjectValue "AnimSaves" (nil).
- Leftover runtime attributes: `GuardState` (Sleeping / one Chasing), `Sleeping`, `TargetPlayer` (one holds a userId 10222595173 - captured mid-play), `AreaId`, `HeadLookAt*`, eye parts `IsEye/OriginalColor/SleepColor/DontModify`, and `_lemonadeUniqueId` on everything (a sync plugin's ids). Data only.
- In Studio: loaded with `game:GetObjects("rbxasset://ufo_import/...")` in EDIT, stripped LuaSourceContainers first (none found), parented to `ServerStorage.OwnerReference.Animals` (9 area Models). REFERENCE ONLY - never used in gameplay as-is. Temp content-folder copy deleted. Place saved.

## 2. What is in the file
Folder `GuardAreas` with 9 area Models, each = one **Guard** (a sleeping area guardian that holds the egg at `EggPoint`; wakes with "!" + chases - Steal An Egg style guards, NOT hatched pets). No rarity/mutation variants exist in the file.
Each Guard: `Model 'Guard'` (PrimaryPart HumanoidRootPart, Humanoid) > `Model 'Model'` (the visible rig: AnimationController + Animator, Root part, MeshParts joined by Motor6D or Bones) + invisible `HumanoidRootPart`, `Collider`, `HumanoidMass`, `EggPoint` (egg seat, 1-2 stud flat part w/ empty Decal), `CENTER`, `Head` (AlertGui + SleepVFX), Sounds `Detected / SleepSound / Hit / FootstepSound / AfterWakeSound`.

| Area | Animal | Visible parts | Size (W x H x L studs, bbox) | vs 5-stud avatar | Rig |
|---|---|---|---|---|---|
| Forest | Chicken (white, red comb) | 11 MeshParts | 2.4 x 3.9 x 4.0 | 0.8x | 4 Motor6D |
| Lake | Swan (long neck) | 12 | 3.0 x 4.5 x 5.2 | 0.9x | 9 Motor6D |
| Desert | Scorpion | 59 | 8.6 x 7.3 x 11.8 | 1.5x | 36 Motor6D |
| Jungle | Tiger | 56 | 6.7 x 7.2 x 13.5 | 1.4x | 24 Bones (skinned) + 56 Motor6D |
| Snow | Yeti (horned, ice glow) | 16 | 13.8 x 13.7 x 6.9 | 2.7x | R15-style limbs, 16 Motor6D |
| Abyss Ocean | Sperm whale | 16 | 12.8 x 11.7 x 37.1 | 2.3x tall | 5 Motor6D |
| Volcano | Cerberus (3 flaming heads) | 80 | 18.7 x 20.2 x 34.3 | 4x | 52 Motor6D |
| Cosmic | Crowned dark giant (humanoid) | 31 | 25.3 x 25.2 x 13.6 | 5x | 15 Motor6D |
| Prehistoric | T-Rex | 50 | 23.6 x 39.1 x 77.4 | 8x | 29 Bones + Idle (122 kf) / Walk (62 kf) KeyframeSequences |
Screenshots: `Screenshots\OwnerAnimals_Small.jpg`, `OwnerAnimals_SmallClose.jpg`, `OwnerAnimals_Big.jpg` (VERIFIED: Studio capture under the owner's lighting, temp lineup deleted after).

## 3. Style analysis (per model)
Triangle counts: not readable offline; meshes are Blender cube-built blocks ("Cube.xxx", "Motormesh"), ~12-150 tris each -> ASSUMED 0.5k-5k tris per animal. MeshPart Size is ~1.4-1.9x its InitialSize (scaled up after import).
- **Chicken (Forest)** - head 1.3 cube on a 1.75x1.6x2.4 body: head ~1/3 of height, ~75% of body width. Stubby 1-stud legs (#F8BA64 orange, same as beak), red comb/wattle #C4281C / #FF0000, body #F8F8F8. Blocky wings as flat slabs. Plastic + Studs MV.
- **Swan (Lake)** - 1.5x1.8x3 body, tall 2.9 neck/head column, orange beak #D5733D, black eye block (0.6x0.3) #000000, dark legs #37383E, body #CACBD1 (renders pale blue under cyan ambient).
- **Scorpion (Desert)** - 59 small segments: body 3.1x1.9x5, 7-segment tail + stinger, big pincers 2.4x1.3x5.5 (half body length each). Two tones: flesh #D5A15D, shell plates #A57E48 laid on top. Eyes = one flat neon black plane 1.9x1.0 on a tan eye plate.
- **Tiger (Jungle)** - 13.5 long, chunky boxy head ~2.5 stud cube with white muzzle #F8F8F8, red mouth #FF5959, pink nose #BE6862; body #FF8833 with separate black #111111 stripe slabs (stripes are their own parts, not texture). Material **Glacier** (+ SmoothPlastic stripes). Legs short (~3 studs, ~40% of height). Long thin segmented tail.
- **Yeti (Snow)** - R15-like humanoid (Upper/Lower arm/leg, Foot), long arms (UpperArm 6 + LowerArm 5.2 vs body 7.5), small head (3.4x4.2) with big curled black horns #212121; light grey body #A3A2A5 with a painted TextureID (only textured model), half-transparent Neon ice blobs #80BBDB on torso/arms.
- **Whale (Abyss Ocean)** - 37 long; giant box head (8x10.5x15) = ~40% of length, torso 8x8x12.5 tapering to tail; grey #9FA1AC 94%, red mouth #970000, white jaw/teeth #F8F8F8, black slit eye (Neon/SmoothPlastic black bar). Fewest parts (16) - big simple blocks.
- **Cerberus (Volcano)** - dark charcoal #3B3636 body, legs 7-7.6 tall (~40% of height), 3 heads with **Neon fire crowns** (#FFFF00 / #FF5959 / #FF4D2A / #FF612C, 31 Neon parts in a `Fires` model), paws #1B2A35, belly/tan #847B73 / #B5A99E.
- **Cosmic giant** - humanoid, navy #1B2A35 body, big Neon grey #9FA1AC aura/fur shell (12.7x18.3), white Neon eyes #E7E7EC, gold-ish Crown mesh (Roblox crown 959221541). Biggest "boss" look.
- **T-Rex (Prehistoric)** - olive #727A42 + dark olive stripes #595F33 + cream belly #C5AE8A, huge head (7.5x6.6x6.8 core, mouth open) with red mouth #FF5959 and white teeth, tiny arms, thick legs; skinned + animated (Idle/Walk).

Shared traits (all 9):
- **Blocky low-poly "cube" meshes** - no smooth sculpts, no outlines, no Highlight, no SurfaceAppearance. Cartoon chunky shapes; every colour region is its own MeshPart.
- **Owner's `Studs` MaterialVariant on 219 of ~327 MeshParts** (base material Plastic) - the same stud texture as the map. Exceptions: Neon (eyes, fire, glow), Glacier (tiger), SmoothPlastic (dark details).
- Flat solid colours, 2-4 per animal: one dominant body colour (50-95% of volume) + one secondary pattern colour (stripes/shell/belly) + red mouth + white teeth/accents + black eyes.
- **Eyes = small black blocks or flat black Neon planes**, placed high on the head front, small (~15-25% of head width each, or one shared bar). No decals for faces (decals in the file are empty `EggPoint` placeholders). Mouths are separate red parts (often open, teeth showing) - aggressive guard look.
- Pose: standing neutral (T-pose-ish for humanoids), mouths open; idle/sleep animated by AnimationController.
- Size ladder: first areas ~avatar size (4-5 studs), mid 7-14, late 20-40 (boss scale). Bigger area = bigger animal.

## 4. HOW WE BUILD OURS (rules for new animals + guardians)
1. **Shape**: build from blocky cube MeshParts or plain Parts (Blender cube-built or Studio blocks) - chunky cartoon, no smooth/realistic meshes, no outlines/Highlights, no SurfaceAppearance. Every colour region = its own part (stripes, belly, shell as separate slabs on top).
2. **Texture**: every part Plastic + owner `Studs` MaterialVariant (1 stud/tile, same as map) except eyes/glow/fire = Neon. No new variants.
3. **Proportions**: head big - 1/3 of height for small animals, up to 40% of length for big heads (whale/T-Rex); legs short (30-40% of height); bodies boxy. Eyes: two small black blocks (or one black Neon bar) high on the head front, each ~0.2 x head width; mouth = separate red part (#FF5959 or #970000) + white teeth for guardians, closed for cute hatched animals.
4. **Budget**: small animal 10-20 parts, mid 30-60, boss 50-80 (max ~80 visible parts, ~5k tris). Rig: `Model` with invisible Root + Motor6D joints (Bones only for big bosses), AnimationController + Animator; guardian wrapper = Humanoid + invisible HumanoidRootPart + Collider + `EggPoint` + `Head` (AlertGui "!" + Zzz particle) like theirs (copy structure, not their asset ids).
5. **Scale vs 5-stud avatar**: zone 1 animals 4-5 studs tall (Wobblechick ~ chicken size, 2.4x3.9x4); mid zones 7-14; Honkzilla / late guardians 20-40 (4-8x avatar). Size grows with zone.
6. **Colours under the owner's lighting** (Saturation +0.7, cyan OutdoorAmbient - `Owner-Look-Assets.md`): their palette renders well as-is (VERIFIED by capture), so use it directly: 2-4 colours, one dominant. Greys go blue-ish (#CACBD1 looks pale blue) - add warmth to whites/greys if they must read neutral. Palette to reuse: white #F8F8F8, black #111111 / #000000, mouth red #FF5959, orange #FF8833, beak/feet #F8BA64 / #D5733D, sand #D5A15D / #A57E48, olive #727A42 / #595F33 / cream #C5AE8A, charcoal #3B3636, navy #1B2A35, ice glow #80BBDB (Neon, 0.5 transparent), fire #FFFF00 / #FF4D2A.
7. **Do not reuse** their mesh/sound/image ids in gameplay (copy look and structure, never assets - master prompt rule 0.2.6). `ServerStorage.OwnerReference.Animals` stays reference only; the owner may later say these exact models can be used.
