---
title: "Night city composition and arena map readability"
tags: [research, animation, modelling, reference-study]
date: 2026-10-15
---

# Night city composition and arena map readability

Related: [Research index](../INDEX.md) · [Evidence ledger](../Records/session6_samples.json) · [Gotham baseline](../../../../06%20Maps%20and%20Worlds/SMASH%20Maps/Gotham%20City.md) · [Optimus baseline](../../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/Optimus%20Prime.md)

## Source and evidence boundary

Reference: [KW Studio — Bayview City night showcase](https://www.youtube.com/watch?v=GqmxaVTvkwE). [Local video](../Media/Tutorials/GqmxaVTvkwE.mp4) and [sixteen inspected overview samples](../Evidence/GqmxaVTvkwE-s6-overview-sheet.jpg). This is a promotional city flythrough, presented by an account advertising environment work. It is useful as a visible example of lighting rhythm and urban depth. It is not independently verified evidence of original asset authorship, a licensed asset source, a successful released game, or reliable driving performance. The seller's on-screen claims remain claims. No map pack was downloaded or purchased.

Only sixteen extracted timestamps were inspected. Some contain promotional text rather than an unobstructed environment. The study does not claim continuous traversal, frame-rate measurement, collision inspection, or knowledge of the hidden map layout. The source is also unusually wide, approximately 1920 by 698 pixels. Its spacious panoramic composition should not be assumed to survive unchanged on a narrower gameplay screen. The original visual observations below concern the inspected views, while the production recommendations are proposed adaptations for SMASH.

## What is visible

The first environment views look along elevated curving roads at night. Amber lighting emphasizes the road surface, parapets, lane markings, and repeating streetlights. Green road signs punctuate the route. Dark towers rise behind the roadway, with scattered lit windows providing a second scale of detail. The curve moves the eye toward an opening between large dark structures. Because the lighting follows the road, the route can be understood before the individual buildings are examined.

Later samples move to narrower street views. Storefront windows emit warmer light than the surrounding facades. Low walls, sidewalk edges, poles, overhead structures, and underpasses create successive foreground and background layers. At approximately 28.5 seconds, a roadside sign occupies a large foreground area while a lit street continues behind it. At approximately 31.9 seconds, a warm storefront anchors the left side and a cooler, dimmer street recedes to the right. Later views place pools of overhead light along the street, separated by comparatively dark intervals.

This produces several kinds of contrast at once: warm road versus cool night, narrow bright windows versus broad dark walls, near architectural edges versus distant tower lights. The city does not need every window to be equally bright to read as inhabited. Repetition establishes rhythm, while larger signs and changes in street direction interrupt that rhythm. There are also very dark regions where a small character could become hard to distinguish. A cinematic flythrough can tolerate such regions more easily than a competitive fighting arena.

## Transfer to Gotham

The existing Gotham note calls for a wet, gritty night environment with detailed weathered Blender meshes, fictional branding, no gore, and no vehicles. Those requirements remain intact. This driving-oriented reference does not authorize adding traffic, a drivable road system, or the seller's buildings. The useful transfer is the organization of light and depth: a readable route, a distinct landmark, restrained window patterns, and a contrast hierarchy that keeps the playable area understandable.

Use Gotham's established landmarks rather than importing unrelated city identity. A distant Wayne building, crane, gargoyle, or Bat-Signal can orient the player. Local encounter spaces need nearer identifiers too: a storefront awning, a stair opening, a warm utility doorway, or an overhead structural beam. Each identifier should be recognizable from more than one approach. A landmark that is only visible in a single cinematic angle is insufficient for players who rotate the camera freely during a fight.

The current map documentation separates client-rendered geometry from server collision and spawn structures. Any future art revision must maintain agreement between those representations. A doorway that looks open must be traversable; a decorative step should not conceal a tall invisible collision face; a roof edge should not appear safe while its collision ends early. The reference cannot resolve these issues because it contains no collision data. Its value is compositional, while local project manifests and runtime tests remain authoritative for gameplay.

## Modelling detail by viewing distance

Build three levels of readable structure. Large masses establish the skyline and combat lanes. Medium forms establish entrances, parapets, recessed storefronts, stairs, vents, and rooftop silhouettes. Small details establish material history: streaking under ledges, worn corners, bolt clusters, chipped trim, and surface variation. Begin with large and medium forms at the gameplay camera distance. If they do not distinguish spaces, adding thousands of tiny details will increase cost without fixing navigation or composition.

For a future Blender building pass, choose a repeatable modular scale and preserve real doorway gaps. Put pivots where modules join or where animation requires movement. Avoid a decorative facade that visually blocks an entrance intended by collision data. Use shallow bevels where they improve important edge highlights, but judge the result under the intended lighting rather than assuming more segments always look better. Export a small representative module first and compare its silhouette, shading, scale, and orientation in Studio before multiplying it across the map.

Surface wear should follow plausible causes. Rain streaks belong beneath exposed edges and drainage paths. Foot-level abrasion belongs near corners people pass, stair treads, and door thresholds. Upper recessed surfaces can remain quieter. Vary large roughness regions so every facade does not reflect light in the same way, but avoid noisy high-contrast textures behind combat silhouettes. This is original art-direction guidance, not a claim that the Bayview source uses a particular material workflow or texture resolution.

## Arena readability and visual effects

A fighting map needs a more deliberate floor treatment than a travel showcase. Reserve clear ground regions for anticipating attacks, tracking an opponent's feet, and judging distance. Dense painted markings, reflective puddles, animated signage, and debris can compete with telegraphs if they occupy the same visual scale. Place the strongest decorative contrasts above or outside the principal combat plane where possible. A bright environmental accent should not resemble an ability warning that players are trained to react to.

Test representative character colors against the map: dark Batman armor, red Flash lighting, green Lantern constructs, and pale or metallic opponents. An environment that looks good with one neutral mannequin may erase another character. Likewise, a warm streetlight can make orange fire appear less distinct. The solution may be a darker background behind an effect, a clearer silhouette, or a different local intensity hierarchy rather than a globally brighter game. These changes require side-by-side captures in the actual scene.

The current Gotham lighting values and light-range restrictions in the vault are a documented baseline, not newly verified settings. Do not replace them from a research note. If a future authorized lighting change is justified, isolate one encounter space and compare it with the existing scene under the same camera, graphics setting, and ability load. Keep the measurement conditions in the note so another developer can reproduce the result.

## What a useful test would prove

Record a route through a representative street, doorway, interior, stair, and roof edge with the actual player controller. Repeat with an opponent and the busiest approved ultimate. Check collision alignment, camera obstruction, landmark visibility, effect readability, and performance on the target device class. Test respawn and map transitions so visual geometry does not arrive after the player can already move into it. A flythrough alone cannot validate these conditions.

The acceptance goal is a city that remains impressive while being fought in. A successful result lets the player recognize where they are, see the opponent, understand an attack, and move through believable architecture. Keep a beautiful establishing angle as one deliverable, then require ordinary gameplay views to meet the same clarity standard. The Bayview samples provide useful lighting and layering cues; they are neither a map blueprint nor evidence that SMASH already satisfies these production requirements.
