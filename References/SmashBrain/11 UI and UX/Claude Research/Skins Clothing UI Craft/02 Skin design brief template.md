---
title: Skin design brief template
tags: [skins, template, brief, workflow]
date: 2026-10-25
---
# Skin design brief template

## Purpose
A fill-in brief to complete **before** opening Figma or Blender for any skin. It forces the decisions that the rejected shell skins skipped: identity, value plan, which parts are printed and which are 3D, and how the result will be judged.

## Mechanism
Studios write a short brief before concepting: what the skin must keep (primary silhouette), what fantasy it sells, its palette and what will be tested. Riot balances every skin "like a bucket" so no discipline overflows clarity; Blizzard concept artists keep the core silhouette and push large shapes high. This template packs those decisions into one page so a reviewer can reject the plan before hours go into the wrong build.

## The template (copy into the skin's note)

```
SKIN: <name>            HERO: <base hero>        RARITY: <tier>
FANTASY (one sentence): e.g. "Batman drafted into the Green Lantern Corps"
REFERENCE PACKET (exact paths + what each shows):
  - References/... .png  -> emblem shape, chest field layout
  - References/... .jpg  -> boot/glove colour split
KEEP FROM BASE (identity layer): cowl/hair/jaw/cape/props: list each
PRIMARY READ (what you see at 64 px): e.g. "black body, green chest triangle, bat ears"
SECONDARY READ (at 200 px): emblem, belt, glove cuffs
TERTIARY READ (close-up/shop): seams, stitching, pouch detail, ring
VALUE PLAN (3 groups, % of front area): dark __% / mid __% / light __%
  value gradient: dark feet -> lighter chest? (Y/N, why)
PALETTE (max 3 hues + neutrals, hex): base __ accent __ highlight __ ink #050608
PRINTED (Shirt/Pants, Figma): torso layout, sleeves, legs, boots/gloves bands
3D PIECES (each with reason + max size): ring / belt / emblem / prop ...
NOT ALLOWED: limb or torso shells, letters, numbers, logos, links in textures
HAIR: catalog asset id + why it matches (see catalog hair guide) | n/a (cowl)
GLOW/VFX: none | non-mesh only, with what it must not hide
SHOP SHOT: camera angle + lighting the owner will see first
ACCEPTANCE: silhouette test, 3-value test, 64 px test, lobby + shop capture,
            side and back view, compare with reference side by side
RISKS: e.g. black-on-black loses belt; white suit loses value contrast
```

## Application to SMASH
Fill this for each 2026-10-25 batch-2 skin (Kingdom Come Superman, Superman-Prime, Green Lantern Batman, OG Captain America, OG Thor) before the rebuild; worked examples are in [Batch 2 skin redesign plans](23%20Batch%202%20skin%20redesign%20plans.md). Owner-specific rules that must appear in every brief: catalog hair only; OG Cap uses only the striped heater shield; no letters or logos printed; keep Theme089/Inked Steel for any shop presentation.

## Failure checklist
- [ ] "Fantasy" is a list of features rather than one idea.
- [ ] No reference paths, or references listed but not opened.
- [ ] Value plan missing, or all three groups within ~15% luminance of each other.
- [ ] 3D list contains anything that wraps a limb or the torso.
- [ ] More than 3 hues plus neutrals.
- [ ] Acceptance says "looks good" instead of named views and tests.
- [ ] AI-look tell: brief copied from another skin with nouns swapped.

## Sources
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ (primary/secondary features, bucket analogy). Official.
- Blizzard concept-artist account, https://devtrackers.gg/overwatch/p/004a3f0d-what-it-s-like-to-work-on-overwatch-as-a-concept-artist (process: understand gameplay/backstory, many variations, playtest). Official text via tracker.
- Game Developer, TF2 three readability levels, https://www.gamedeveloper.com/art/in-depth-how-valve-makes-art-to-enhance-gameplay. Secondary report of Valve talk.

## Evidence limits
The template is an original synthesis; it has not yet been used on a skin the owner reviewed.

## Next exercise
Fill the brief for Green Lantern Batman, then have a reviewer reject or pass it before any Figma work.

Related: [INDEX](INDEX.md) · [Lantern method versus shell method](01%20Lantern%20method%20versus%20shell%20method.md) · [Claude prompt pack](43%20Claude%20prompt%20pack%20for%20skins%20and%20UI.md) · [Skin and UI review rubric](44%20Skin%20and%20UI%20review%20rubric.md)
