---
title: Catalog hair selection guide
tags: [hair, ugc, catalog, skins, guide]
date: 2026-10-25
---
# Catalog hair selection guide

## Purpose
Pick the best real Roblox catalog hair (UGC allowed) for each hero or skin, replacing the "basic stupid ugly" free classic hairs (owner 2026-10-25). Hair is never modelled by Claude (owner 2026-10-24).

## Mechanism
- Hair is a **rigid accessory** attached at `HairAttachment`; marketplace rigid accessories are a single mesh up to 4k triangles, textures up to 2048 x 2048, with a defined hair bounding box per body scale (Classic scale: 3 x 5 x 3.5 studs). Classic (blocky) body scale is what our R6 heads use.
- Partial hairstyles (bangs, braids) may be listed as Hat, Face or Hair; full styles as Hair. So **search the Hair category first, then Hat/Face for bangs and add-ons**.
- Public avatar accessories can be loaded in any game (official InsertService documentation), which is how a catalog hair gets into a skin template.
- Community guides suggest browsing by category, sorting by popularity/newest, searching by style words ("slicked back", "curly", "messy") rather than codes. Quality creators check clean topology, tidy UVs and correct attachment.

## Selection steps
1. **Write the target**: from the reference, note colour, length, parting, volume, signature lock (Superman's forelock curl), and how it sits with a cowl/helmet.
2. **Search** the Marketplace Hair category with 3-5 style words + colour; also try Hat/Face for bangs/forelock add-ons. Shortlist 5-8.
3. **Thumbnail triage**: reject anything whose thumbnail is shown only on Rthro/realistic heads with no blocky preview, has visible flat cards with jagged alpha, or is a multi-colour/"aesthetic" trend style that doesn't match the hero.
4. **Insert and test on our R6 head** (in a private test place): front, 3/4, side, back, from above. Check fit with the skin's cowl/helmet (Thor's helm, Cap's helmet).
5. **Quality checks** (see table).
6. **Colour**: does the hair's baked texture match the hero's colour? Many UGC hairs are texture-coloured (cannot recolour); a few classic ones use mesh colour. Prefer a hair already in the right colour.
7. **Record** the asset id, creator, why chosen, and screenshots in the hero/skin note. Mark as UNVERIFIED until the owner sees it.

## Quality table
| Check | Good | Reject |
|---|---|---|
| Silhouette | clear shape with volume and a signature lock | flat helmet-like cap |
| Strand detail | grouped clumps with tapered ends | noisy individual strands or blurry blob |
| Shading | baked soft occlusion between clumps, highlight band | flat single colour or photo texture |
| Hairline on blocky head | sits on head edge, covers top, no gaps at sides | floating, clipping into face |
| Style match | matches reference era and character | trendy "e-boy/aesthetic" style for a classic hero |
| Back view | finished nape | hollow or missing back |
| With headwear | works with the hero's cowl/helm or with a hat-hair combo | clips through |

## Application to SMASH (targets, ids to be found)
- **Superman (base, KC)**: black slicked-back with a forelock curl (owner example `91 Shared References/Reference Collections/owner-screenshots/good-superman-hair-example-20261025.png`: clumped black strands with a dropped front curl). KC: same, ideally with grey temples.
- **Superman-Prime**: light blond slicked; flame-like spiky only if a quality catalog option exists.
- **OG Thor**: long straight blond past the shoulders, works with a winged helm (check helmet + hair overlap).
- **Wonder Woman/Absolute WW**: long voluminous black curls (current one in `absww_abssm_absbat_thor.jpg` reads well).
- **Green Lantern (Hal)**: short brown side-parted; works with domino mask.
- Cowled heroes (Batman skins): no hair; the cowl is the head piece.

## Failure checklist
- [ ] A basic free classic hair chosen because it was first in search.
- [ ] Hair modelled or edited by Claude.
- [ ] Not tested on our blocky R6 head.
- [ ] Wrong colour baked in.
- [ ] Asset id not recorded.
- [ ] Layered hair that may not render on R6 (verify).
- [ ] AI-look tell: claiming a specific asset id without having seen it in the catalog.

## Sources
- Rigid accessory specifications, https://create.roblox.com/docs/avatar/rigid-accessories/specifications (read: 4k triangles, 2048 textures, HairAttachment, hair bounding boxes by body scale). Official.
- Marketplace policy, https://create.roblox.com/docs/marketplace/marketplace-policy (read: hair categories, Hat/Face/Hair for partial styles). Official.
- InsertService reference (search excerpt: avatar accessories loadable from any game as they are public), https://create.roblox.com/docs/reference/engine/classes/InsertService. Official, excerpt.
- ExitLag hair guide, https://www.exitlag.com/blog/roblox-hair/ (search summary: browse by category, sort, preview). Community/commercial lead.
- DevForum "UGC hair help", https://devforum.roblox.com/t/ugc-hair-help/2725562 and freelancer listing (search summary: clean topology, UVs, attachment). Community lead.
- Owner preferences 2026-10-24 and 2026-10-25 hair lines.

## Evidence limits
No catalog browsing was performed (search budget exhausted; catalog browsing is also a live-site task). No asset ids are proposed. Whether texture-coloured UGC hair can be recoloured depends on the item.

## Next exercise
In a session with Studio access, shortlist 5 Superman hairs matching the owner's example and record ids and captures in `04 Characters and Pop Culture/SMASH Roster/Superman.md`.

Related: [INDEX](INDEX.md) · [Hair loading and fitting on R6](25%20Hair%20loading%20and%20fitting%20on%20R6.md) · [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
