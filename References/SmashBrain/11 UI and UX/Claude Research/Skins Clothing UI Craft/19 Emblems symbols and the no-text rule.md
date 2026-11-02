---
title: Emblems, symbols and the no-text rule
tags: [skins, moderation, emblems, roblox]
date: 2026-10-25
---
# Emblems, symbols and the no-text rule

## Purpose
Keep emblems strong while avoiding moderation trouble. The project already received a Roblox ToS warning from texture text (auto-memory, Roblox texture text moderation).

## Mechanism
- Roblox moderates uploaded assets with automated systems and human review before publication (Roblox's AB 582 transparency report).
- Marketplace policy forbids excessive text on items and Roblox branding, and requires IP rights for sold items. Our skins are in-experience assets, not marketplace items, but uploaded images still pass asset moderation.
- A DevForum anecdote describes a decal rejected for "directing users off-platform" with no links, possibly because a pattern looked like a QR/barcode. Anecdotal.
- Project rule (contract 326): no letters, numbers or logos in any texture; the S, W and bat symbols are 3D mesh pieces.

## Application to SMASH
- **Emblems as 3D plates** (thin, bevelled) on the torso: S shields, bat symbols, lantern symbols. A plain geometric symbol (circle, star, triangle, lantern ring shape without letters) may be printed, but default to 3D for the hero emblem.
- **No letters anywhere in textures**: no "S" printed, no watermark (community guides suggest watermarks; we don't), no numbers on boot soles, no tiny "text-like" scribbles.
- **Avoid grid/QR-like patterns** (checkerboards of small black and white squares, barcode stripes) in clothing textures and UI images.
- Avoid words and symbols on the memory list: links, hashtags, phone numbers, dating, diet, self-harm.
- UI images exported from Figma: text should be live TextLabels in Roblox, not baked into images, except stylised logos the owner approves.

## Failure checklist
- [ ] A letter shape printed anywhere (including stylised S).
- [ ] Watermark or signature.
- [ ] Barcode/QR-like pattern.
- [ ] Real brand logos printed (trademark risk).
- [ ] Baked text in UI images.
- [ ] AI-look tell: generated textures with garbled pseudo-text in corners (a classic image-generator artefact, and a moderation risk).

## Sources
- Roblox AB 582 report Q4 2023, https://oag.ca.gov/sites/default/files/Roblox%20AB%20582%20Report%20-%20Q4%202023.pdf/Roblox%20AB%20582%20Report%20-%20Q4%202023.pdf (search summary: automated + human review before publication). Official filing.
- Roblox Marketplace policy, https://create.roblox.com/docs/marketplace/marketplace-policy (read: excessive text, Roblox branding, IP). Official.
- DevForum "Is this even allowed?", https://devforum.roblox.com/t/is-this-even-allowed/4013533 (search summary; anecdote). Community.
- `Blender/Absolute326/CONTRACT.md`; auto-memory note on texture text moderation.

## Evidence limits
Moderation criteria for in-experience images are not public in detail; the rule is precautionary.

## Next exercise
Audit current skin textures in `Blender/Skins327` and `Blender/Absolute326/tex` for any letter shapes or grid patterns (file-only review).

Related: [INDEX](INDEX.md) · [UGC and marketplace rules](27%20UGC%20and%20marketplace%20rules%20for%20SMASH.md) · [What earns a 3D piece](18%20What%20earns%20a%203D%20piece.md)
