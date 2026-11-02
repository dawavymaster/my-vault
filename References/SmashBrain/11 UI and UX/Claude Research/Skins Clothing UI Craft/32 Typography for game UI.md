---
title: Typography for game UI
tags: [ui, typography, fonts, readability]
date: 2026-10-25
---
# Typography for game UI

## Purpose
Type rules that make SMASH menus and HUD look designed and stay readable at speed and on phones.

## Mechanism
- Condensed sans-serifs dominate fast HUDs (racing, shooters) because numbers and labels stay legible at speed and over busy backgrounds; Oswald and Barlow Condensed are typical choices (font-marketing guides, community evidence).
- Number-heavy UIs need unambiguous digits (0/O, 1/l) and even stroke weight; thin strokes drop out at small sizes and in motion.
- Assign roles (heading, info, numeric, emphasis) with fixed size/weight/colour rules.
- Persona 5 uses expressive display type as identity (ransom-note style), but critics note readability cost; Persona 5 Tactica moved to a cleaner sans for readability.
- Guilty Gear series separates loud logo lettering from clean menu type (non-official write-up).
- Roblox: headers larger and bolder; high contrast; legibility first; `UITextSizeConstraint` minimum not below 9.

## Application to SMASH
Inked Steel type roles:
| Role | Font (Roblox) | Size at 1080p | Treatment |
|---|---|---|---|
| Screen title | Oswald Bold | 56-72 | caps, 3 px black UIStroke, left aligned |
| Button label | Oswald Bold | 22-32 | caps, 2 px stroke |
| Numbers (HP, credits, timer) | Oswald Bold | 24-48 | 2 px stroke; fixed-width box so changing digits don't shift layout |
| Body/descriptions | RobotoCondensed (Barlow Condensed in Figma) | 16-20 | sentence case, no stroke on dark plates |
| Callouts (KO!, ULTIMATE READY!) | Bangers | 64-120 | stroke 4 px, scale-in |
| Voice-line subtitles | plain white text, no background (owner 2026-10-25) | 22-28 | thin dark stroke only if needed for legibility |
- Max two weights per screen; never more than three font families.
- Letter-spacing default; never wide-tracked small caps (AI tell).

## Failure checklist
- [ ] Thin or light weights in HUD.
- [ ] Bangers used for body or buttons.
- [ ] Numbers jitter when counting (proportional digits in a tight box).
- [ ] Text baked into images.
- [ ] TextScaled without a UITextSizeConstraint (huge or tiny text on odd screens).
- [ ] AI-look tell: generic geometric sans everywhere, widely tracked tiny labels.

## Sources
- Fontalternatives, gaming fonts for HUD, https://fontalternatives.com/blog/gaming-fonts-hud-esports-branding/ (search summary: numerals, condensed faces, stroke contrast). Font-marketing blog, lead.
- Madegooddesigns, Guilty Gear font (search summary), https://madegooddesigns.com/guilty-gear-font/. SEO write-up, lead.
- Inverse on Persona 5 Tactica UI (search summary), https://inverse.com/gaming/persona-5-tactica-user-interface. Press.
- Roblox size modifiers, https://create.roblox.com/docs/ui/size-modifiers (read: UITextSizeConstraint, min 9). Official.
- Roblox UI/UX design, https://create.roblox.com/docs/production/game-design/ui-ux-design (read). Official.
- Owner preferences 2026-10-25 (subtitles plain white, no background); Inked Steel type table.

## Evidence limits
Point sizes are original guidance for 1080p; verify on phone captures. Oswald's digit widths in Roblox were not measured.

## Next exercise
Capture the credits counter animating and check for horizontal jitter; fix with a fixed-width container and right alignment.

Related: [INDEX](INDEX.md) · [UI direction - Inked Steel](../../SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md) · [Composition and hierarchy](33%20Asymmetry%20composition%20and%20hierarchy.md)
