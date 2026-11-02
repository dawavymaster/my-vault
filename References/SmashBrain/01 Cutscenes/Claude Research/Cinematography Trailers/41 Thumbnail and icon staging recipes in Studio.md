---
title: "Thumbnail and icon staging recipes in Studio"
tags: [research, thumbnail, icon, staging, composition, claude-campaign, track-j]
date: 2026-10-25
---

# Thumbnail and icon staging recipes in Studio

**Purpose:** turn the owner's thumbnail references and cinematography rules into repeatable staging recipes for thumbnail key art. The output can be a paint-over base for the hand-drawn style the owner accepted, or a direct Studio render where suitable.

## What the owner's references show (inspected 2026-10-25)
Images opened: `11 UI and UX/References/thumbnail-icons/owner-20261011-2.png` and `owner-20261011-6.png` (plus the vault note's art-direction summary of all seven).
- **#2 (two-fighter versus):** two blocky avatars charging diagonally towards each other from the left and right edges. Each is wrapped in an *element-coloured* effect: orange-red fire swirls on one, white wind spirals on the other. Bright sky backdrop, and the effects frame rather than cover the faces. Clear left-vs-right axis.
- **#6 (fist to lens):** a hero's fist punches *at the viewer* with extreme foreshortening. The fist is the biggest shape, the face just behind it is expressive, radial speed lines converge on the face, and enemies are knocked back at the edges. The logo sits bottom-left.
- The vault note's summary of all seven: blocky bodies with expressive illustrated faces, bold outlines, cel shading, saturated colour, strong rim light, foreshortening, oversized foreground hands, diagonals and layered ensembles. Effects never hide faces.

These are the same tools as cinematography notes 05 (low angle), 20 (fist-to-lens) and 03 (clear axis), but frozen in a single frame.

## Recipes (Studio staging, then render or paint over)

**A. Versus diagonal (two heroes):**
- Camera FOV 40 to 50, slightly low (camera at chest height of the shorter hero, tilted up 5° to 10°).
- Heroes on a diagonal: one hero's head in the upper-left third, the other's fist in the lower-right third. Both silhouettes clear of each other.
- Element effects (non-mesh ParticleEmitters or Beams) behind and around each hero, *in their colour*. No effect between the camera and a face.
- Rim lights: a SpotLight behind each hero in the complementary colour.

**B. Fist to lens (one hero):**
- FOV 75 to 85, the fist 0.8 to 1.0 studs from the lens and centred (note 20), the face 2.5 to 3.0 studs away and offset up.
- Radial speed lines added in paint-over (a flipbook in Studio renders flat).
- Background victims at the edges, tilted (roll 8° to 12° gives energy, note 12).

**C. Roster pyramid (6 to 8 heroes):**
- FOV 30 to 35, from 15 to 25 studs to reduce perspective distortion across the group.
- Sizes ordered by fame for the target audience. The top-centre hero gets the brightest rim light.
- Leave the bottom 15% free (Roblox: metadata may cover the bottom).

**Icon (512×512):** one face and one fist, framed tight (the CU size class), readable when downscaled to 150 px.

**Owner-specific constraints:**
- The owner rejected a raw composite of in-game renders for the icon and wanted it hand-drawn (2026-10-17). So **Studio renders are a layout and pose base**. Final art follows the accepted hand-drawn vector direction in Figma.
- No "AI look" (owner UI rule): avoid generic glossy gradients and thin outlined rounded frames.
- Texture and text moderation: no links, hashtags or risky words in the image.

## Failure checklist
- [ ] Effects covering faces.
- [ ] Both heroes at the same depth and size (no diagonal, no depth).
- [ ] Key content in the bottom strip.
- [ ] A raw render shipped where the owner asked for hand-drawn art.
- [ ] Another game's logo or watermark copied from the references.

## Sources (what was read)
- Vault: [Thumbnail and icon references](../../../91%20Shared%20References/Reference%20Collections/Thumbnail%20and%20icon%20references.md) and two reference images viewed directly.
- Roblox thumbnails and icons docs (16:9, bottom area, 512 px icons, 150 px display): https://create.roblox.com/docs/production/publishing/thumbnails, https://create.roblox.com/docs/production/publishing/experience-icons (official).

## Evidence limits
Only two of the seven reference images were viewed in this session. The recipes haven't been rendered.

## Next exercise
Stage recipe A in a test place with Superman vs Homelander, capture at 1920×1080, and compare it side by side with reference #2 for diagonal strength and face readability.

Related: [Roblox image thumbnails and icons](36%20Roblox%20image%20thumbnails%20and%20icons.md) · [Foreshortened fist-to-lens](20%20Foreshortened%20fist-to-lens%20perspective.md) · [Camera angles](05%20Camera%20angles%20for%20status%20and%20scale.md) · [INDEX](INDEX.md)
