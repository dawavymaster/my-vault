---
title: Glow, metallic and special suits
tags: [skins, glow, metal, vfx, prime, lantern]
date: 2026-10-25
---
# Glow, metallic and special suits

## Purpose
Handle the hardest skins (Superman-Prime gold, White Lantern, Lantern Corps energy suits) without the glow or shine erasing the design.

## Mechanism
- Riot: near-permanent transformations and constant glows (Eclipse Leona example) should be avoided; big visual changes belong to empowered states. Noise must not break hierarchy.
- Metal reads by sharp value jumps and reflected light, not by being yellow/grey.
- Glow is a light source: it should be a small, bright area surrounded by darker values, otherwise there is nothing to glow against.

## Application to SMASH
**Superman-Prime** (owner wants gold glare and shine, non-mesh VFX):
- Texture: gold as metal (amber shadow bands, bright edge highlights), keep a dark-ish amber group on the sides and under the belt so the light group stays at the chest.
- VFX: small ParticleEmitter glints (star sparkles) at the shoulders and emblem with short lifetimes; a soft light rim, not a full-body bloom. The glare should pulse occasionally rather than be constant.
- Hair: catalog blond hair; avoid the current pale washed-out tint seen in `glbatman_prime_kc_close.jpg`.
**White Lantern / Lantern Corps**: add pale grey-blue mid tones and darker seams so white panels separate; glow only on the emblem and ring.
**GL Batman**: green field is "energy": flat with a soft inner edge glow line; everything else matte black.

## Failure checklist
- [ ] Whole body emits light (no value structure left).
- [ ] Neon bloom tinting the face/hair.
- [ ] Glow painted into textures instead of runtime non-mesh VFX.
- [ ] Gold drawn as flat yellow.
- [ ] VFX made of meshes (only Green Lantern constructs may be mesh, per vault rules).
- [ ] AI-look tell: generic cyan/purple glow outlines on everything.

## Sources
- Riot clarity article, https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ (avoid near-permanent transformations; noise vs hierarchy). Official.
- Owner preferences 2026-10-25 (Superman-Prime gold effect, non-mesh), `99 Vault Administration/Rules/Owner preferences.md`.
- Visual inspection: `Blender/Skins327/_studio_review_20261025/glbatman_prime_kc_close.jpg`, `lantern_style_reference_previews.jpg`.
- See Track D (non-mesh VFX) for emitter craft.

## Evidence limits
No motion check of the Prime glints was performed in this research pass.

## Next exercise
Paint Prime's gold with metal bands, then review a short normal-speed capture of the glint VFX against the lobby background.

Related: [INDEX](INDEX.md) · [Material texture cues](15%20Material%20texture%20cues%20in%202D.md) · [Value grouping](05%20Value%20grouping%20and%20value%20gradient.md) · [Campaign index](../../../90%20Research%20Archive/Campaigns/Claude%20Research%20Campaign%202026-10-25/INDEX.md)
