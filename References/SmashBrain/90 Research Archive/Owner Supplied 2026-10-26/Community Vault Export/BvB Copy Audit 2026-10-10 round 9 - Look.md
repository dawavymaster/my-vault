> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# BvB Copy Audit 2026-10-10 round 9 - Look

Round 9 look check after the smooth-mesh upload (63 eggs incl. Narwhal / Armadillo / Planet, 10 smooth flyers via C.FlyerMesh).
Sources: BvB `EVE - BvB front of spawn`, `back of spawn (spender boards)`, `gacha machines (Balls)`, `pick screen (3 cards, dark)`, `pick screen 2 (Free All Balls + Reroll)`, `fight damage numbers only`. Ours: `EVE - Round 9 *` (15 shots: lobby 1-7, pick screen, fight 1-4, shop Flyers prize preview, inventory Flyers, HUD short window overlap).

## Install / mesh check
- Full install (all files + World rebuild). **Root cause found:** in Edit, `require(EggConfig)` returned Studio's cached OLD module (Install reused the instance), so the World builder's `LoadEggMeshes` saw the old asset ids and the World kept the **old meshes** (60 of 63 egg templates stale). Fixed in Install.luau: the ReplicatedStorage modules are recreated on install, so require is always fresh. Re-installed: 0 stale, 0 missing.
- World now on the new meshes: lobby stands (Incubators 24 mesh eggs), decor eggs 4, BundleDisplay 1, Flyers prop 1 (UFOEgg flyer mesh). 60 unused `*_Critter` meshes removed from ReplicatedStorage.EggMeshes (critters gone since hatch removal; they were downloaded by every client for nothing).
- Shop / inventory flyer previews use the smooth flyer meshes (shot: shop Flyers prize preview, inventory Flyers).

## Ranked: what still differs (most noticed first)

| # | BvB does | We do | Fix | File | Confidence + source |
|---|---|---|---|---|---|
| 1  **DONE** | Pick screen: big bold white "Free" over the All Balls button and a big "Reroll" word under its icon, both with a dark outline, overlapping the button edge | Small thin blue "Free" above each button, tiny "Reroll" inside the button | Price/Free labels: white Michroma, ~1.6x size, 3 px dark stroke, overlapping the button top; Reroll word under the icon at ~60% of the button height | EggMatch (pick buttons) | high: BvB pick screen 2 vs Round 9 pick screen |
| 2  **DONE** | (n/a, our progression) | Golden / Rainbow copies in **viewports** (pick cards, corner icon, inventory, aim preview) show the plain egg: only the frame / name / sparkles tell the variant | A ViewportFrame can't draw Highlights. Options: a gold/rainbow UIGradient overlay image clipped to the egg silhouette, or a second baked gold mesh per egg | EggUI eggVP, EggMatch aim | med: Round 9 pick screen + fight corners |
| 3  **DONE** | HUD fits on every window | At a short window (1578x642) the left column runs into the currency: Invite sits on the coins, the "Free Egg" tag on the number | Run the UI checker at short heights; scale the left column with the viewport height or drop Invite under 700 px | EggHud | high: Round 9 HUD short window overlap |
| 4  **DONE** | Fight box: dark navy frame, no bright rim | A bright blue outer rim + lighter bevel round the box | Frame/rim colour to the face's dark navy, keep the bevel shading | EggBoard | med: BvB fight vs Round 9 fight 1-4 |
| 5  **DONE** | Balls are ~150 px tall at 1080p in the box | Eggs ~125 px at the same box size | Egg render scale ~1.15x (render only, not the sim radius) | EggBoard | med: same shots |
| 6  **DONE** | Flyer previews: the rider sits on a flyer at a sensible size | Rider egg tiny next to some flyers (Dragon Ride, Golden Goose) | Scale the rider egg to ~0.5 of the flyer height in previews | EggCosmetics (V.flyer / preview) | med: shop Flyers prize preview |
| 7  **DONE** | Gacha globes packed to the top with balls; gem machine has an arrow emblem inside | Eggs fill ~2/3 of the globe, no emblem | One more egg layer; optional emblem disc | EggWorldBuilder (machines) | low: BvB gacha machines vs lobby 4 |
| 8 | Flyers stand shows the featured flyer (a shark) with a rider on it | A UFO flyer on the crate (now the smooth UFOEgg mesh + dome) | Optional: show the current top flyer with a small egg rider | EggWorldBuilder | low: BvB front of spawn |
| 9 | Pick offers change every round | Our practice match offered the same 3 eggs (Bomb / Narwhal / Piggy) in rounds 1 and 2 | Check if offers are rolled per match or per round in BvB footage; unknown | EggServer (offers) | unknown: one practice match only |
| 10 | Floor a deeper navy glass | Lighter teal-steel floor (tuned in r8 to BvB pixels) | Leave unless a fresh pixel compare says otherwise | EggWorldBuilder | low |

