---
title: "Gameplay, cinematic and trailer audio handoff"
date: 2026-10-24
type: production-study
created: 2026-10-24
tags: [smash, studio-practice, audio, trailers]
status: research-and-original-guidance
implementation_tested: false
---

# Gameplay, cinematic and trailer audio handoff

## Evidence and scope

The [Naughty Dog mix interview](https://www.audiogang.org/wp-content/uploads/2014/09/GANG-IESD-BEST-MIX-2013-INTERVIEW-NAUGHTY-DOG-THE-LAST-OF-US.pdf), pages 9–11, describes calibrating outsourced cinematic mixes against gameplay examples, preserving gameplay ambience across many cinematics, and authoring camera-related audio metadata. It also cautions against making every picture cut an abrupt listening-perspective change. I read those pages. The handoff schema and trailer procedure here are original SMASH guidance, not claims about Naughty Dog's unpublished tools.

## Continuity is a deliverable

A cinematic does not begin in a vacuum. It inherits the player's current location, ambience, music and active cues. It must also hand back to a playable state. If the cinematic mix is approved alone, its start can feel like switching applications and its ending can hide the next actionable event. Therefore a review clip should include meaningful gameplay before and after the cinematic, not merely the cinematic's attractive middle.

Write a boundary contract for each sequence. Identify which sounds persist, which transition, which stop, and which restart only under a new event. Record the listener's intended perspective. A camera cutting behind a character does not necessarily require every ambience component to jump abruptly. Deliberate stylization is possible, but it must be authored and reviewed rather than accidentally inherited from camera motion.

## Handoff contents

Deliver a reference preview with stable timecode or frame numbering, a cue sheet, separated sound categories where supported, and a short explanation of intended balance. The cue sheet connects important sounds to authored events: preparation, contact, reveal, reaction, interruption and control return. It should not rely solely on an undocumented list of offsets that becomes meaningless after retiming.

Include a calibration example from the approved gameplay mix. State which playback level and output conditions were used for review. Keep a version identifier linking audio, animation and camera edits. If the camera sequence changes, identify affected cues rather than reapproving the old mix silently. A delivered file is an input to integration, not proof of a seamless result.

For voice lines, protect intelligibility where the words matter. Where a vocalization serves impact or effort rather than information, its role differs. Do not stack every character line simply because each was recorded. Avoid changing approved gameplay timing to fit a long sentence without design agreement; revise the line or staging instead.

## Worked SMASH example

A forty-second hero reveal begins in an arena with music and distant combat. The cinematic has three picture cuts and a strong final pose. The handoff sheet specifies that the arena bed remains perceptible, the reveal accent occurs after a clear preparatory beat, and the closing tail yields when control returns. The last pose is not the end of the audio job: the listener must hear the next threat and any resumed gameplay cue.

Now adapt this footage into a trailer. A trailer may use a different musical arc and editorial rhythm because its purpose is communication to a viewer, not immediate control. Preserve truthful relationships between shown actions and their outcomes. Do not use sound editing to imply a hit or feature that the footage does not demonstrate. Keep a separate trailer mix version so editorial enhancements do not silently become gameplay defaults.

If the trailer compresses several moves, check that consecutive impact accents still have hierarchy. One dominant payoff can be more legible than a loud accent on every cut. Review whether the music transition supports the new section and whether dialogue has space to be understood. These are proposed creative checks; no audio was rendered or heard during this research pass.

## Failure modes and acceptance

Reject approving cinematics without entry and exit context. Watch for duplicated ambience, abruptly abandoned loops, mismatched loudness impressions and tails that conceal handback. Reject a camera file and audio file labeled final when they refer to different edits.

Accept only when the actual integrated preview survives start, skip, cancellation, normal ending and return to play. Test the trailer independently with its intended viewing conditions. Record subjective observations separately from measured loudness or runtime behavior. Never invent listening evidence from a cue sheet.

## Claude prompt

“Deliver the sequence with gameplay before and after it, a versioned cue sheet and persistent-sound rules. Review camera/listener continuity, dialogue priority and handback. Keep trailer editorial audio separate from gameplay audio, and identify all tests that remain unperformed.”

Related: [Mix dramaturgy](11%20Mix%20dramaturgy%20and%20threat%20tests.md), [Artist handoff](13%20Artist-to-engine%20motion%20handoff.md), [Attention budget](07%20Shared%20attention%20budget.md), [Index](INDEX.md).
