> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Egg VS Egg - Game Page Draft (2026-10-10)

DRAFT ONLY. Nothing was changed on the live page, uploaded or published.

## BvB page (universe 10685282333, fetched from the Roblox APIs)

| Field | Ball VS Ball |
|---|---|
| Title | `Ball VS Ball` (3 words, plain "X VS X") |
| Genre | Party & Casual (genre "All"), max 25 players, free |
| Stats now | 101M visits, 50.7k playing, 155k favourites |

Description (exact structure: 1 hook line, blank, 5 emoji bullets, blank, 1 group-reward line; no codes in the text):

```
Pick a ball. Watch it fight!

⚔️ Auto-battle PvP in 1v1 and 2v2
🎲 Choose 1 of 3 random balls each round
🎯 Or pick any ball from your collection, free once per match
🎁 Collect 40+ balls, each with its own skill
🔄 Trade balls with other players

👥 Join the group for a free reward!
```

Icon style: a close-up clash (red spiked ball hitting a yellow grinning ball) with speed lines and sparks, blue sky + grey tile floor, NO text.

![BvB icon](bvb/icon.png)

Thumbnail style: 2 shots, NO text. (1) the grey arena frame seen from the front, two balls with a dashed arrow, a blue and a red Roblox avatar on pedestals either side, sky and clouds. (2) the same clash as the icon, wide.

![BvB thumb 1](bvb/thumb1.png)
![BvB thumb 2](bvb/thumb2.png)

Note: BvB has no codes section on the page, codes live in-game. Ours adds one, as requested.

## Our draft

### Title options
1. **Egg VS Egg** (matches BvB's format; recommended)
2. **Egg VS Egg: Hatch & Fight**
3. **Egg VS Egg! Pick an Egg**

Genre: Party & Casual (same as BvB). Max players: 25 if our servers allow.

### Description (paste-ready)

```
Pick an egg. Watch it fight!

⚔️ Auto-battle PvP in 1v1 and 2v2
🎲 Choose 1 of 3 random eggs each round
🎯 Or pick any egg from your collection, free once per match
🎁 Collect 80+ eggs, each with its own power
🔄 Trade eggs with other players
🔥 Win streaks, daily quests and rewards, and a free egg for you AND a friend when you invite them

🎟️ CODES (type them in the Gift menu):
UPD1 - 100 coins
UPD2 - 100 coins
UPD3 - 100 coins
New code every update!

👥 Join the group for a free reward!
```

Facts checked in EggConfig.luau: UPD1/UPD2/UPD3 = 100 coins each, no end date; 85 eggs defined (so "80+"); 1v1 and 2v2, trading, invite reward, win streak, daily quests all exist. Update the codes list when a new UPDn is added.

### Icons v2 (512x512, smooth v2 eggs, BvB style: clash on sky + tile floor, NO text)
| Icon 1 clash | Icon 2 head-on |
|---|---|
| ![icon 1 v2](icons/v2_icon1_clash.png) | ![icon 2 v2](icons/v2_icon2_headon.png) |
| ![icon 1 v2 logo](icons/v2_icon1_clash_logo.png) | ![icon 2 v2 logo](icons/v2_icon2_headon_logo.png) |

Bottom row = same with a small logo, for choice. Icon 1 is the closest copy of BvB's icon (red flyer with speed lines hits yellow).

### Thumbnails v2 (1920x1080, NO text)
| Plain | Small logo |
|---|---|
| ![thumb 1 v2](thumbs/v2_thumb1_arena.png) | ![thumb 1 v2 logo](thumbs/v2_thumb1_arena_logo.png) |
| ![thumb 2 v2](thumbs/v2_thumb2_clash.png) | ![thumb 2 v2 logo](thumbs/v2_thumb2_clash_logo.png) |
| ![thumb 3 v2](thumbs/v2_thumb3_2v2.png) | ![thumb 3 v2 logo](thumbs/v2_thumb3_2v2_logo.png) |
| ![thumb 4 v2](thumbs/v2_thumb4_lineup.png) | ![thumb 4 v2 logo](thumbs/v2_thumb4_lineup_logo.png) |

1. Arena frame from the front, Dragon -> Chick dashed arrow, team eggs on blue/red pedestals (copy of BvB thumb 1; eggs stand in for the avatars). 2. The icon clash, wide (copy of BvB thumb 2). 3. 2v2 in the arena on the tile floor. 4. The collection lineup.

### v1 (old, kept for reference)
#### Icons v1 (old, voxel eggs, big text)
| Icon 1 | Icon 2 |
|---|---|
| ![icon 1](icons/icon1_battle.png) | ![icon 2](icons/icon2_vs.png) |

BvB has no text on its icon. Both of ours have big text because you asked; drop the text for a closer copy.

#### Thumbnails v1 (old, voxel eggs)
![thumb 1](thumbs/thumb1_faceoff.png)
![thumb 2](thumbs/thumb2_board.png)
![thumb 3](thumbs/thumb3_collect.png)
![thumb 4](thumbs/thumb4_smash.png)

1. Face-off with VS burst. 2. Real Studio board between two eggs (closest to BvB thumb 1). 3. Blurred real lobby with an egg lineup. 4. Smash (closest to BvB thumb 2).

## Caveats
- v2: whole scenes (eggs, tile floor, arena, pedestals) rendered in headless Blender 5.2 Cycles from the v2 egg FBX meshes (`.tools/EggVsEgg/blender/fbx/`) at full size; sky = the old FLUX `work\bg1.jpg`; speed lines, sparks, arrows and the small logo drawn with Pillow. Re-run: `blender -b --factory-startup -P Launch\work\v2\scene.py` then `python Launch\work\v2\comp.py`.
- v1: eggs cut from the 160 px voxel sheet and upscaled (chunky); backgrounds/burst from Cloudflare FLUX; scripts in `Launch\work\`.
- BvB images in `Launch\bvb\` are downloaded for comparison only, never to upload.