## Round 9 fixes (rows 1-7)
- **#1 pick buttons:** "Free" and the gem price are big white Michroma (54 / 48) with a 5 px dark outline, sitting on the button's top edge; big "Reroll" word (44) over the bottom edge under the icon; Reroll button 160 wide. Reroll economy checked: the retired *Reroll product* is not what the button uses. It costs 3 gems (`C.Match.RerollGems`), uses an old Reroll token first, and is free once a match with the "Free Reroll" pass. No dead purchase, so it stays.
- **#2 variants in viewports:** `U.varGlaze` (EggUI) puts a see-through gold / cycling-rainbow ellipsoid on a mesh egg's body inside every `U.eggVP`/`U.viewport`. It is driven by the fight box's `VarColor` / `VarRainbow`. A mesh's Color would multiply its vertex colours (tested: a texture doesn't turn them off). Covers inventory, pick cards + roulette, corner icons, cosmetics fusion and the Trade picker (your own look; offered copies trade plain). The aim preview is a world model, so it gets the fight box's Highlight fill. Shop / Odds / Offer show plain eggs for sale and Profile has no per-egg view, so nothing to tint there. Shot: inventory Golden Narwhal / Rainbow Robot, pick cards Rainbow Robot + Piggy.
- **#3 HUD short window:** root cause was a resize race. `U.fit` ran before the HUD frame had its new height, so `fitLeft` placed the column from the old height. It now also re-fits on the frame's AbsoluteSize change. Checked by resizing the play window to 1914x642: column 53-437, coins from 460.
- **#4 fight box rim:** the walls' front edges get an unlit SurfaceGui in the face navy (EggBoard decorate); the bevel is kept.
- **#5 egg size:** fight-box eggs are drawn at 1.15x (render only; the sim radius is unchanged). The aim preview uses the same scale so eggs don't jump at launch.
- **#6 flyer previews:** `V.icon` scales the rider egg to about half the flyer's opaque height (never smaller than before).
- **#7 gacha globes:** 15 to 21 pile eggs (full third layer + a 4th layer up to the cap).
- Not done: #8 (optional), #9 (unknown, needs BvB footage), #10 (leave).
- Checks: local PASS, full install incl. World, selftest PASS 255, console clean, UI check iphone_14 / ipad / hd_1080 = 0 high, 2 false-positive med ([[Egg VS Egg UI Check 2026-10-10 round 9]]), HttpEnabled false, saved, not published.

## DONE this round
- **Golden / Rainbow on mesh eggs (fight box):** the shell's Color multiplied the vertex colours (Golden Narwhal = olive green, Rainbow Dragon = plain red). `C.VariantSpecs` now leaves mesh shells in their own colours and sets `VarColor` / `VarRainbow`; EggBoard adds a gold / cycling-rainbow Highlight fill (FillTransparency 0.35). Viewports no longer show the olive egg (plain egg + gold/rainbow frame). Shots: fight 3 (gold Narwhal), fight 4 (rainbow Dragon).
- Flyers prop: smooth UFOEgg mesh hull; blue dome + rim lights kept (the bare mesh read as a flat disc).
- Shop titles raised to 13.5 (the "Flyers" title was behind the UFO dome).
- Floating titles ("Eggs", "Cracks", "Flyers", "Ends in") get a thick dark outline (2 px read hollow; BvB has a heavy outline). "2V2" bigger (11 x 4.4), higher, 6 px outline.
- Install.luau stale-require fix + 60 stale meshes refreshed + unused critter meshes removed (see top).

Checks: local check PASS, selftest PASS 255, console clean (only selftest-injected warnings), HttpEnabled false, saved, not published.
