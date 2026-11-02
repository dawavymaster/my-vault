---
title: UI anti-AI-look checklist
tags: [ui, checklist, anti-ai, inked-steel, owner-feedback]
date: 2026-10-25
---
# UI anti-AI-look checklist

## Purpose
A pass/fail checklist to run on every Figma frame and Studio capture before showing UI to the owner. The owner banned (2026-10-25) the "AI look": rounded rectangles with a thin coloured outline stroke and corner glints (his examples: VIP ACTIVE pill, [VIP] tag, Weekly Mega Pack card frame, ALL HEROES / CUTSCENE buttons).

## Mechanism
Practitioner critiques describe "AI slop" UI as the statistical average of web UI: the model returns the median style when nothing anchors it. Recurring tells: oversized radius on everything, purple-to-blue or cyan-on-dark glow gradients with no meaning, thin borders/side borders on rounded cards, identical card grids, everything centred, uniform spacing, generic drop shadows, glassmorphism, bounce easing, pulsing "NEW" badges, wide letter-spacing on small caps, all buttons styled primary. The fix in every source is the same: **explicit tokens and a deliberate visual language** chosen for this product, plus real content.

SMASH already has that language: Theme089/Inked Steel and the owner's references (`11 UI and UX/SMASH UI/refs/ref-shop-crates.webp`, `ref-daily-rewards.webp`, `ref-level-and-cash-bars.png`), which use thick dark frames, cut corners, slanted parallelograms, solid colour header bands, chunky bevelled buttons, diagonal background stripes, a pentagon close button and heavy condensed caps with black stroke. These are the opposite of the AI look.

## The checklist (fail any = redo)
**Shape**
- [ ] No rounded rectangle with a thin (1-2 px) coloured or glowing stroke. Outlines are 3 px ink (#050608) or a bevel, never a thin neon line.
- [ ] No corner glints, sparkle dots on frame corners, or light streaks along borders.
- [ ] Corner treatment is deliberate: hard cut corner (26 px per Inked Steel), slant, or square. UICorner radius 0-4 px max except intentional pills (none currently approved).
- [ ] Not every element is a card; containers only where grouping is needed.
- [ ] At least one non-rectangular or angled element per screen (slanted bar, cut plate, hex medallion).
**Colour**
- [ ] No purple-blue or cyan-on-dark glow gradients unless it is a rarity colour with meaning.
- [ ] Gradients are material (gunmetal top-lit, bevelled gold), not decorative.
- [ ] Rarity and tab colours used as solid fields/bands (like the reference's coloured top border), not as thin outlines.
- [ ] Shadows: soft ink shadow toward bottom-right (4,5 px, blur 5, black 80%), not a generic centred glow.
**Type**
- [ ] Oswald Bold caps with 2-3 px black stroke for titles/buttons; Bangers only for callouts; no default Gotham/Inter-like body everywhere.
- [ ] No wide letter-spacing on small labels.
- [ ] Numbers big and confident (currency, timers) with clear hierarchy.
**Layout**
- [ ] Not everything centred; at least one strong alignment edge (left-aligned titles like "SHOP" in the reference).
- [ ] Sizes vary by importance (one hero element per screen; best-value item bigger).
- [ ] Spacing has rhythm (tight inside groups, larger between groups), not uniform.
- [ ] Information stated once (no repeated headers/subtitles).
**Motion**
- [ ] No bounce/elastic on everything; ease-out entrances, quick exits; Back easing only on comic pops (KO starburst).
- [ ] No pulsing badges unless the item truly needs attention now.
**Content**
- [ ] Real hero renders and real numbers, no placeholder icons, no AI art (owner rule).
- [ ] No debug text.

## Application to SMASH
Replace the four owner-named offenders: see [Inked Steel replacement components](31%20Inked%20Steel%20replacement%20components.md). Run this checklist in the [review rubric](44%20Skin%20and%20UI%20review%20rubric.md).

## Sources
- Owner preferences 2026-10-25 UI line, `99 Vault Administration/Rules/Owner preferences.md`; owner references in `11 UI and UX/SMASH UI/refs/` (opened this session: shop crates, daily rewards; current shop capture `11 UI and UX/SMASH UI/refs/current-2026-10-12/shop.png`).
- Impeccable anti-patterns, https://mintlify.wiki/pbakaus/impeccable/concepts/anti-patterns (read: full list of typography, colour, layout, detail and motion anti-patterns). Practitioner guide.
- Noqta, "AI design slop", https://noqta.tn/en/blog/ai-design-slop-overused-ui-patterns-fix-2026 (read: radius, gradients, letter-spacing, pulsing badges, side borders; fixes via tokens). Practitioner blog.
- Superdesign, "Why AI design looks generic", https://www.superdesign.dev/blog/why-ai-design-looks-generic (search summary: model returns the average). Vendor blog.
- LinkedIn counterpoint (search summary: problem is defaults, not the patterns), https://ng.linkedin.com/in/gbemi-daniel. Opinion.

## Evidence limits
Web-UI critiques are adapted to game UI; the decisive authority is the owner's taste and references.

## Next exercise
Run this checklist on the current shop, VIP and pack screens (from captures) and list each failure with a fix.

Related: [INDEX](INDEX.md) · [UI direction - Inked Steel](../../SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) · [UI style guide](../../SMASH%20UI/INDEX.md) · [What makes game UI look authored](30%20What%20makes%20game%20UI%20look%20authored.md)
