---
title: Recipe - swords and blades
tags: [research, claude-campaign, track-o, recipe, weapon, sword, blender]
date: 2026-10-25
---
# Recipe - swords and blades

## Purpose
Build stylised swords, katanas, claws and knives that stay readable as thin objects at gameplay distance, a common problem for blades.

## Mechanism
Blades fail in games because they are thin: a realistic 4 mm edge disappears at distance, and Roblox's automatic detail reduction can thin them further. Stylised games exaggerate blade width and simplify cross-sections; Valve's guide wants weapons to have their own read that complements the hero.

Construction parts: blade (with a fuller groove and edge bevel), guard (crossguard or tsuba), grip (wrap), pommel. Paauwe's Warhammer sword (80.lv) shows a sound stylised process: identify silhouette-defining details for the game camera, block out from concept, support loops on hard surfaces, mirror non-focal parts, seams at 45°+ angle changes, hand-painted albedo with hue-shifted shading, sharp highlights on metal, gradients for depth, roughness from a levelled greyscale of the albedo.

## Application to Smash Universe
**Blade cross-section**: a flattened diamond or hexagon (6 to 8 verts around), never a single sheet. Thickness at least 0.06 stud at the spine; width at least 0.2 stud (more for big swords). Edge bevel: a narrow flat bevel strip along both edges painted bright to fake a sharpened edge highlight.

**Steps**
1. Reference ratios: blade length, blade width, guard width, grip length, as fractions of total length.
2. Blockout: blade as a stretched box tapered at the tip; guard box; grip cylinder; pommel. R6 proxy holding pose.
3. Profile modelling: draw the blade outline from the side view (`outline_extrude()` with the outline points), then shape the cross-section by scaling the centre loop (spine) outward.
4. Fuller: inset a long face on the flat and push it in 0.01 to 0.02 stud.
5. Guard and pommel: lathe or beveled boxes; grip wrap as diagonal bands or a painted pattern.
6. Origin at grip centre; +Y toward the tip.
7. Budget 500 to 2,000 tris.
8. Texture: value gradient bright at the guard and edge, darker at the grip; blade roughness low with a subtle linear brushed variation; edge strip near-white (not pure white).
9. Check at gameplay distance in the hero's attack pose; Precise RenderFidelity if the blade thins at range.

**Claws (Wolverine)**: three tapered prisms per hand, parallel, each at least 0.08 stud wide at the base; weld to the arm end.

**Slash trails are VFX**, not geometry (owner's non-mesh rule); the blade's job is a clean shape the trail can follow.

## Failure checklist
- [ ] Blade a single plane (vanishes edge-on, culls on one side).
- [ ] Realistic thinness that disappears at distance.
- [ ] Edge highlight missing, so the blade reads as a stick.
- [ ] Origin at the blade centre.
- [ ] Modelled slash effects.

## Sources
- [lead] 80.lv, Paauwe Warhammer sword, https://80.lv/articles/recreating-a-warhammer-weapon-in-hand-painted-style-001agt-002mrs-004adk. Read via fetch.
- [official] Valve, Dota 2 Character Art Guide (weapons need a unique read), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.
- [official] Roblox MeshPart RenderFidelity, https://create.roblox.com/docs/reference/engine/classes/MeshPart. Read.
- [vault] Owner preferences 2026-10-17 (non-mesh VFX); Blender/props_lib.py `outline_extrude`, `lathe`. Read.

## Evidence limits
Minimum widths are proposals from R6 scale; not tested at the gameplay camera.

## Next exercise
Render a blade at widths 0.1, 0.2 and 0.3 stud from the gameplay camera in Blender with the R6 proxy and pick the narrowest that still reads.

Related: [Track O index](INDEX.md) · [Recipe - Mjolnir](45%20Recipe%20-%20Mjolnir.md) · [Prop scale on a blocky R6 body](21%20Prop%20scale%20on%20a%20blocky%20R6%20body.md) · [Value structure for props and weapons](35%20Value%20structure%20for%20props%20and%20weapons.md)
