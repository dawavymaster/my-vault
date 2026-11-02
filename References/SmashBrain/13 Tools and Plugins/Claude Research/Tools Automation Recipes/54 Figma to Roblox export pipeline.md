---
title: "Figma to Roblox export pipeline"
tags: [tools, figma, export, ui, pipeline, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Figma to Roblox export pipeline

## Purpose
This is one repeatable path from a Figma frame to a Roblox asset id used in the game. It covers UI art, 9-slice panels, icons, flipbook frames and clothing, with a check at every step so moderation problems and wrong sizes are caught before upload.

## Pipeline
1. **Design in Figma** ([51](51%20Figma%20MCP%20session%20recipe.md)). Name every export frame `<kind>_<name>_<WxH>`, for example `ui_PanelGold_512x256` or `fb_LanternBurst_cell128`.
2. **Export through `use_figma`.**
   - Use `exportAsync({format: "PNG", constraint: {type: "SCALE", value: 2}})` for UI. Export at 2× and let Roblox downscale. Text-free art survives this well.
   - Use **exactly 1×** for clothing (585×559) and for flipbook cells sized to a power-of-two grid.
   - The constraint can also be `WIDTH` or `HEIGHT` for exact pixel targets.
   - Set `colorProfile: "SRGB"` explicitly when colour matching matters. The default is the document profile.
3. **Decode to disk** (`base64.b64decode`), into a staging folder `art/staging/<date>/`.
4. **Validate with PIL:**
   - size limits: images under 8000×8000, and textures up to 4096 recommended;
   - power-of-two and grid divisibility for flipbooks ([58](58%20PIL%20flipbook%20sheet%20packer.md));
   - the clothing template check ([56](56%20PIL%20clothing%20template%20validator%20and%20seam%20report.md));
   - an alpha sanity check: no fully transparent export.
5. **Moderation review (human and Claude).** No text, links, hashtags, phone numbers, dating, diet or self-harm words. Avoid accidental letter-like shapes in emblems. This rule exists because of a past ToS warning.
6. **Upload** with the Assets API as `Image` ([35](35%20Assets%20API%20upload%20recipe.md)), or the owner uploads by hand. Record the id, moderation state and date in the ledger JSON.
7. **Wire it in Studio** through an installer that reads the ledger. For UI that means `ImageLabel.Image = "rbxassetid://<id>"`. For 9-slice panels it also sets `ScaleType = Slice` and `SliceCenter = Rect.new(left, top, right, bottom)` in **source-image pixels** ([E41 9-slice](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/41%209-slice%20from%20Figma%20to%20Roblox.md)).
8. **Verify in Studio** with Device Simulator captures on phone and desktop ([10](10%20screen_capture%20verification%20loop.md)), and check text readability.

## 9-slice numbers from Figma
If the panel's ornate corners are 48 px at 1× and it is exported at 2×, the source image has 96 px corners, so use `SliceCenter = Rect.new(96, 96, W - 96, H - 96)`. Divide by the export scale if the code works in 1× units. Record the export scale in the frame name or the ledger, because this is the most common 9-slice mistake.

## Applying it to SMASH
- **HUD bars** (health and ultimate): the owner's 2026-10-11 spec has fills that follow slanted gold outlines, darker shading at the bottom, and a red trailing damage segment. These are Figma-first. Export the outline and fill art separately, so the fill can be masked or scaled in Roblox without stretching the outline.
- **Flipbooks** for non-mesh VFX: design the frames in Figma or Blender. Pack them with PIL, not by hand ([58](58%20PIL%20flipbook%20sheet%20packer.md)).
- **One ledger per batch.** Installers read ids from files, never from chat.

## Failure checklist
- Mixed export scales across one UI set.
- SliceCenter in 1× units on a 2× image.
- A document colour profile shifting gold toward orange.
- Uploading before the moderation review.
- Decal ids where image ids are needed.
- Testing only on desktop.

## Sources
- Figma [ExportSettings](https://developers.figma.com/docs/plugins/api/ExportSettings/) (constraint types, colorProfile) and [exportAsync](https://developers.figma.com/docs/plugins/api/properties/nodes-exportasync/), fetched 2026-10-25.
- [Assets usage guide](https://create.roblox.com/docs/cloud/guides/usage-assets): image limits.
- [Texture specifications](https://create.roblox.com/docs/art/modeling/texture-specifications): up to 4096.
- [Figma textures and moderation](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md) and the project memory: the moderation incident.
- [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md): the HUD bar spec.

## Evidence limits
The pipeline assembles documented steps. It hasn't been run end to end in this research.

## Next exercise
Export one 9-slice panel at 2×. Validate it, and compute SliceCenter from the frame's corner size. Write both into a ledger entry, without uploading.

Related: [Track P index](INDEX.md) · [52 templates](52%20Figma%20Plugin%20API%20clothing%20template%20builder.md) · [35 Assets API](35%20Assets%20API%20upload%20recipe.md) · [E41 9-slice](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/41%209-slice%20from%20Figma%20to%20Roblox.md)
