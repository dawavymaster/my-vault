---
title: Lantern method versus shell method (owner verdict case study)
tags: [skins, case-study, owner-feedback, r6, clothing]
date: 2026-10-25
---
# Lantern method versus shell method

## Purpose
Turn the owner's 2026-10-25 verdict (lantern skins "all perfect", 327 shell skins "dogshit", "did you even try") into a reusable explanation of *why* one construction works on a blocky R6 body and the other fails. Read this before any skin task.

## What was inspected (this session)
Images viewed directly:
- `Blender/Skins327/_studio_review_20261025/lantern_style_reference_previews.jpg` (YellowBatman099, Skin089 White Lantern Superman, LanternCorpsSuit115, shell GL Batman, shell OG Cap).
- `Blender/Skins327/_studio_review_20261025/owner_glbatman_shop.png` (the owner's rejected shop capture).
- `Blender/Skins327/_studio_review_20261025/glbatman_rebuilt_lantern_style.jpg`, `thor_cap_glbatman_close.jpg`, `glbatman_prime_kc_close.jpg`.
- `Blender/Lantern327/_play_checks/all8_front.jpg`, `thor_cap_glbat_prime_kc.jpg`, `absww_abssm_absbat_thor.jpg`.
- `91 Shared References/Reference Collections/owner-screenshots/good-superman-hair-example-20261025.png`.

## Mechanism (own words)
A blocky R6 avatar is read as **six flat boxes**. Its charm comes from crisp box edges and a printed graphic on the faces. Three things decide whether a skin reads as "designed":
1. **The silhouette stays the hero's.** The cowl ears, cape, hair and the slim box body are the identity layer. The lantern skins keep them; the rebuilt GL Batman keeps the bat-ears, cape scallops and belt, so it is instantly "Batman in a Lantern suit".
2. **The graphic does the work.** YellowBatman099 is two flat values (yellow and near-black) arranged in one big inverted triangle on the chest with the emblem at its apex, a belt line, and a solid yellow boot block. That is a poster-like value pattern: one focal area, big shapes, a clear top-to-bottom rhythm.
3. **3D is reserved for things that would physically stick out**: belt pouches, ring, emblem, cape, shield. They are small relative to the box and add depth at the focal area (waist and chest) without changing the box silhouette.

The shell method fails for the opposite reasons (seen in `owner_glbatman_shop.png` and the shell GL Batman in the previews):
- The arms and shoulders became rounded black pads about 1.5-2x the arm width, so the silhouette reads as a generic armoured robot, not Batman.
- The shells are glossy black, so under lobby lighting they show specular blobs instead of shape; the printed suit underneath is hidden and the value pattern collapses into one dark mass.
- A pale cyan collar shell sits at the face, the highest-attention spot, in a colour that belongs to neither Batman nor the Lantern palette.
- OG Cap's shell version put bulky white rolled-sleeve shells on the arms; the lantern-style OG Cap later reads much better because the stripes and suspenders are printed and only the shield and pouches are 3D.

## Application to SMASH
- Default construction for every skin: base head pieces (cowl/hair/jaw/cape) + slim R6 body + Figma Shirt/Pants + 0-6 small pieces. See [Skin design brief template](02%20Skin%20design%20brief%20template.md) and [What earns a 3D piece](18%20What%20earns%20a%203D%20piece.md).
- The 2026-10-25 owner line "model more of the suits as real 3D parts" is reconciled by the later, more specific lantern-method line: "real 3D parts" means thin panels, belts, boots, gauntlets, rings, emblems and signature props, not limb or torso shells.
- Where the lantern previews are still weak: White Lantern Superman and LanternCorpsSuit115 are white-on-white with very little value contrast, so at distance they read as a pale block. Use them for construction, not as a value model (see [Value grouping](05%20Value%20grouping%20and%20value%20gradient.md)). Superman-Prime in `glbatman_prime_kc_close.jpg` has the same problem: the gold glow flattens every shape into one yellow mass.

## Failure checklist
- [ ] Any limb or torso piece thicker than ~0.15 stud over the body box? Reject unless it is a true prop.
- [ ] Silhouette from the front at 64 px tall no longer says which hero it is?
- [ ] Glossy or reflective black on large areas (specular blobs instead of form)?
- [ ] A colour at the collar/face that is not in the skin's palette?
- [ ] Printed suit hidden by geometry?
- [ ] More than one focal area competing (chest emblem and a loud boot and a loud shoulder)?
- [ ] "AI-look" skin tell: smooth plastic gradients everywhere, no seams, no ink edges, emblem floating with no surrounding design.

## Sources
- Owner preferences 2026-10-25 lines, `99 Vault Administration/Rules/Owner preferences.md` (read in full for that date).
- Riot, "Dev: Clarity in League", https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/ (read: skins never change the primary silhouette feature; skin changes balanced like a bucket). Official.
- Blizzard concept-artist account (repost), https://devtrackers.gg/overwatch/p/004a3f0d-what-it-s-like-to-work-on-overwatch-as-a-concept-artist (read: skins keep core silhouette; large shapes high, fine detail for close range). Official text via third-party tracker.

## Evidence limits
Stills only; no in-motion or mobile-size check of these captures. The judgement of why the owner liked the lantern skins is an inference from his words plus the images.

## Next exercise
Make a 1-page side-by-side in Figma: shell GL Batman vs lantern GL Batman, both reduced to a black silhouette and to a 3-value map, and confirm that the lantern one reads as Batman at 64 px.

Related: [INDEX](INDEX.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md) · [Silhouette and primary read](03%20Silhouette%20and%20primary%20read.md) · [Batch 2 skin redesign plans](23%20Batch%202%20skin%20redesign%20plans.md)
