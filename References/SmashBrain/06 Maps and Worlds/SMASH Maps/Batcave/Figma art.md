---
title: "Batcave 322 - Figma art"
tags: [maps, batcave, figma, screens, textures, assets]
date: 2026-10-21
status: phase-D-output
---
# Batcave 322: Figma art (phase D)

Related: [master brief](00%20Batcave%20322%20-%20master%20brief.md) · [03 Bat-Computer terrace](03%20The%20Bat-Computer%20terrace.md) · [04 Vehicle bay](04%20Vehicle%20bay%20-%20tunnel,%20driveway,%20turntable,%20Batmobile.md) · [05 Suit vault and penny](05%20Suit%20vault%20and%20trophy%20ledge%20%28the%20penny%29.md) · [06 Water](06%20Water%20-%20waterfalls,%20abyss,%20mist,%20drips.md) · [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md)

**Figma file:** [Batcave 322 art](https://www.figma.com/design/rNnndzBT6nHSvtto0QANPR). Pages: Tokens, Emblem, 03 Wall screens, 03 Console racks holo, 03 Boot, 03 Sprites, 04 Vehicle bay, B322 Water, 05 Vault screens. Everything is editable vector layers; each screen is a composite frame whose child frames are the exported layers, plus a `*/live` frame holding the TextLabel text (never exported).

**Files:** PNGs in `Blender/Batcave322/Figma/png/`; the machine-readable list with every ImageRect region, position and animation rate is `Blender/Batcave322/Figma/assets.json`; every baked and live string is in `Blender/Batcave322/Figma/strings.json`.

## Assets

| Asset | Ch | Purpose | Size | Asset id |
|---|---|---|---|---|
| `B322_scr_S0_bg` | 03 | S0 TACTICAL (Scr_S0, CanvasSize 1024x576), layer bg | 1024x576 opaque | `rbxassetid://93872768164569` |
| `B322_scr_S0_grid` | 03 | S0 grid layer (tile) | 512x512 | `rbxassetid://132614787308857` |
| `B322_scr_S0_map` | 03 | S0 map layer (invented Gotham) | 1024x576 | `rbxassetid://98600847984796` |
| `B322_scr_S0_hud` | 03 | S0 hud + glass (merged) | 1024x576 | `rbxassetid://91790517230326` |
| `B322_scr_sprites` | 03 | Sprite atlas for all screens | 1024x1024 | `rbxassetid://79225406493676` |
| `B322_scr_scan` | 03 | Scanline tile (all screens) | 16x16 | `rbxassetid://107203018493509` |
| `B322_scr_emblem_atlas` | 03/04 | Bat emblem Bat322 for BOOT and headers | 1024x1024 | `rbxassetid://111091830491757` |
| `B322_scr_S1L_bg` | 03 | S1L PERSONS OF INTEREST (910x1024), layer bg | 910x1024 opaque | `rbxassetid://99783464487044` |
| `B322_scr_S1L_cardsA` | 03 | S1L scrolling card strip, tile A (rows 1-3, subjects 01-12) | 910x696 | `rbxassetid://98999877234202` |
| `B322_scr_S1L_cardsB` | 03 | S1L scrolling card strip, tile B (rows 4-5, subjects 13-20) | 910x464 | `rbxassetid://76227899773948` |
| `B322_scr_S1R_bg` | 03 | S1R SUIT SCHEMATIC (910x1024), layer bg | 910x1024 opaque | `rbxassetid://83391055178566` |
| `B322_scr_S1R_suitAtlas` | 03 | S1R suit turntable atlas (8 frames) | 1024x1024 | `rbxassetid://140184229387804` |
| `B322_scr_S1R_callouts` | 03 | S1R callouts (blink in sequence) | 910x1024 | `rbxassetid://132232281667994` |
| `B322_scr_S2C_bg` | 03 | S2C AUDIO ANALYSIS (1024x224), layer bg | 1024x224 opaque | `rbxassetid://103269813906929` |
| `B322_scr_strips` | 03 | Scrolling strip atlas (S2C, S2R) | 1024x256 | `rbxassetid://113316057083405` |
| `B322_scr_S2L_bg` | 03 | S2L SATELLITE TRACKING (1024x448), layer bg | 1024x448 opaque | `rbxassetid://77237023836233` |
| `B322_scr_S2R_bg` | 03 | S2R CAVE SENSOR NETWORK (1024x448), layer bg | 1024x448 opaque | `rbxassetid://79160469907094` |
| `B322_scr_C1_bg` | 03 | C1 SYSTEM STATUS (512x288), layer bg | 512x288 opaque | `rbxassetid://135319544983401` |
| `B322_scr_C2_bg` | 03 | C2 VEHICLE BAY (512x288), layer bg | 512x288 opaque | `rbxassetid://93588370063224` |
| `B322_scr_C3_bg` | 03 | C3 INPUT DECK (512x128, top face), layer bg | 512x128 opaque | `rbxassetid://94119024768000` |
| `B322_scr_RK_bg` | 03 | RK rack LED windows (1024x472, transparent carrier) | 1024x472 | `rbxassetid://84494283392102` |
| `B322_scr_HT_ring` | 03 | HT holo table ring HUD (1024x597, top face, transparent) | 1024x597 | `rbxassetid://136337444390954` |
| `B322_scr_HT_map` | 03 | HT rotating district map (560x560) | 560x560 | `rbxassetid://98381173796931` |
| `B322_scr_HS1` | 03 | HS1 holo slice, mid-rise contours (512x512) | 512x512 | `rbxassetid://118304544223080` |
| `B322_scr_HS2` | 03 | HS2 holo slice, tower contours (512x512) | 512x512 | `rbxassetid://112970889555279` |
| `VB_TurntableInlay` | 04 | Turntable inlay disc colour map (SteelPlate_Inlay base colour) | 1024x1024 opaque | `rbxassetid://130462624615400` |
| `VB_BatEmblem` | 04 | Bat emblem mask, 24:9 (white on transparent) | 1024x384 | `rbxassetid://130688953649426` |
| `FA_Vault_W1A_SuitBlueprint` | 05 | Vault wall screen W1A (east frame, 4.6x2.9 pane) | 1024x640 opaque | `rbxassetid://140010955230990` |
| `FA_Vault_W1B_DataPane` | 05 | Vault wall screen W1B (3.0x1.7 pane) | 512x288 opaque | `rbxassetid://75068711031136` |
| `FA_Vault_W1C_CowlDetail` | 05 | Vault wall screen W1C (3.0x1.0 pane) | 512x176 opaque | `rbxassetid://101285098907055` |
| `FA_Vault_W2A_BatarangExploded` | 05 | Vault screen post W2A (2.4x1.6 pane) | 512x340 opaque | `rbxassetid://108244944487960` |
| `FA_Vault_W2B_GliderSchematic` | 05 | Vault screen post W2B | 512x340 opaque | `rbxassetid://106275361118755` |
| `b322_fall_body` | 06 | T1 waterfall Body beam (all falls; W4 LowerSpill) | 1024x256 | `rbxassetid://137858412444660` |
| `b322_fall_foam` | 06 | T1 foam bands only (optional extra layer) | 1024x256 | `rbxassetid://112883422707725` |
| `b322_fall_core` | 06 | T2 Core beam (fast bright lanes) | 512x128 | `rbxassetid://96693072590581` |
| `b322_fall_veil` | 06 | T3 Veil beam (spray halo) | 512x256 | `rbxassetid://135844926858104` |
| `b322_crest_roll` | 06 | T4 CrestRoll beam (water rolling over the lip) | 256x256 | `rbxassetid://139194780462248` |
| `b322_ripple` | 06 | T5 abyss ripple Texture (RippleA, RippleB, W4Pool.Ripple) | 512x512 | `rbxassetid://84135094365795` |

## How the screens animate (summary; exact numbers in assets.json)

- **S0:** bg, then grid tile (drift + parallax), map (parallax, focus zoom, glitch), sweep sprite (45 deg/s), marker sprites (4 pulse frames), hud + glass, scan tile, roll band. Live: clock, count, ticker.
- **S1L:** card strip = tiles A (rows 1-3) + B (rows 4-5), stacked twice and scrolled 12 px/s; highlight Frame hops every 3.5 s; detail portrait is an ImageRect crop of the selected card.
- **S1R:** 8-frame suit atlas stepped every 1.5 s with a 0.4 s crossfade; callouts are 5 ImageRect regions that blink in turn; scan plane is a Frame.
- **S2C / S2R:** strips atlas (spectrogram 30 px/s, scope 90 px/s, seismograph), meter and blips are Frames. **S2L:** sat + footprint sprites ride track 1 every 90 s.
- **C1-C3, RK, HT, HS1/HS2:** static bg layers; bars, cursor, scans and LED frames come from Frames and the sprite atlas; HT map and both HS slices rotate together at 9 deg/s.
- **Water (ch06):** strips are white RGB with straight alpha, authored horizontally (U = flow, crest at left) and seamless along U; the ripple tiles both ways.
- **Turntable inlay (ch04):** colour map for the inlay disc; the emblem head is at the image top, which maps to +X (car nose). VB_BatEmblem.png/.svg are the mask and vector source for Blender.

## Checks

- Moderation lint on strings.json: 0 failures (no domains, no letter.letter, no @ or #, no 7+ digit runs, no phone shapes, no banned words). Every PNG checked by eye on a contact sheet. Vault screens, water, emblem and inlay carry no text at all. Silhouettes have no faces.
- Mean luma (Rec. 709, composited exports): S0 0.379 (0.362 with scanlines, target 0.36-0.42); S1L 0.21, S1R 0.178, S2C 0.171, S2L 0.163, S2R 0.191 (target 0.18-0.24); C1 0.139, C2 0.166 (0.16-0.22); C3 0.171 (0.10-0.16). S0 leads every other screen by at least 0.17. No pure-white pixel in any composite. S1R, S2C, S2L and C1 sit slightly under their band and C3 slightly over: trim with SurfaceGui Brightness if the in-game shot needs it.
- Type: Montserrat (headers and labels) and Roboto Mono (data), as the lead asked; ch03 14.2 named Oswald, so live TextLabels should use `Font.fromName("Montserrat")` and RobotoMono to match the baked text.

## Export lessons (add to the pipeline)

- A nested frame exported with `download_assets` inherits its ancestors' fill. Keep composite frames fill-less (layers carry their own background), and keep page backgrounds at opacity 0.
- Water strips get their RGB forced to white after export (alpha contract, ch06 6).

## Pending

- Ch05 other Figma items: BenchDisplay, TabletL/R, Keypad, four shadow boards, PortalGlyph, RestrictedGlyph, HazardStrip, penny heightmaps (2048 grayscale), LecternPlate, ShaftGradient.
- Ch04: VB_DrivePanel (driveway plate mask) and VB_ShaftGrad.
- Ch06: T6 reflection streak and particle sprites P1-P8.
- Ch03: real suit and Batmobile wire renders from Blender (17.4) to replace the vector pseudo-turntable and outline if wanted; RK LED window positions must be checked against the Comp rack FBX.
- Master 6 floor decals (hazard edges, platform glyphs).
