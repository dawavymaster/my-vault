---
title: "Animatic review questions"
tags: [research, review, animatic, readability, claude-campaign, track-j]
date: 2026-10-25
---

# Animatic review questions

**Purpose:** a short, ordered set of review questions for SMASH animatics and greybox previs, built from editing and capture principles, to run before any final animation is approved.

## The questions (in order; stop and fix at the first "no")

**1. Comprehension (Murch: story).** After one viewing at normal speed, can a fresh viewer say who attacked whom, where it happened, and how it ended?

**2. Emotion (Murch: emotion).** Does each section change the feeling (threat → power → overwhelm → release)? Mark any 5 s stretch with no change.

**3. Eye trace.** At each cut, is the next subject where the eye already was? Scrub cut by cut, and mark any frame where you must search.

**4. Squint test (Lieu).** Squint, or blur the animatic, and check that every key pose still reads as a shape. If it doesn't, restage.

**5. Fast-speed test (Lieu).** Play at 2× speed. Readable sections stay readable, while cluttered or unclear sections turn to noise. Mark them.

**6. Axis.** Log screen sides per shot (L/R). Is every flip motivated (orbit, neutral, actor move)?

**7. Density.** Any 1-second window with more than 2 distinct actions? Owner: "never cram several actions" and "hold key poses".

**8. Contacts.** Is each contact in a shot with both bodies, held at least 3 frames, with at least 6 frames on the receiver after?

**9. Budgets.** Flashes ≤ 3, slow motion ≤ 2, graphic holds = 1, Dutch only where motivated.

**10. Entry and exit.** Do the first 2 s start from the real arena and the last 2 s land on a gameplay-matched composition?

**11. VFX volumes.** Are any coloured VFX blocks covering a face or contact? Fix the staging now.

**12. Owner rules.** G-only knockdown truth, element colours, non-mesh VFX plan, letterbox and white subtitles, moderation-safe lines.

## How to run it with Claude
- Claude can't watch video continuously. Export the animatic, then sample frames at 4 to 10 per second around cuts and contacts, and contact-sheet them (the method in note 14). Also run scene detection for cut timing.
- **State what was inspected.** Sampled frames are not proof of fluid motion. The owner, or a human playback, must confirm motion quality (vault visual-acceptance rule).

## Failure checklist
- [ ] Reviewing only stills and calling motion approved.
- [ ] Skipping questions 1 and 2 to nitpick later ones.
- [ ] No recorded answers (they can't be compared next iteration).

## Sources (what was read)
- Derek Lieu GDC 2018 talk chapter titles: "Squint at your shots", "Watch clips at fast speed", "Eyetrace", "Readability" (vault copy metadata; talk audio not reviewed).
- Murch rule-of-six summaries (note 13).
- Vault: [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md), [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md).

## Evidence limits
The question list is a synthesis. Its order is a judgment.

## Next exercise
Run the 12 questions on one existing SMASH ultimate capture and log the first failing question.

Related: [Animatics and greybox previs](44%20Animatics%20and%20greybox%20previs%20in%20Studio.md) · [Cutscene camera review rubric](65%20Cutscene%20camera%20review%20rubric.md) · [Pre-ship visual acceptance checklist](../../../14%20Studio%20Production/Claude%20Research/Prompting%20Review%20Studio%20Production/30%20Pre-ship%20visual%20acceptance%20checklist.md) · [INDEX](INDEX.md)
