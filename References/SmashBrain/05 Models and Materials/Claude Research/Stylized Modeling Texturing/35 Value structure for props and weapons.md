---
title: Value structure for props and weapons
tags: [research, claude-campaign, track-o, texturing, value, readability]
date: 2026-10-25
---
# Value structure for props and weapons

## Purpose
Plan light and dark values on a 3D prop before colour, so it reads in a busy fight. Track E covered value for printed clothing ([Value grouping and value gradient](../../../11%20UI%20and%20UX/Claude%20Research/Skins%20Clothing%20UI%20Craft/05%20Value%20grouping%20and%20value%20gradient.md)); this note covers 3D props and weapons.

## Mechanism
Valve's Dota guide (official, read in full) gives the clearest stated rules:
- **Value matters more than colour** for focal points, depth and three-dimensionality.
- **Gradient**: heroes go from darkest at the feet to lightest at the head and upper body, which pulls the eye to what matters. Items that don't follow it can still work if other principles keep them readable. Large single-colour areas benefit from a gradient for variety.
- **Value patterning**: the eye looks for boundaries between contrasting blocks. Increase contrast where interest should be (upper torso) and keep low contrast elsewhere. Give each separate piece its own value so it reads as a distinct element.
- **No absolute black or white**: they don't respond to lighting and flatten or blow out.
- **Areas of rest**: large low-detail, low-contrast areas make detailed areas count; detail too small for the camera becomes noise; detail kept close in value to its background adds richness without distraction.
- **Test in greyscale in the game view**, during and after colouring.

## Application to Smash Universe
Per prop, decide three things before texturing:
1. **Focal end**: the part that should be brightest and highest contrast. Mjolnir: the head faces and the strap end; the grip darker. Round shield: the central star and inner ring highest contrast, outer rim mid. Sword: guard and blade edge; grip darker.
2. **Value blocks**: give each material its own value step. Example Mjolnir: steel head light-mid (about 65 to 75% value), knotwork bosses slightly darker, leather grip dark (25 to 35%), strap mid-dark. Each step at least about 15% apart so they separate in greyscale at distance.
3. **Rest areas**: big flat head faces stay quiet (subtle wear only); detail concentrates on the face bosses and the grip wrap.

Value ranges: keep colours roughly between 8% and 92% value (no pure black or white), following Valve. This also suits Roblox lighting, which can clip whites under bright arena suns.

Fighter-specific: the weapon must separate in value from the hero's dominant suit colour. Thor's dark cape and Mjolnir's dark grip can merge; lift the hammer head or add a lighter strap.

Check method: render a greyscale (desaturated) capture at the gameplay camera and at 64 px tall. The focal end should be the first thing you see.

## Failure checklist
- [ ] Pure black (0,0,0) or white (255,255,255) in a texture.
- [ ] All pieces the same value; reads as one blob in greyscale.
- [ ] Highest contrast on an unimportant part (handle end, underside).
- [ ] Detail everywhere, no rest areas.
- [ ] Weapon's value merges with the hero's costume in idle.

## Sources
- [official] Valve, Dota 2 Workshop Character Art Guide, https://help.steampowered.com/en/faqs/view/0688-7692-4D5A-1935. Read in full: value gradient, patterning, no absolute black/white, rest and detail, evaluation in context.
- [community wiki] Polycount, Value correction, http://wiki.polycount.com/wiki/Value_correction. Read: removing unwanted value variation from source images for tiling.
- [vault] E 05 Value grouping and value gradient (clothing). Index entry read.

## Evidence limits
Percentages are original proposals for SMASH, not Valve's numbers (Valve gives principles, not values). Not yet tested in arena captures.

## Next exercise
Make a greyscale value plan image (three or four flat grey blocks mapped onto the blockout) for Mjolnir and the round shield, capture at gameplay distance, and adjust before colour.

Related: [Track O index](INDEX.md) · [Colour palettes and saturation control](36%20Colour%20palettes%20and%20saturation%20control.md) · [Baking light into the colour map](34%20Baking%20light%20into%20the%20colour%20map.md) · [Studio lessons - Valve Dota readability](66%20Studio%20lessons%20-%20Valve%20Dota%20readability.md)
