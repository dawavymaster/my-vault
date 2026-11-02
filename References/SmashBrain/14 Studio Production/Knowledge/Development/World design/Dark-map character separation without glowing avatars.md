---
title: "Dark-map character separation without glowing avatars"
tags: [development, art, world-design]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Dark-map character separation without glowing avatars

Roblox global lighting separates color, intensity and shadow-related controls. [Official lighting guide](https://create.roblox.com/docs/environment/lighting).

Gotham's SMASH direction is dark and gritty, with characters explicitly not glowing. Character readability should therefore come from scene composition and lighting relationships rather than an automatic luminous outline or emissive body. Review the background behind common fight positions: a dark costume against an equally dark wall may need a lighter environmental plane or a motivated light source nearby.

Keep material response believable. A wet street can create useful broad contrast, but excessive small specular highlights compete with movement and VFX. A bright sign can orient the player while also overwhelming a face if placed directly behind it. Use lights to support route and landmark hierarchy, and compare their effect on several costume colors rather than tuning only one hero.

The failure case is a black-clad fighter disappearing in a visually beautiful alley, followed by a patch that makes every avatar glow and violates owner preference. Another is a highly reflective floor creating so much flicker that attack preparation becomes difficult to read. For future validation, place representative approved hero appearances at several common encounter locations and view them while moving the camera. Compare silhouette recognition before adding combat effects, then repeat with effects. Record whether a proposed adjustment changes environment lighting, background material or hero material. Preserve the map's mood while solving the specific separation problem rather than globally brightening the whole arena.

Related: [Discipline index](INDEX.md) · [Sightline corridors and cover that agree with queries](Sightline%20corridors%20and%20cover%20that%20agree%20with%20queries.md) · [Clutter clusters that leave movement and target silhouettes clear](Clutter%20clusters%20that%20leave%20movement%20and%20target%20silhouettes%20clear.md) · [Atmospheric depth without erasing navigation cues](Atmospheric%20depth%20without%20erasing%20navigation%20cues.md)

## Sources and evidence scope

- [Roblox - Global lighting](https://create.roblox.com/docs/environment/lighting)
