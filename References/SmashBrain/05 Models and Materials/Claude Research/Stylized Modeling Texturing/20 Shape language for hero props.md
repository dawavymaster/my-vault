---
title: Shape language for hero props
tags: [research, claude-campaign, track-o, modeling, shape-language, design]
date: 2026-10-25
---
# Shape language for hero props

## Purpose
Give each hero's props and arena pieces a consistent family of shapes, so a gadget looks like it belongs to its owner and the game looks authored rather than kit-bashed.

## Mechanism
Shape language is the idea that basic forms carry meaning: squares and heavy rectangles read as stable, strong, defensive; circles read as friendly, soft, energetic or heroic-iconic; triangles and points read as fast, dangerous, aggressive. Track E applied this to the blocky R6 body ([Shape language on a blocky body](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/07%20Shape%20language%20on%20a%20blocky%20body.md)). For props, three extra rules matter:

1. **One dominant shape, one secondary, one accent.** Valorant's art director describes angular forms and clean lines as the fixed foundation of that game's look; Overwatch kept Blizzard's exaggerated silhouettes and gave each hero distinct design language. A prop that mixes all three shapes equally reads as noise.
2. **Size contrast.** Big, medium, small forms (roughly 60/30/10 by visual area). The Dota guide's "areas of rest" idea applies to geometry too: large plain planes make the small detailed areas count.
3. **Exaggerate the identifying feature, simplify the rest.** Stylisation is deciding what to push. Valve: interesting design must remain readable from the game camera; detail too small for the camera becomes noise.

## Application to Smash Universe
| Hero / prop | Dominant | Secondary | Accent | Push |
|---|---|---|---|---|
| Thor / Mjolnir | Heavy box (head) | Cylinder (handle) | Circles (knotwork bosses, strap loop) | Head mass and slight taper; short handle |
| Captain America / round shield | Circle | Concentric rings | Star (points) | Rim thickness and ring steps |
| OG Cap / heater shield | Triangle-shield (flat top, pointed base) | Vertical stripes | Star and rivets | Point at the base, convex body |
| Batman / batarang, grapple | Triangles, points | Thin plates | Small circles (rivets) | Wing points, matte black flatness |
| Green Lantern / ring, battery | Circle | Cylinder (lantern body) | Lantern-emblem shape | The ring's band and the lantern's barrel; GL constructs may be mesh |
| Wolverine / claws | Long triangles | Parallel lines | None | Length and taper |
| Kahndaq arena | Squares (blocks, steps) | Arches (circles) | Gold points (finials) | Weathered mass, rounded wear on edges (owner wants smooth, not faceted) |

Practical modelling rules:
- Make the dominant form first and largest in the blockout ([Silhouette-first blocking](19%20Silhouette-first%20blocking.md)).
- Repeat the hero's accent shape in small places (rivet shapes, bevel profile, emblem) rather than adding new shape types.
- Keep bevel profiles consistent across one hero's props: soft rounded bevels for heroic, friendly heroes; tight chamfers for armoured or tech heroes.

## Failure checklist
- [ ] Three or more shape families competing at equal size.
- [ ] Sci-fi greeble added to a classic comic prop (the AI-look kitbash tell in E 18).
- [ ] Detail evenly spread, with no rest areas.
- [ ] Hero's accent shape absent from their gear.
- [ ] Silhouette depends on tiny pieces.

## Sources
- [official] Valve, Dota 2 Character Art Guide, https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full: areas of rest and detail, weapons with a unique read.
- [secondary] Inverse, Valorant interview, https://inverse.com/gaming/valorant-art-style-interview-moby-francke. Read via fetch: angular forms, clean lines.
- [secondary] Cook and Becker, Designing Overwatch, https://www.cookandbecker.com/en/article/378/designing-overwatch.html, and the GDC 2017 talk listing, https://gdcvault.com/play/1024268/The-Art-of-Overwatch-Evolving. Read via fetch and search summary.
- [vault] E 07 Shape language on a blocky body. Read index entry.

## Evidence limits
The shape meanings are a widely taught convention, not a measured law. The 60/30/10 ratio is a common heuristic, not a quoted studio number. Per-hero tables are proposals to be checked against each hero's references.

## Next exercise
For one hero, lay out every prop (weapon, emblem, belt pieces) in one Blender scene, render silhouettes side by side and check that the shape family is consistent.

Related: [Track O index](INDEX.md) · [Silhouette-first blocking](19%20Silhouette-first%20blocking.md) · [Bevels for stylised hard surface](22%20Bevels%20for%20stylised%20hard%20surface.md) · [Studio lessons - Riot Valorant](63%20Studio%20lessons%20-%20Riot%20Valorant.md)
