---
title: "Movie Clip Editor for measured camera reference"
tags: [tool-research, art-pipeline, candidate]
date: 2026-10-24
evidence: source-reviewed-proposed-workflow
implementation_tested: false
---

# Movie Clip Editor for measured camera reference

Related: [Art animation and media index](INDEX.md) · [fSpy camera matching without unnecessary reinstallation](06%20fSpy%20camera%20matching%20without%20unnecessary%20reinstallation.md) · [Eclipse Video for synchronized reference review](13%20Eclipse%20Video%20for%20synchronized%20reference%20review.md) · [FFmpeg and ffprobe as the media evidence layer](21%20FFmpeg%20and%20ffprobe%20as%20the%20media%20evidence%20layer.md)

| Decision field | Evidence |
| --- | --- |
| Tool type | Blender builtin |
| Version | Installed Blender 4.4.3; pinned manual tracking introduction read |
| Blender 4.4.3 | Builtin workflow; footage solve and settings untested |
| License | Blender GPL family |
| Cost | No additional software purchase |
| Maintenance | Core Blender tool; version-specific controls still require inspection |
| Recommendation | Use when reference has camera motion |

The inspected Blender documentation describes camera and object tracking, plane tracks, lens calibration and scene orientation. Use these capabilities when a moving real-life reference needs spatial analysis. A still-image camera match and a moving-camera solve are different problems; fSpy should remain the simpler route when the reference is one photograph.

The practical benefit is separating motion caused by a camera from motion caused by a performer. A punch may appear to accelerate because the camera pushes in. Claude should first label fixed background features, the floor plane and apparent lens behavior. If the footage uses cuts, animated perspective cheats or heavy postprocessing, treat a mathematical solve as uncertain and use manual shot analysis instead of pretending it recovered physical truth.

Adoption plan: use a rights-cleared short clip already available, duplicate the analysis file, and preserve the original frame rate. Place tracking markers on stable features rather than the moving fighter. Solve only a continuous shot. Orient the scene using an identifiable ground direction and known reference dimension when available. Do not transfer the solved camera into a live project without reviewing the shot's purpose and viewer comfort.

Acceptance experiment: choose a three-second walking-camera reference with visible floor corners. Hold out several points from the solve and check whether a simple ground grid stays aligned at the beginning, middle and end. Record drift in pixels at the delivery resolution. Then compare the solve against a deliberately simple manual camera. The sophisticated option wins only if it improves the relevant alignment without introducing visible wobble.

This tool is not a human motion-capture solution, and camera tracking does not infer R6 contact poses. Use its result as a reference measurement beside Eclipse blocking. A low solver error alone does not prove an appealing camera or correct scene scale. No footage was downloaded, tracked or continuously watched in this pass.

## Primary evidence

- [Blender manual motion tracking](https://projects.blender.org/blender/blender-manual/src/commit/e5c0c74ac812dbc0b3975a00b461c0ef6d953d74/manual/movie_clip/tracking/introduction.rst)
