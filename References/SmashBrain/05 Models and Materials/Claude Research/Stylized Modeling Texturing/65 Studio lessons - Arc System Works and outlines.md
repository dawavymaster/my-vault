---
title: Studio lessons - Arc System Works and outlines
tags: [research, claude-campaign, track-o, studios, anime, outlines, inverted-hull]
date: 2026-10-25
---
# Studio lessons - Arc System Works and outlines

## Purpose
Learn from the anime fighting-game studio that made 3D look hand-drawn (Guilty Gear Xrd onward), and decide which parts are usable on Roblox, which has no custom shaders.

## Mechanism
**Guilty Gear Xrd (GDC 2015, Junya Motomura)**: the team rebuilt a 2D fighter in full 3D while keeping its 2D look. The guiding idea, per the handout summary, was to remove anything that looks 3D, often by hand-crafting. Custom cel shaders were central. Detailed methods in the handout (custom vertex normals, shadow control) could not be opened this session (the ggxrd.com server refused the connection).

**Arc System Works toon line lecture (English slides, read via summary)**:
- **Inverse hull outlines**, used across their flagship fighters since Xrd: a copy of the mesh pushed outward along normals and rendered back faces only; the rim that sticks out reads as a line.
- Vertex colour alpha controls line thickness per vertex (0 removes it, 0.5 default, 1 about doubles). Another channel pushes the hull away from the camera to hide inner lines (hair, eyelids).
- Close gaps in valleys and openings (wrinkles, muscle grooves, sleeve rims) by zeroing thickness there.
- Hard edges or custom normals break the hull (it splits or expands wrongly); they store a separate smooth normal set for the outline only.
- Line width should scale with camera distance and FOV.
- Thinner lines for hair and small parts, thicker for large volumes; keep a matching preview in the modelling tool.

## Application to Smash Universe
Roblox can't run custom shaders, so line control by vertex colour isn't available. Options:
1. **Mesh inverted hull** (a separate MeshPart): duplicate the prop, push vertices out along smooth normals by 0.02 to 0.05 stud (Solidify with negative offset and flipped normals, or Displace along normals), flip normals, colour black, SmoothPlastic, CanCollide off. Because Roblox culls back faces, only the outer rim shows. Cost: doubles triangles and adds a draw call per object. Thickness is fixed in studs, so it thins at distance.
2. **Highlight instance** (Roblox's built-in outline effect): screen-space outline and fill; the API page says at most 255 Highlight instances display on a client at once.
3. **Painted lines** in textures (Valve's crisp graphic patterns; 80.lv artists' ink lines).

Owner context: Green Lantern's green outline was removed in favour of an aura (2026-10-17). Outlines are therefore not a default SMASH look. Use them only where the owner asks (a comic-panel cutscene style, a shop showcase), and test on one prop first.

**Transferable without shaders**: "remove what looks 3D" maps to flat comic colour on skins, soft gradients over hard specular, and avoiding noisy realistic detail. The modelling rule from the line lecture also transfers: give hull outlines their own smooth normals (bevel or smooth before pushing out) or they split at hard edges.

## Failure checklist
- [ ] Outline hull built from a hard-edged mesh (splits at corners).
- [ ] Outlines added to heroes by default, against the owner's GL aura decision.
- [ ] Hull collidable or casting shadows.
- [ ] Hull thickness tuned for close-up only.

## Sources
- [official summary] Arc System Works, Guilty Gear Xrd GDC 2015 announcement, https://www.arcsystemworks.com/guilty-gear-xrd-art-talk-at-game-developers-conference-2015/. Read via fetch (overview only).
- [official] ASW Academy, Guilty Gear Toon Line Control Techniques (English), https://docswell.com/s/ASW_Academy/5LVY67-GG-Toonline-Eng. Read via fetch summary.
- [official, not opened] GDC Vault, GuiltyGearXrd's Art Style, https://gdcvault.com/play/1022031/GuiltyGearXrd-s-Art-Style-The; handout PDF https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf (connection refused).
- [official] Roblox, Highlight API, https://create.roblox.com/docs/reference/engine/classes/Highlight. Read the limitations section (255 simultaneous).
- [vault] Owner preferences 2026-10-17 (GL outline replaced by aura). Read.

## Evidence limits
The mesh inverted hull on Roblox is a well-known community technique but was not tested here.

## Next exercise
Make an inverted hull for a test hammer in Blender, import it in a scratch place, and capture at 10, 30 and 80 studs to judge whether fixed-width lines are acceptable.

Related: [Track O index](INDEX.md) · [Hand-painted versus PBR on Roblox](33%20Hand-painted%20versus%20PBR%20on%20Roblox.md) · [Smoothing and custom normals through import](17%20Smoothing%20and%20custom%20normals%20through%20import.md) · [Cel versus soft shading](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/11%20Cel%20versus%20soft%20shading.md)
