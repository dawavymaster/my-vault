---
title: "Side-by-side comparison method"
tags: [research, claude-campaign, track-f, visual-qa, comparison, verification]
date: 2026-10-25
---
# Side-by-side comparison method

Related: [Track F index](INDEX.md) · [Pre-ship visual acceptance checklist](30%20Pre-ship%20visual%20acceptance%20checklist.md) · [Vision limits and zoom](08%20Vision%20limits%20and%20zoom.md) · [Visual regression baselines](35%20Visual%20regression%20baselines.md) · [smash-blender-reference skill route](../../../90%20Research%20Archive/Campaigns/Studio%20Practice%20Expansion%202026-10-24/INDEX.md)

## Purpose

To compare a candidate with its reference (and with an approved example) in a way that actually exposes differences, instead of glancing at each separately and feeling they match.

## Mechanism

Comparison fails when the two images differ in camera, scale or lighting. The eye (and a vision model) attributes differences to the setup and stops looking. Good practice in art review and screenshot testing:
- **Match the capture.** Same camera angle, focal length or FOV, distance, pose and lighting. Screenshot-testing guides note that most false differences come from inconsistent captures.
- **Juxtapose.** Put the images side by side in one image at the same scale, so a single look covers both.
- **Overlay where geometry matters.** A silhouette or landmark overlay (onion skin) shows proportion errors that side-by-side hides. The project's Blender toolkit already has image-bound silhouette and landmark comparison.
- **List the differences.** Claude Code's UI loop: screenshot, compare, *list differences*, fix, repeat.
- **Zoom on regions.** Crop matched regions (face, emblem, hands) for detail ([Vision limits and zoom](08%20Vision%20limits%20and%20zoom.md)).

## Application to SMASH

**Standard comparison sheet:** three columns (reference | candidate | approved example) by rows (front, 3/4, side, gameplay distance), labelled, saved under the task's Blender or References folder. For motion, rows are beats (anticipation, apex, contact, settle) taken at matched times.

**Procedure:**
1. Capture the candidate with the same camera script as the approved example (the Green Lantern Batman vs Yellow check is the model).
2. Assemble the sheet with Python and PIL, or Blender compositing.
3. Write the difference list: silhouette, proportions, colour blocks, detail density, construction method, facing.
4. Fix, re-capture, re-sheet. Keep the sheets as history.

For the reference column of a game-footage reference, use the wide-pass frame, not a tight crop.

## Failure checklist

- [ ] Different cameras made the comparison meaningless.
- [ ] I compared against the reference but not against an approved SMASH asset.
- [ ] I wrote "matches" with no difference list.
- [ ] I compared motion using unmatched times.

## Sources

- [official] Claude Code best practices, "Verify UI changes visually" (screenshot, compare, list differences), https://code.claude.com/docs/en/best-practices. Read.
- [community lead] Argos CI, "Screenshot testing guide" (capture, compare, review, approve; capture consistency), https://argos-ci.com/blog/screenshot-testing-guide. Read via a search summary.
- [vault] Studio Practice Expansion index (Blender toolkit silhouette and landmark comparison). Read. Timeline (GreenBatman327 side-by-side). Read.

## Evidence limits

No source on game-art paintover tooling was found in this pass. The overlay advice relies on the project's own toolkit.

## Next exercise

Write `make_compare_sheet.py` (3 columns by N rows with labels) in the Blender toolkit folder and use it on the next skin.
