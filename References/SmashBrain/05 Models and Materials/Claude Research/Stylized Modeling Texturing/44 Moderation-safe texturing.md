---
title: Moderation-safe texturing
tags: [research, claude-campaign, track-o, moderation, textures, rules]
date: 2026-10-25
---
# Moderation-safe texturing

## Purpose
Apply the project's moderation rules at the modelling and texturing stage, where they are easiest to break by accident: baked textures, trim sheets, decals on props, and FBX imports that auto-upload images.

## Mechanism
The vault's hard rule: never put into any texture web addresses or domain-like strings, hashtags, @handles, social names, phone numbers, "call/text/visit", mail-in money, dating, diet or weight loss, self-harm words, or gambling. Real brands and IP are allowed. The account received a warning once ([Rules](../../../99%20Vault%20Administration/Rules/INDEX.md)). The Skins327 and Absolute326 contracts go further: no text, letters, numbers or logos in any texture; letter-like emblems (the S, the W, the bat) are 3D pieces, not printed.

Roblox's Textures and Decals page reminds that every uploaded image must follow the Community Rules and Terms of Use. The importer uploads embedded textures even when an import fails ([Importing into Studio](../../../13%20Tools%20and%20Plugins/Production%20Guides/Importing%20into%20Studio.md)), so a bad texture can be uploaded before anyone sees the model.

## Application to Smash Universe
Where text sneaks in during modelling:
- **Reference images used as textures** (a comic panel projected onto a prop, a screenshot of a shield). Never use reference images as textures; they also carry copyright and stray text.
- **Generated textures** (AI image or material generators): can hallucinate letters, signage or watermarks. Inspect at 100% zoom.
- **Trim sheets and signage** in arenas: shop signs, newspapers, posters. Use shapes and symbols; if a sign must look like it has writing, use illegible scribble shapes, never words or numbers.
- **Baked text**: a Blender text object or a decal in the high-poly scene baked into AO or colour.
- **Debug images**: UV checkers with numbers and letters on them. Never export a checker texture embedded in the FBX.
- **Emblems**: build letter-like emblems as 3D plates ([Recipe - 3D emblem plates](51%20Recipe%20-%203D%20emblem%20plates.md)); textures stay shapes and colour.

Procedure before any import:
1. List every image embedded in the FBX (`strip_tex.py` or Blender's image list).
2. View each at 100% and at thumbnail size.
3. Remove checkers, references and anything with glyphs.
4. Prefer stripping textures from the FBX and uploading reviewed images separately.

## Failure checklist
- [ ] A UV checker with numbers embedded in an FBX.
- [ ] A comic reference used as a texture.
- [ ] Letters on an emblem printed instead of modelled.
- [ ] A poster or sign with readable words.
- [ ] Imported before reviewing embedded images.

## Sources
- [vault] 99 Vault Administration/Rules/INDEX.md (moderation list); Blender/Skins327/CONTRACT.md (no text, emblems as 3D); 13 Tools and Plugins/Production Guides/Importing into Studio.md (textures upload on failed imports). Read.
- [official] Roblox, Textures and decals (images must follow Community Rules and Terms of Use), https://create.roblox.com/docs/parts/textures-decals. Read.

## Evidence limits
This note restates vault rules and adds modelling-specific risks; it introduces no new external evidence.

## Next exercise
Add an "embedded image list" step to the validation script (note 69) that prints every image name and size in the export so a reviewer can check them.

Related: [Track O index](INDEX.md) · [Emblems symbols and the no-text rule](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/19%20Emblems%20symbols%20and%20the%20no-text%20rule.md) · [Export checklist](72%20Export%20checklist.md) · [Recipe - 3D emblem plates](51%20Recipe%20-%203D%20emblem%20plates.md)
