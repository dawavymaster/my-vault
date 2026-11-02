---
title: "Vision limits, zoom and wide context"
tags: [research, claude-campaign, track-f, vision, visual-qa, reference]
date: 2026-10-25
---
# Vision limits, zoom and wide context

Related: [Track F index](INDEX.md) · [Reference study protocol](31%20Reference%20study%20protocol.md) · [Eyes on the artifact](26%20Eyes%20on%20the%20artifact.md) · [Side-by-side comparison method](25%20Side-by-side%20comparison%20method.md)

## Purpose

To understand how Claude actually sees images and frames, so captures and reference sheets are prepared in a way Claude can read correctly.

## Mechanism

From Anthropic's crop tool cookbook:
- Claude sees an image once, at a fixed effective resolution, counted in visual tokens of about one per 28x28-pixel patch.
- Oversized images are downscaled, and small details (tiny labels, nearby lines) can become unreadable. No prompt can recover them.
- A zoom tool that crops the full-resolution original and enlarges it raised accuracy on a chart benchmark from 29% to 73%. On a near-tie, accuracy went from wrong in 36 of 40 runs to right in 40 of 40. The cost is more tokens and time.
- Claude works best with absolute pixel coordinates on the image as it was sized.

The prompting guide also notes that video can be analysed by breaking it into frames, and that multi-image accuracy improved in recent models.

The other half, from this session: zooming keeps detail but loses relationships. You need a wide view for spatial facts (height above ground, facing, travel) and a zoomed view for body detail.

## Application to SMASH

- **Ultrawide captures** (5120x1440) are heavily downscaled when viewed whole. Crop to the game region, not to the character, for the wide pass. Then zoom on the character for the tight pass.
- **Contact sheets.** Too many frames per sheet means each frame gets a few patches and details vanish. Use fewer, larger frames per sheet (for example 6 to 8), and label each with its timestamp.
- **Studio captures for review.** Frame the subject so it fills a good part of the image, and take a separate close-up for details (lens recess, decal edges). Capture at a consistent size.
- **Computer-use and Studio screenshots** have a zoom action. Use it on small UI text and decals before judging them.

## Failure checklist

- [ ] I judged a small detail from a downscaled full-screen capture.
- [ ] My reference sheet packed 30 frames into one image.
- [ ] I only had tight crops, so there was no ground or shadow context.
- [ ] Frames on the sheet are not labelled with their times.

## Sources

- [official] Anthropic cookbook, "Crop tool", https://platform.claude.com/cookbook/multimodal-crop-tool. Read via a fetched summary, including the benchmark table.
- [official] Prompting best practices, "Improved vision capabilities", https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.

## Evidence limits

The benchmark numbers are for charts on specific models, not for game footage. The advice on frames per sheet is a reasoned adaptation and has not been measured.

## Next exercise

Make two versions of one reference sheet, 24 frames and 8 frames, and ask a fresh helper the same five questions about each. Compare the answers with the known truth.
