---
title: "Reference study protocol (how to really watch a clip)"
tags: [research, claude-campaign, track-f, reference, animation, video, protocol]
date: 2026-10-25
---
# Reference study protocol (how to really watch a clip)

Related: [Track F index](INDEX.md) · [Session failure case studies](00%20Session%20failure%20case%20studies%202026-10-25.md) · [Vision limits and zoom](08%20Vision%20limits%20and%20zoom.md) · [Reference boards and packets](18%20Reference%20boards%20and%20packets.md) · [Spider-Man X punch reference](../../../91%20Shared%20References/Reference%20Collections/Spider-Man%20X%20punch%20reference%20%28Inferno%20Charge%29.md) · [Reference-first creation and visual acceptance](../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)

## Purpose

A step-by-step READ-DO protocol for studying a reference clip before animating, so a jump-spin haymaker is never read as a low lunge again. It covers frame extraction, crop choice, the beat sheet and the final check against the owner's words.

## Mechanism

Three things went wrong with the Haymaker clip, and each has a mechanical cause.

1. **Crop removes context.** Claude sees each image at a fixed resolution. Big images are downscaled and small details are lost, which is why Anthropic recommends a crop or zoom step for detail ([crop tool cookbook](https://platform.claude.com/cookbook/multimodal-crop-tool)). The reverse also holds: a tight crop keeps the detail and throws away the relationships. Height above ground, travel distance and the camera are only readable with the floor, the shadow and the target in frame. You need both passes: wide for "what happens", tight for "how the body does it".
2. **Stills hide motion.** A full yaw spin sampled every two frames looks like a sequence of different twists. Rotation, rhythm and weight read from playback, not from a grid. Animation teachers ask students to scrub the footage, mark each major change in weight or pose with its frame number, and only then build key poses ([Animation Mentor](https://animationmentor.com/blog/5-key-steps-for-effective-blocking/)).
3. **No read-back.** A beat sheet is a hypothesis. It has to be tested against the owner's description of the clip before anyone animates from it.

## Protocol (READ-DO, in order)

**Step 0: Write down the owner's words.** Copy the request verbatim: the clip path, the timestamps and every adjective ("EXACTLY like", "jumping high", "spinning", "groove"). These are the acceptance criteria.

**Step 1: Normal-speed viewing, first.** Play the excerpt at normal speed at least three times, plus once with a second of lead-in and lead-out. If no player is available, export a low-res GIF or MP4 of the excerpt and step through it as a strip with every frame. Write one sentence: "He ___, then ___, then ___." Do not zoom yet.

**Step 2: Wide pass (context).** Extract frames covering the whole game view, including the floor, the character's shadow, the target and any landmarks. For ultrawide captures, crop to the game region only (for example x 1370 to 3480 on the 5120x1440 capture), not to the character. Use every frame for fast actions (under 0.5 s), every second frame otherwise. Answer:
- Is the character ever airborne? How far is the shadow from the feet, measured in body heights?
- Which way does the body face at each beat (front, back, side)? A visible back means at least a half turn.
- How far does the root travel, measured against a landmark?
- Where is the camera? Does it move?

**Step 3: Tight pass (body mechanics).** Now crop on the character, ideally at 2x zoom, for the key frames only. Note the lead limb, hip-shoulder coil, the supporting foot or "airborne", arcs and the contact frame.

**Step 4: Beat sheet.** Write a table: time range, beat name, body (R6 reading), support (foot or airborne, with shadow evidence), facing, root travel and VFX. Every beat cites the frame range that proves it.

**Step 5: Read-back test.** Put the owner's words from step 0 beside the beat sheet. For each word, point to the beat that delivers it. If a word has no beat ("spinning" with no spin beat), the sheet is wrong. Go back to step 2. Then write the one-sentence summary again and compare it with the step-1 sentence.

**Step 6: Confirm when it is ambiguous.** If any beat rests on a single frame or a guess (is it a spin or a twist?), ask the owner one specific question with a contact-sheet image: "At 5.70 to 5.95 I read a full air spin. Correct?" One question costs less than a rebuild.

**Step 7: Receipt.** Record in the reference note: the path, excerpt times, review modes used (normal-speed playback, wide frames, tight frames, audio or none), frame step, what was observed, the adaptation for R6, and limits.

## Application to SMASH

- Helpers get the beat sheet and the wide sheets, not only tight crops. The [Helper brief template](33%20Helper%20brief%20template%20for%20visual%20tasks.md) requires both.
- The reviewer compares the candidate clip with the **wide** reference sheet at matched beats. If the review uses the same beat sheet as the build, it cannot catch a misread. So the reviewer reads the owner's words first and re-derives the main beats from the wide sheet independently.
- Tools: PyAV or ffmpeg for frame extraction (already used for the Spider-Man study), Blender's video sequencer or a browser player for normal-speed viewing.

## Failure checklist

- [ ] All my sheets are cropped on the character, so no floor or shadow is visible.
- [ ] I never watched it at normal speed.
- [ ] My beat sheet has no "support" column.
- [ ] An adjective from the owner's request has no matching beat.
- [ ] A key beat rests on one frame and I did not ask.
- [ ] The reviewer used my beat sheet instead of the clip.

## Sources

- [official] Anthropic crop tool cookbook, https://platform.claude.com/cookbook/multimodal-crop-tool. Read via a fetched summary (downscaling, patch size, the zoom benchmark).
- [official] Prompting best practices, "Improved vision capabilities" (analysing video by breaking it into frames; crop tool), https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices. Read.
- [community lead] Animation Mentor, "5 key steps for effective blocking", https://animationmentor.com/blog/5-key-steps-for-effective-blocking/. Read via a search excerpt (thumbnail each major weight or pose change with its frame number).
- [vault] Spider-Man X punch reference note and its 2026-10-25 correction. Read in full.

## Evidence limits

The protocol has not been applied end to end to a new clip yet. The claim that a wide pass would have caught the jump is supported by the vault's correction (the wide sheets found it), but only for this one case. Claude's ability to judge rotation from sampled frames was not measured.

## Next exercise

Re-run steps 1 to 5 on the Inferno Charge clip from scratch, without reading the corrected note, and check whether the protocol alone reaches "high jump, air spin, overhead haymaker, slam". Then apply it to the next cutscene reference.
