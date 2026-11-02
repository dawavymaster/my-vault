---
title: "Eclipse Video for synchronized reference review"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Eclipse Video for synchronized reference review

Related: [Art animation and media index](INDEX.md) · [Movie Clip Editor for measured camera reference](03%20Movie%20Clip%20Editor%20for%20measured%20camera%20reference.md) · [Eclipse Blender bridge with explicit direction and outputs](14%20Eclipse%20Blender%20bridge%20with%20explicit%20direction%20and%20outputs.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Native companion app with local bridge |
| Version | Latest releasev1.7.12 published 2026-10-18 |
| Blender 4.4.3 | Separate app; Blender version irrelevant; pairing with installed Eclipse untested |
| License | No project license found in inspected root; do not label permissively licensed |
| Cost | Public release exists; exact usage terms and any related plugin cost not verified |
| Maintenance | Recent release note claims audio-stutter fix |
| Recommendation | Shortlist existing-first companion check |

The creator describes Eclipse Video as a companion for Eclipse Animator. Inspected synchronization code computes a video target from timeline position, playback speed and offset; the bridge is local and token-based. This is evidence of intended synchronization, not evidence that the user's current plugin and companion are already connected or that playback is frame-perfect.

Its strongest use is keeping a short reference beside Eclipse while studying pose changes, contacts and pauses. Select one action with a clear beginning and end. Mark anticipation, commitment, impact, follow-through and recovery in a written shot sheet. Study the whole action at normal speed before examining frames. Do not mistake repeatedly scrubbing one impressive impact for understanding the performance.

Adoption plan: inspect whether the existing companion is already installed and preserve that working setup. If a later installation is needed, use the creator's release rather than an unrelated website carrying the same name. Confirm the plugin's own connection path and keep the local connection local. Never copy a session token into a shared note or invent an MCP interface for this app.

Acceptance experiment: use a short rights-cleared clip with a visible clap and an audible transient. Compare beginning, middle and end after play, pause, seek and loop operations. Record whether the reference follows Eclipse within the chosen frame tolerance and whether audio remains usable. If drift appears, distinguish a video decoding issue from the animation's own timing. The release note's fix is not a substitute for that test.

This tool will not choose better poses automatically. Claude must still explain how a real or anime action is adapted to rigid R6 segments and how the camera preserves intent. Keep the original reference timing separate from deliberate stylized exaggeration. No reference was played, listened to or downloaded during this research pass; the acceptance experiment is proposed.

## Primary evidence

- [Eclipse Video creator repository](https://github.com/riftkuro/eclipse-video)
- [Eclipse Video1.7.12](https://github.com/riftkuro/eclipse-video/releases/tag/v1.7.12)
