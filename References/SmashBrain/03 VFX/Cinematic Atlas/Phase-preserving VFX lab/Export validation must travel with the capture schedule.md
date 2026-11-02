---
title: "Export validation must travel with the capture schedule"
date: 2026-10-16
tags: [vfx, sampling, timing, offline-experiment]
status: offline-tested-runtime-untested
---

# Export validation must travel with the capture schedule

A structurally correct atlas can still misrepresent an event, so this experiment validates stored pixels and capture metadata separately. The files contain native 240-by-240 RGBA payloads inside 256-pixel cells, with eight transparent pixels on each side. Sixteen cells form a 1024-by-1024 atlas in row-major order. These dimensions repeat the preceding lab intentionally so the new question stays temporal. The independent audit reopens the new exports; it does not count an earlier export test as evidence for these files.

The reader compares every cropped cell against its saved native frame, checks the image dimensions and RGBA shape, and requires all gutter channels to remain zero. It also checks the raw-byte SHA-256 recorded for each of the thirty-two frame files. These checks catch packaging errors such as a shifted crop, a wrong image or stale output. A fresh audit process evaluates the same source generator at each declared timestamp and obtains thirty-two matching decoded images. That establishes reproducibility on the current machine and libraries, not bitwise portability across every future software version.

Five deliberately damaged in-memory inputs exercise rejection paths. Swapping a blank cell with the peak cell fails the order comparison. An opaque gutter pixel fails the padding check. Truncating the atlas fails the dimensions check. Duplicating a source timestamp fails strict ordering, and a nonfinite timestamp fails the schedule check. The original files remain unchanged. These negative cases matter because a validator that only reads the successful export can appear convincing while silently accepting the errors it was meant to detect.

Schedule checks have a distinct purpose from pixel checks. Both schedules contain sixteen finite, increasing source times inside the source duration. Both declare the same equal dwell and playback duration. The audit confirms that exactly fifteen paired images are unchanged. It does not assert that a valid schedule preserves event timing. The selected peak remains late under equal-duration playback, even though its atlas and metadata pass every structural check. A validation report must keep that intentional failed timing outcome visible beside the successful packaging outcomes.

Eight-pixel spacing is a declared base-image property, not a guarantee against GPU mip bleeding. The current particle guide explicitly notes that filtering can require more separation. Likewise, the diagnostic compositor uses straight-alpha image storage with its own normal source-over calculation; it is not a measurement of Roblox's LightEmission, quality settings or texture conversion. Native dimensions are recorded so a reviewer can distinguish actual authored pixels from an enlarged preview. No downloaded textures or asset packs were introduced.

For reuse, package the source renderer, the new sampling script, shared parameters, both schedules, native frames, atlases and audit together. The inherited renderer is labeled as reused code rather than new research output. Store provenance and hashes without pretending that hashing certifies artistic quality. If a later reviewer changes a timestamp, rerun the image comparison and the timing analysis rather than only updating the manifest. A useful acceptance sentence is: the export is internally consistent, while the stated temporal and runtime limitations remain unresolved.

Evidence: [Independent saved-export audit](Artifacts/independent-audit.json) · [Audit source](Artifacts/independent_audit.py) · [Shared image parameters](Artifacts/shared-spec.json)

Related: [Test temporal sample density before increasing texture resolution](Test%20temporal%20sample%20density%20before%20increasing%20texture%20resolution.md) · [Sparse flipbook cells can miss the event that justified the texture](../Directional%20VFX%20lab/Sparse%20flipbook%20cells%20can%20miss%20the%20event%20that%20justified%20the%20texture.md)
