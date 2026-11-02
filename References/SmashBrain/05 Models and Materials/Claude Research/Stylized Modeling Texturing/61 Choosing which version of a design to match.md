---
title: Choosing which version of a design to match
tags: [research, claude-campaign, track-o, reference, design, adaptation]
date: 2026-10-25
---
# Choosing which version of a design to match

## Purpose
Superhero props exist in many versions (classic comics, modern comics, films, games, animated series). Picking one, and adapting it consistently to SMASH's blocky style, prevents hybrid designs that match nothing.

## Mechanism
The Studio Mastery packet states the core rule: when sources conflict, say which wins; mixing a film close-up, a comic and a stylised game model without a hierarchy produces a hybrid ([06 A reference-accuracy packet Claude can actually use](../../Studio%20Mastery/Modeling%20and%20Reference%20Accuracy/06%20A%20reference-accuracy%20packet%20Claude%20can%20actually%20use.md)).

Stylised studios adapt outside IP into their house style rather than copying it. Commentary on Fortnite notes that every licensed character gets stylised to fit Fortnite's world (a secondary source). Valorant's art director describes fixed foundations (angular shapes, graphic approach) and accepts limits on how far skins can change a silhouette. Valve lets custom items depart from defaults as long as the hero stays identifiable, balancing a bold change in one place with familiar elements elsewhere.

So adaptation has two layers: **identity features** (what makes Mjolnir Mjolnir: brick head, short handle, strap) which must match the chosen version, and **house-style features** (bevel softness, colour treatment, texture style, proportions for R6) which follow SMASH.

## Application to Smash Universe
Decision order:
1. **Owner's explicit request** wins: "OG classic Thor", "Kingdom Come Superman", "OG WWII Captain America" name the version. References in `SmashBrain/91 Shared References/Reference Collections/` (for batch 2: `Skins batch 2 references.md`) take priority over older references (Skins327 contract).
2. **The base costume already in the game**: a new skin should keep the base's props unless the skin version requires different ones (OG Thor keeps the base Mjolnir; OG Cap replaces the round shield with a heater shield by request).
3. **The most recognisable version** for players if nothing else decides.

Record in the job's receipt: chosen version, primary source image, secondary sources and what each supplies (for example, comic panel for silhouette, toy photo for depth), and house-style changes made.

Identity checklist per prop (must match the version): outline, defining proportions, colour blocking, emblem shape, signature details (stripes, knotwork, star count). House-style changes allowed: bevel size, simplification of small details, R6 scale, texture method, value and saturation management.

## Failure checklist
- [ ] Film details on a classic-comics skin.
- [ ] A different version than the owner named.
- [ ] Base prop replaced without a request.
- [ ] House style applied so heavily the identity features changed.
- [ ] Sources not recorded.

## Sources
- [vault] Studio Mastery 06 (source hierarchy); Blender/Skins327/CONTRACT.md (batch 2 references take priority); Skins327 OGThor build (base Mjolnir retained); Owner preferences 2026-10-25 (named skins, OG Cap heater shield). Read.
- [secondary] PSU, "The secret genius of Fortnite's art style", https://www.psu.com/news/the-secret-genius-of-fortnites-art-style/. Seen via search summary only.
- [secondary] Inverse, Valorant interview, https://inverse.com/gaming/valorant-art-style-interview-moby-francke. Read via fetch.
- [official] Valve, Dota 2 Character Art Guide (summary section on balancing novelty and identity), https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read.

## Evidence limits
The Fortnite claim is from a secondary article seen only as a search summary.

## Next exercise
For each batch-2 skin, write the one-line version decision and primary source into its REPORT.md before any modelling resumes.

Related: [Track O index](INDEX.md) · [Reference-matching protocol for props](58%20Reference-matching%20protocol%20for%20props.md) · [Skins as variations of a hero](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/22%20Skins%20as%20variations%20of%20a%20hero.md) · [Studio lessons - Epic Fortnite](64%20Studio%20lessons%20-%20Epic%20Fortnite.md)
