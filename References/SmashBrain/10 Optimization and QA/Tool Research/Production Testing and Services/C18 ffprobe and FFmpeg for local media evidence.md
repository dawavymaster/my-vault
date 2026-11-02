---
title: "ffprobe and FFmpeg for local media evidence"
date: 2026-10-24
tags: [tool-research, production, candidate]
evidence: documentation-research-and-proposed-pilot
implementation_tested: false
---
# ffprobe and FFmpeg for local media evidence

## Evidence and fit

[ffprobe’s official documentation](https://ffmpeg.org/ffprobe.html) describes inspection of media containers and streams with machine-readable output. The inspected introduction establishes metadata inspection, not a guarantee that every file decodes correctly or that its motion is good. FFmpeg-related processing should be verified against the installed build before use. No media was transcoded or new executable installed during this research.

## Proposed adoption trial

For one existing authorized animation export, record path, file hash, stream type, dimensions, duration and timing information. Then inspect the relevant motion in a real player. Metadata can reveal a missing audio stream or unexpected export dimensions, but it cannot tell whether a planted R6 foot slides or whether a cut arrives too early. Keep those judgments in a separate viewing record with exact intervals.

If contact sheets are useful, choose samples around a specific question: anticipation, contact, recoil and recovery. Uniform sampling alone can miss a one-frame discontinuity. Retain the source timing and any conversion parameters so the reviewer can return to the original. Never turn a slowed, interpolated or frame-duplicated derivative into evidence of the source’s native fluidity.

## Acceptance and limits

Pass when a reviewer can locate the exact source and reproduce the relevant excerpt. Fail if an exported file is counted as “watched,” if metadata duration is used as active research time or if a proxy’s frame rate is confused with the original. Audio review, sampled frames and continuous playback remain distinct states.

For SMASH animation, use this evidence alongside Eclipse authoring and actual delivered runtime review. Diagnose twitching with the rig, priority and support/contact context rather than merely changing the video. A reference pipeline may help reduce repeated searching, but it does not train model weights or establish animation expertise. No local tool availability was confirmed by this helper.

**Pilot prompt:** Build a compact evidence record for the selected local clip. Separate metadata, sampled visual observations, continuous playback and audio review. Preserve original timing and list what cannot be concluded from the available inspection mode.



Related: [Integration index](INDEX.md), [Source ledger](SOURCES.md), [Roblox MicroProfiler for native performance evidence](C10%20Roblox%20MicroProfiler%20for%20native%20performance%20evidence.md), [Vitest for JavaScript support-tool logic](C14%20Vitest%20for%20JavaScript%20support-tool%20logic.md), [Animation and VFX evidence that survives handoff](W05%20Animation%20and%20VFX%20evidence%20that%20survives%20handoff.md)
