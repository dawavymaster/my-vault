---
title: "Distributional convergence and the AI look"
tags: [research, claude-campaign, track-f, prompting, ui, art-direction, taste]
date: 2026-10-25
---
# Distributional convergence and the AI look

Related: [Track F index](INDEX.md) · [Session failure case studies](00%20Session%20failure%20case%20studies%202026-10-25.md) · [Art bible for SMASH](17%20Art%20bible%20for%20SMASH.md) · [Examples and anti-examples](03%20Examples%20and%20anti-examples.md) · [UI direction - Inked Steel](../../../11%20UI%20and%20UX/SMASH%20UI/UI%20direction%20-%20Inked%20Steel.md)

## Purpose

To explain why Claude's unguided UI and art drift toward the "AI look" the owner rejected, and how to prompt against it.

## Mechanism

Anthropic names the cause **distributional convergence**. Models predict likely output, and safe, common design choices dominate the training data. Without strong direction, output lands in that high-probability centre: default fonts, purple gradients, rounded cards, thin accent strokes, little motion ([frontend design blog](https://www.claude.com/blog/improving-frontend-design-through-skills)).

The fix in Anthropic's frontend skill has four parts:
- **Name a specific aesthetic direction**, such as a period or genre style.
- **Steer each design axis**: typography with strong contrast, one committed palette with dominant colours and sharp accents, orchestrated motion rather than scattered effects, and atmospheric backgrounds.
- **List the clichés to avoid.**
- **Watch for the next default.** Fix one cliché and the model shifts to a new common choice, so the avoid-list needs updating.

Guidance should sit at the right altitude. Exact hex values for everything are too rigid. "Make it beautiful" assumes too much shared context.

## Application to SMASH

The owner's banned pattern is the game-UI centre of the distribution: rounded rectangles, a thin coloured outline stroke, corner glints and generic glow pills.
- **Named direction:** Theme089/Inked Steel, comic "Inked Plate". Square plates, a heavy uneven ink edge, cut corners, a solid tab or band instead of an outline, halftone and a soft shadow (the UI327 kit).
- **Avoid-list** (put it in every UI prompt): `UICorner` with a thin `UIStroke` accent, glow borders, gradient pills, default Gotham or Arial-style fonts used without intent, evenly distributed rainbow accents.
- **Watch for the next default.** After banning the rounded stroke, check for new sameness, such as every element getting the same cut corner or halftone everywhere. Variety within the language matters.
- The same mechanism explains the default "add armour" skin and the default free hair. These are the obvious choices, not the owner's choices.

## Failure checklist

- [ ] My UI prompt named no aesthetic direction.
- [ ] I did not list the banned patterns explicitly.
- [ ] Every screen uses the identical decoration (a new default).
- [ ] The remaining old-style elements (hero cards, rarity strip, window frame) were not listed as open.

## Sources

- [official] Anthropic, "Improving frontend design through skills", https://www.claude.com/blog/improving-frontend-design-through-skills. Read via a fetched summary.
- [official] Prompting best practices, "Frontend design" sample prompt, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read in full.
- [vault] Owner preferences 2026-10-25 UI section; Timeline UI327 entry. Read.

## Evidence limits

Anthropic's evidence is qualitative side-by-side renders, with no metrics. Its examples are web UI, and the transfer to Roblox UI is an adaptation.

## Next exercise

Write a 300-word "Inked Plate" UI skill text (direction, axes, avoid-list) and use it to convert the hero cards. Have a fresh reviewer list any AI-look elements left.
