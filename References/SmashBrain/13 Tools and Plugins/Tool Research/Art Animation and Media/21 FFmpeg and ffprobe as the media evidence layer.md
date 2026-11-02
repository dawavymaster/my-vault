---
title: "FFmpeg and ffprobe as the media evidence layer"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# FFmpeg and ffprobe as the media evidence layer

Related: [Art animation and media index](INDEX.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [OBS native WebSocket for repeatable capture](20%20OBS%20native%20WebSocket%20for%20repeatable%20capture.md) · [Kdenlive for trailer assembly and render handoff](22%20Kdenlive%20for%20trailer%20assembly%20and%20render%20handoff.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | CLI tools; not an MCP server |
| Version | Official news announces 8.1 March2026; installed build not inventoried |
| Blender 4.4.3 | Independent of Blender; supports file-based pipeline |
| License | LGPL 2.1+ base; optional components change build to GPL |
| Cost | Free software; redistribution obligations depend on build |
| Maintenance | Active official release/documentation evidence |
| Recommendation | Shortlist inspect-existing CLI |

ffprobe produces machine-readable information about media containers and streams. FFmpeg handles conversion and related media operations. The exact binary's version, enabled components and license must be recorded before building automation around it. A system PATH entry or a successful version command would not prove a complete codec workflow.

For the vault, use these tools to make evidence precise: distinguish a downloaded reference from sampled frames, record actual duration and dimensions, and detect unexpected audio tracks or frame-rate changes. For production, derive review proxies and contact sheets from existing authorized media while preserving the original file. Never upscale a reference merely to increase its size or claim that interpolation creates observed source frames.

Adoption plan: inventory existing binaries and reuse a trusted installed distribution if present. Build one small wrapper that accepts explicit local input and output paths, refuses to overwrite originals and records command options. Treat shell arguments as structured data and escape paths correctly. The present assignment does not download media or install a binary.

Acceptance experiment: inspect a short known clip, create a lower-resolution review copy and extract a specified set of time-stamped frames. Compare reported duration, video dimensions, frame-rate metadata and audio presence before and after. Check the actual beginning and ending images and listen to the output. If the source has variable frame timing, label samples by timestamps rather than pretending every frame has equal duration.

This tool improves bookkeeping and reproducibility; it does not watch footage on Claude's behalf. A contact sheet omits most motion and all unreviewed audio. Require separate evidence fields for metadata, sampled visual review, continuous viewing and listening. That prevents impressive-looking research totals from overstating observation. No file was converted, sampled or played in this pass; all examples are proposed acceptance tests.

## Primary evidence

- [ffprobe manual](https://ffmpeg.org/ffprobe.html)
- [FFmpeg license](https://ffmpeg.org/legal.html)
- [FFmpeg releases](https://ffmpeg.org/)
