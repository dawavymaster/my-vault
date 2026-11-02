> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Animal style spec (from FB_52/FB_53, analysed 2026-10-18). The bar every animal must hit.

## Surface (the "stud" look)
- The whole body is clad in RECTANGULAR BRICK TILES laid in running bond: horizontal courses, joints offset half a brick each row (clearest on the mammoth's head and body).
- Each brick is slightly RAISED with a soft bevel. Thin dark grooves between bricks, plus a light top-edge highlight and a dark bottom shadow, so every brick reads at distance.
- Brick size is constant in world scale: about 6-8 bricks across the elephant's body width and about 2 courses per leg width. Small animals get fewer, never smaller, bricks.
- Per-brick tone jitter of about ±4% value. Hue stays the same.
- Bricks wrap the faces of every part: head, body, legs, ears and trunk.

## Shapes
- Low-poly blocky volumes with bevelled edges. Silhouettes are made from a few big stepped blocks; no thin sticks.
- Big head, chunky square legs, and a slightly wider stepped foot or hoof block at the bottom.
- Ears (elephant/mammoth): thick panels with a RAISED OUTER RIM FRAME and an inset centre in a slightly darker tone, angled out from the head.
- Trunk: a stepped column of 3-4 segments, each a bit narrower, curling at the tip.
- Tusks: smooth ivory, tapered and curved (stacked shrinking blocks), no bricks.
- Giraffe: the neck is a tall brick column, with spots made from darker brick patches. Tiger: stripes made from dark brick rows. Zebra: black/white brick stripes. Squid: a pink brick body with square tentacle columns.
- Snakes/cobras: a segmented brick body in an S-curve, with a hood and a cream belly.

## Eyes (owner: "same clean features")
- One eye per side of the head, flush or slightly raised, about 1/4 of the head height.
- White SQUARE sclera with a thin dark (near-black) rim, like a framed tile.
- Black SQUARE pupil about 40-50% of the white, placed toward the front/inner corner (looking forward), and the same on both sides.
- Optional tiny white highlight square on the pupil (mammoth).
- Eyes are smooth, with no brick texture. No thick white frame and no heavy outline.

## Colour and light
- Saturated base colours, slightly muted rather than neon: elephant slate lavender-blue, mammoth deep red-brown, giraffe tan-orange, tiger orange with black, croc green, cobra purple-blue with cream.
- Strong key light with crisp shadows. Dark background in the showcase only.

## Rarity variants (seen in the back rows)
- GOLD: whole model gold-yellow, with sparkle/glow particles.
- Colour variants: red, green, blue, cyan or pink recolours of the same mesh.
- Mystical/high tiers: particle aura.

## Roster seen
Brontosaurus, T-rex, dinos, sharks, crocodile, zebra, tiger, cow, pig, bear, giraffe, cobra, squid, elephant, mammoth, monkey, dog/fox.

## STUD TEXTURE: close-up research (2026-10-18, crops Owner Images/crop_mammoth.png, crop_elephant.png). This supersedes "running-bond bricks" above
Owner: these are TAE's animals, and the texture has "alternating dark and lighter singular studs".
- The pattern is a GRID OF SMALL SQUARE STUDS, not bricks. Each stud is a separate small square tile, about 0.35-0.5 stud wide, on a regular square grid with a gap of roughly half a stud between studs.
- Each square stud is embossed or inset with a bevel: a light edge on the top-left, a dark edge on the bottom-right. Up close it reads as a square outline, or as "⌐" corner marks where only two edges catch light.
- Per-stud tone ALTERNATES: some studs are a bit lighter than the base and some darker, in a random, checker-ish scatter of about ±8-12% value. The base surface between studs is flat and plain.
- The texture is subtle: from a distance the surface reads as a solid colour with a fine square sparkle pattern.
- It tiles in world space at the same size on every part (head, body, legs, trunk and the ear insets).
- Base shapes are bevelled blocks with soft rounded edges. The ears are a thick bevelled rim around a darker inset panel, and the inset panel has the same studs. The trunk ends in a hollow square nozzle. The tusks are smooth tapered wedges.
- Eyes are smooth white rectangles (taller than wide on the elephant) with a black rectangular pupil toward the inner/front side, no rim, slightly raised.
- Implementation: one tileable 1024 texture set with the square-stud grid, randomised light/dark per stud (in the ColorMap as grayscale, multiplied by part.Color) and a NormalMap with a bevel per stud. Use it as MaterialVariant "UfoStud" on all body parts. Base shapes come from bevelled meshes or parts. Eyes, tusks and nozzle use SmoothPlastic.

## WHY OURS LOOKS WRONG: deep zoom analysis (2026-10-18, Owner Images/z_eleph_head.png, z_mam_face.png). Owner: "studs are bigger and it just looks very flat"
1. TWO texture layers in TAE, not one:
   a. A FINE, faint tile grid over the whole surface: tiny squares, about 8-10 per head face width, almost the same colour as the base (±3%). It gives the surface a subtle "made of small tiles" grain.
   b. SPARSE embossed square studs on top: about 3-5 per face, each about 1/6-1/8 of the face width. They are read through EDGE LIGHTING ONLY: a light edge on one L side and a dark edge on the other ("⌐" marks). Their fill is the SAME colour as the base, not a lighter or darker square. "Alternating" means some studs are RAISED (light top-left, dark bottom-right) and some are RECESSED/inset (dark top-left, light bottom-right). The ear insets show the recessed ones clearly.
   Ours (r5) draws studs as flat lighter or darker COLOUR squares with no visible relief, and they are too big. That is why it looks flat and blotchy.
   Fix: the ColorMap is nearly uniform (fine grid lines at ±3% only). All stud character goes in a STRONG NormalMap (raised and recessed bevels, about a 45° bevel ring 10-15% of stud size). The stud is about 1/2 the current size. Add the fine grid as shallow normal grooves.
2. EVERY EDGE IS BEVELLED with a bright highlight rim. On the elephant head and ears each block edge has a clear light line where the bevel catches the light, which is what makes TAE look 3D. Box Parts have none, so ours look flat. Fix: use a bevelled-cube MeshPart for all blocks (about 6-8% bevel). The rim highlight comes from the bevel normals.
3. FACE SHADING CONTRAST: in TAE the top faces are clearly lighter and the side faces darker, with a darker underside and crevices (AO). Ours is lit flat by a bright cyan ambient. Fix: in the showcase/pen views, check that the shading reads: the top face is about 15-20% lighter than the side. Lighting/Sky stay untouched (owner rule), so get this through the bevels, the NormalMap strength and slightly darker underside parts. Report if the global ambient makes it impossible.
4. Colours are deep and saturated (mammoth 7A2418-ish, elephant 7C7FC0 with a purple ear inset 4B3B6E). Ours is pastel.
5. Ear insets are a much DARKER, desaturated tone of the body colour. The rim is the body colour with a bevel.

## OWNER ORDER 2026-10-18 (images Owner Images/FB_54..60_TAE_ingame.png: TAE in-game gorilla, T-rex, pig, tiger). THIS IS FINAL for the texture
- Owner: "The base doesn't look too bad, just the texture." Use the SAME stud texture our game's GROUND uses (the current ground studs), applied to the animals, and make EVERY OTHER STUD DARKER, like a checkerboard per stud.
- In FB_54/55/56 (dark gorilla/rex) each stud is a small raised rectangle (wider than tall, like the ground's), and alternate studs are lighter/darker in a checker. In the gaps the base colour is flat. The checker contrast is about 10-15% value. The studs are SMALL, about the ground's stud size in world scale.
- Shapes in TAE (tiger FB_58-60, rex FB_54): not only axis-aligned boxes. They use ANGLED and wedge parts: legs angled at the knee and hock, a tapered chest, a chamfered snout, white pointed claw wedges, stripes as dark bars wrapping the body, brows above the eyes (angry or cute), and teeth wedges. Rotated parts give the silhouette motion. Gorilla: big hunched shoulders, long arms, and lighter toe and finger blocks.
- Feet and claws are a lighter tint (gorilla lavender toes, tiger white claws).
