---
title: "Cutscene and trailer delivery review by actual export"
date: 2026-10-25
type: study
tags:
  - smash-universe
  - cinematics
  - r6-animation
  - studio-mastery
---

# Cutscene and trailer delivery review by actual export

## The timeline is not the deliverable

A correct editor preview does not prove the exported file contains the same audio, framing, timing, or final frame. Review the actual file that will be shown. This is especially important when a cutscene is repackaged into a trailer, vertical clip, or loop: old edit boundaries and overlays can survive in ways that are easy to miss while focused on animation.

Define a delivery sheet before export. Record destination, aspect ratio, dimensions, intended frame rate, audio layout, captions, revision, and the exact filename. Verify current destination requirements when there is an actual delivery; this research note does not freeze platform rules from an older article.

## A layered review pass

Start with one uninterrupted normal-speed viewing of the export. Write down only defects that affected understanding or continuity. Do not stop every second; constant interruption hides pacing problems. Next perform focused inspection around cuts, contact events, subtitle changes, title cards, and the final frames. Then listen separately for pops, missing stems, inconsistent ambience, and perceptual sync.

Compare the export's opening and ending with the intended timeline range. A few blank frames, a disappearing end card, or a clipped sound tail can make an otherwise polished sequence feel unfinished. Check that the file includes the intended full mix rather than an isolated stem. The presence of an audio track alone does not prove the correct content is in it.

Inspect the image edges for capture indicators, cursors, debug text, or UI that belongs to an internal test. Do not indiscriminately remove gameplay UI if it helps communicate actual play; decide on that role during the capture brief. Preserve Theme089/Inked Steel when UI is shown, and do not invent a new interface solely to make the trailer appear more cinematic.

## Reframing is a new composition

For a vertical derivative, identify the attacker, target, contact region, and important text in the actual crop. A centered crop of a wide combat shot may remove the defender or the launch surface. Reframe or choose different coverage if the action no longer reads. The smaller version needs its own normal-speed review, not just a successful encoding log.

Check subtitles as timed visual elements. Current owner preference is white text without a background block. If a particular shot makes that treatment unreadable, identify the background conflict and propose a compatible adjustment for review rather than silently replacing the approved style. Keep text away from likely platform overlays and verify the destination at delivery time.

## Frame-rate and cadence diagnosis

A deliberate animated hold is not the same as an accidentally duplicated frame during conversion. Compare the cadence contract with the exported result. If a movement becomes uneven only in the export, inspect source rates, resampling, and timeline settings before revising the animator's keys. A file can report a nominal rate while containing repeated images.

When an issue is found, record its time, expected behavior, actual behavior, and the narrowest responsible stage. Re-export only after correcting that stage, then review the new actual file. Do not assume an unchanged region remained correct if the export preset, range, or mix changed globally.

## Completion evidence

The final handoff should name the reviewed file and its revision or hash, the review modes completed, and any unresolved defects. Static metadata checks, normal-speed visual playback, audio listening, and frame inspection are separate evidence states. No render or audio was reviewed for this note.

## Source boundary

Derek Lieu's export-QC article identifies issues including mixed frame rates, accidental flash frames, audio sync, overlays, and aspect ratios. The proposed SMASH delivery sheet and review order are original. Older platform-specific requirements in that article are not adopted as current requirements.

## Sources

- [S11 — Derek Lieu — Quality Control Check List for Game Trailers](https://www.derek-lieu.com/blog/2022/7/11/quality-control-check-list-for-game-trailers)

Related:

- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/09 Sound perspective and quiet time across a cinematic](09%20Sound%20perspective%20and%20quiet%20time%20across%20a%20cinematic.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/10 One timing contract across Eclipse Blender and Forge](10%20One%20timing%20contract%20across%20Eclipse%20Blender%20and%20Forge.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/11 Trailer story chunks that sell the playable experience](11%20Trailer%20story%20chunks%20that%20sell%20the%20playable%20experience.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/13 Diagnose twitching with controlled comparisons](13%20Diagnose%20twitching%20with%20controlled%20comparisons.md)
- [01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/INDEX](INDEX.md)
- [Rules/Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
