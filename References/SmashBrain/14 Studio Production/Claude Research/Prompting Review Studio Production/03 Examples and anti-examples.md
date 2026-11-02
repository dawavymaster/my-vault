---
title: "Examples and anti-examples (few-shot for taste)"
tags: [research, claude-campaign, track-f, prompting, examples, taste]
date: 2026-10-25
---
# Examples and anti-examples (few-shot for taste)

Related: [Track F index](INDEX.md) · [Art direction prompt patterns](09%20Art%20direction%20prompt%20patterns.md) · [Distributional convergence and the AI look](07%20Distributional%20convergence%20and%20the%20AI%20look.md) · [Reference boards and packets](18%20Reference%20boards%20and%20packets.md)

## Purpose

To steer output toward the owner's taste with concrete examples. Owner taste is easier to show than to describe. "Like the lantern skins, not like the 327 shells" carries more than a paragraph of adjectives.

## Mechanism

Anthropic calls examples one of the most reliable ways to steer format, tone and structure. Good examples are:
- **relevant**: close to the real task;
- **diverse**: varied enough that Claude does not copy an accidental feature of one example;
- **structured**: wrapped in `<example>` tags.

Three to five is the suggested number. For visual work the same logic applies to images: a small set of approved and rejected images, each labelled with why. Diversity matters here too. One approved example invites a clone, while three different approved skins show the shared method.

Anti-examples are useful when labelled with the specific property to avoid. Otherwise the model may copy them. Public art bibles also end with a list of recurring mistakes, the "don't" side ([makko art bibles review](https://blog.makko.ai/what-public-game-art-bibles-say/)).

## Application to SMASH

Build a small "taste set" per discipline and keep it in the vault:
- **Skins.** Approved: YellowBatman099, WhiteLanternSuperman, LanternCorpsSuit115 (`Blender/Skins327/_studio_review_20261025/lantern_style_reference_previews.jpg`). Rejected: the GL Batman shop capture (bulky shells, cyan collar).
- **Hair.** Approved: the owner's slicked Superman example image. Rejected: free classic hairs.
- **UI.** Approved: UI327 Inked Plate. Rejected: the VIP ACTIVE pill and Mega Pack card frame.
- **Icons.** Rejected: the AI-look split-face icon of 2026-10-17. Approved: the hand-drawn vector redraw.

Label each with what to take and what to avoid, for example "take: flat printed suit; avoid: copying the yellow palette".

## Failure checklist

- [ ] I gave one example, and the helper cloned its colours.
- [ ] An anti-example has no label, so the helper cannot tell what was wrong.
- [ ] The examples are from another game when an approved in-game example exists.
- [ ] The taste set was not updated after the latest owner verdict.

## Sources

- [official] Prompting best practices, "Use examples effectively", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [community lead] makko.ai, "What four public game art bibles actually say", https://blog.makko.ai/what-public-game-art-bibles-say/. Read via a fetched summary.
- [vault] Owner preferences 2026-10-25, Timeline 2026-10-17 (icon), 2026-10-25 (lantern skins). Read.

## Evidence limits

Anthropic's evidence concerns text examples. Applying the 3-to-5 guidance to images is an adaptation. No SMASH measurement exists yet.

## Next exercise

Create `References/Taste sets.md` with labelled approved and rejected images for skins, hair and UI. Link it from the helper brief, and check on the next task whether the helper refers to it.
