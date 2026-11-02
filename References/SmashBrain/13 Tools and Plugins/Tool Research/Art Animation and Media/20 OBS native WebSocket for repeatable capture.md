---
title: "OBS native WebSocket for repeatable capture"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# OBS native WebSocket for repeatable capture

Related: [Art animation and media index](INDEX.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [REAPER and ReaScript for cue-based sound production](19%20REAPER%20and%20ReaScript%20for%20cue-based%20sound%20production.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Native capture app with built-in WebSocket API |
| Version | WebSocket built in since OBS 28; local version unknown |
| Blender 4.4.3 | Independent of Blender; capture target and resource cost require local test |
| License | GPLv2 per official help |
| Cost | Free application |
| Maintenance | Official native integration removes need for legacy duplicate plugin |
| Recommendation | Shortlist capture automation |

OBS includes WebSocket control from version 28 onward, so a modern installation does not need the old standalone WebSocket addon. The official guide recommends authentication. This is a native control interface, not automatically an MCP server, and a visible tool listing would not itself prove that recording or scene control works.

Use it to make review captures comparable. Define one scene for the game viewport, one for a side-by-side reference and one for diagnostic overlays. Keep capture resolution, frame rate and audio routing fixed across revisions. A capture should identify the build and shot, so Claude cannot accidentally compare different scenes or label an old clip as a new result.

Adoption plan: inspect the existing OBS version and profile before changing anything. Preserve current scenes and use a separate test profile or collection if needed. Enable only the local authenticated control route for a later trial. Test status queries before recording commands. Never store passwords in vault notes, and never assume that starting a recording implies consent to broadcast or publish it.

Acceptance experiment: record the same short controlled action twice, including a visible frame counter or timing cue. Verify that the output captures the intended window, dimensions, audio channels and complete beginning/end. Inspect capture statistics and compare performance with recording disabled. If capture load causes stutter, the video is not reliable evidence of animation timing until that bottleneck is resolved.

Common failures are recording a stale window, capturing an overlay that hides foot contacts, or losing audio while all visual checks pass. Keep a short preflight and a post-capture media inspection. Use FFmpeg or ffprobe for file checks, then watch and listen to the result. No recording, control connection, credential access or configuration change was performed here.

## Primary evidence

- [OBS remote control guide](https://obsproject.com/kb/remote-control-guide)
- [OBS help portal](https://obsproject.com/help)
