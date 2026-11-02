---
title: "Decoded timestamps and reconstruction data"
tags: [cutscenes, r6, production, research]
date: 2026-10-26
status: source-study-and-original-production-guidance
implementation_tested: false
---

# Decoded timestamps and reconstruction data

## What was measured

Session 015 extracted 112 targeted video samples across seven sources with FFmpeg's `-copyts` and `showinfo`. The record stores the requested seek time and the first decoded frame's presentation timestamp separately. [Detailed records](../Records/details015.json). This is more precise than labeling every extracted image with only the requested seek time. It does not recover the creator's animation keyframes, original project frame rate, camera curves or world coordinates.

For example, a request near 1.5 seconds in Black Meteorite produced a decoded PTS of 1.5015 seconds. The Punches VS Kicks study includes frames at 2.5, 2.633333, 2.766667 and 2.9 seconds. Use the decoded time when making a correspondence table. Keep the original source ID and file hash so later re-encodes do not silently replace the evidence. When a file has a nonzero start time or variable timestamps, inspect that file's own timing instead of applying assumptions from another clip.

## A small pixel-change dataset

An offline analysis compared consecutive 640-pixel-wide JPEG samples with RGB mean absolute difference and the fraction of pixels whose largest channel difference exceeds eight. [CSV](../Records/sample-pixel-change015.csv), [method and JSON](../Records/sample-pixel-change015.json). The output contains 105 sample pairs. Letterboxing, UI and backgrounds remain in the calculation. This is an image-change measurement, not optical flow, joint motion, animation smoothness, visual quality or a cut detector.

In the Punches VS Kicks samples, 2.633333→2.766667 had RGB MAD 2.793575 and 6.6133% of pixels above that threshold. The following 2.766667→2.9 pair had MAD 25.737224 and 85.5773% above it. The pictures also show a substantial viewpoint/arrangement change. These values support locating a region for closer inspection. They do not prove an exact cut frame or that the earlier body was perfectly held. None of these compared sample pairs were asserted to be identical merely because a contact sheet looked similar.

## A reconstruction record that an AI can use

Every important event needs a source time, actor, action phase, visible relationship and uncertainty. A useful row might say: source Y4l1TD4ZKpE, decoded PTS 4.366667, dark fighter, raised-foot phase, sole toward camera, target relation partly obscured. That is better evidence than a row saying 'epic kick'. The production interpretation can then specify an R6 hip rotation and torso counter-lean, clearly labeled as a proposed solution.

Separate observation columns from construction columns. Observations may include image position, silhouette orientation, overlap and visible support. Construction columns may include proposed joint rotations, root path, camera field of view, effect owner and event marker. A two-dimensional image does not uniquely determine those three-dimensional settings. Use several frames and landmarks to narrow the possibilities. Leave an unavailable quantity blank instead of filling it with a plausible-looking precise number.

For framing, use normalized coordinates relative to the active picture area. Record the crop or letterbox boundary. A point at x=0.5 and y=0.5 is the image center, not a world position. Keep pixel measurements separate from projected size estimates. If an object is occluded, mark the visible part and do not invent the hidden boundary. A screen-space bounding box can be useful for camera matching while still being inadequate for collision or hitbox work.

## Phase-based retiming

To retime a reconstruction, use named anchors such as preparation start, commitment, intended contact, maximum displacement and ready recovery. A simple piecewise mapping between corresponding anchors gives an initial editorial hypothesis. If source phase endpoints are a and b and target endpoints are c and d, a linear mapping is c+(t-a)*(d-c)/(b-a), provided b is greater than a. This is an original mathematical construction, not a claim about a plugin's internal retiming implementation.

Linear phase mapping preserves order but changes velocity abruptly where slopes change. Inspect those boundaries. A stylized held pose may intentionally create a sharp timing change; a moving support foot may not tolerate it. Do not smooth everything automatically. Preserve the causal event alignment first, then adjust the path and interpolation where necessary. Contact positions, receiver reactions, VFX events and sound cues must follow the same approved event mapping. Otherwise a retimed punch may arrive before its effect or after its reaction.

## Evaluation contract

Store the reference time, proposed output time, mismatch and correction for every reviewed anchor. Test camera framing separately from body pose and effect timing. A recreation that gets one bright frame close while changing the attack direction is not a successful match. Conversely, a greybox with correct staging and timing may be the right next step even though its materials are unfinished. Judge each pass against the variables that pass is supposed to solve.

Ask Claude to retrieve the specific study and source media, produce the correspondence table, and name the largest unresolved uncertainty before authoring. Require normal-speed viewing of the eventual output, because the current research used still samples. Keep this dataset in retrieval as measured evidence with limitations, not as a universal quality score. Related: [reconstruction method](01%20Evidence-based%20scene%20reconstruction.md), [Punches VS Kicks](08%20Punches%20versus%20kicks%20-%20preserve%20the%20exchange.md), [Dempsey comparison](09%20Dempsey%20Roll%20-%20raw%20motion%20before%20spectacle.md).
