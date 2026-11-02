---
title: Subtitles for voice lines
tags: [research, audio, subtitles, accessibility, ui]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# Subtitles for voice lines

**Purpose:** keep SMASH's owner-chosen subtitle style (plain white text, no background) while meeting the readability points that matter most.

## Mechanism
Xbox Accessibility Guideline 104 lists practical subtitle rules:
- Subtitle all spoken content; identify the speaker when a new speaker begins (a name prefix), optionally with colour plus text.
- Lines no longer than about **40 characters**, at most **two lines** on screen (three in exceptional cases), manual line breaks at sensible points.
- Mixed case (not all caps), at least one sans-serif option, adequate letter spacing.
- Text size at or above the platform minimum, scalable to at least 200%.
- Players should be able to add a solid background and adjust its opacity 0-100%, because white text over light scenes can become unreadable.
- Placement near the bottom, not covering important UI.
- Subtitles toggleable and previewable; different caption types (main dialogue, background chatter, ambient sounds) toggleable separately.
The Game Accessibility Guidelines add that subtitles should be cut to a reading speed suitable for the audience; profoundly deaf users struggle most with fast subtitles.

## Application to Smash Universe
Owner rules: cutscene subtitles plain white (2026-10-11); voice-line subtitles simply white text with no background (2026-10-25); own lines subtitled bottom-right; cutscene subtitles only while a real voice line plays. These rules stand. Within them:
- **Default stays owner style.** Add a *Subtitle background* option in settings (off by default) for players who need it; this follows XAG without changing the owner's default look. Owner approval needed before adding.
- Keep lines under ~40 characters per row, max 2 rows; most SMASH lines already fit (e.g. "You chose this fight. I chose to win." is 36 characters).
- Show the subtitle from line start to line end plus ~0.3 s, minimum 1.2 s on screen.
- Speaker prefix "Name:" in plain white (existing VoiceLines214 behaviour).
- Use a thin dark text stroke or shadow only if the owner accepts it; otherwise rely on the optional background setting.
- Subtitles must match the audio exactly (Battle Beast 324 QA-AUD-02 pattern).

**Measured (2026-10-25, from the 207-row table in `12 Audio and Voice/SMASH Production/Hero voice lines.md`):** 83 lines exceed 40 characters (need two rows) and 5 real lines exceed 80 characters (more than two rows). The longest are the Green Lantern oath (138 characters, four rhyming lines; it is also a well-known franchise text, see [61](61%20Signature%20sounds%20legal%20caution.md)), a Lex Luthor exchange (103), a Cyborg diagnostics joke (101), a 90-character kill line and an 82-character taunt. These need manual breaks into timed subtitle chunks (two rows per chunk, each chunk shown while its words are spoken).

## Failure checklist
- [ ] All caps subtitles.
- [ ] Lines over ~40 characters per row or three rows.
- [ ] Subtitle text differs from spoken text.
- [ ] Subtitle lingers after the line or vanishes before it ends.
- [ ] Background added by default against owner style.

## Sources
- [Xbox Accessibility Guideline 104: Subtitles and captions](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/104): read in full.
- [Game Accessibility Guidelines: subtitle reading speed](https://gameaccessibilityguidelines.com/ensure-that-subtitlescaptions-are-cut-down-to-and-presented-at-an-appropriate-words-per-minute-for-the-target-age-group/): read via fetch summary (no numbers given).
- BBC subtitle guidelines: could not be fetched (blocked); reading-speed numbers therefore not included.
- Vault: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Subtitle lanes and audio independence](../../../11%20UI%20and%20UX/Development%20Studies/UI%20and%20accessibility/Subtitle%20lanes%20and%20audio%20independence.md).

## Evidence limits
The 1.2 s minimum and +0.3 s hold are proposals; no reading-speed standard was fetched.

## Next exercise
Confirm the five over-80 lines against `VoiceLines214.TEXT` (the vault table may differ from the game) and write chunk timings by listening to each file.

Related: [Index](INDEX.md) · [49 Captions for important sounds](49%20Captions%20for%20important%20sounds.md) · [47 Gameplay voice trigger review](47%20Gameplay%20voice%20trigger%20review.md) · [UI style guide](../../../11%20UI%20and%20UX/SMASH%20UI/INDEX.md)
