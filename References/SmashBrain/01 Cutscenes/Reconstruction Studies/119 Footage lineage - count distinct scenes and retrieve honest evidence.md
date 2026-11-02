---
title: 119 Footage lineage - count distinct scenes and retrieve honest evidence
date: 2026-10-26
tags: [cutscenes, evidence, RAG, deduplication, VFX]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 119 Footage lineage - count distinct scenes and retrieve honest evidence

## The duplicate found in this pass

[Copious Animations — Admins vs Hackers Episode 2](https://www.youtube.com/watch?v=OGkGfzoTDk4) was downloaded as a new source file and sampled at 48 overview times plus 24 detail times. Its local file is 1,235,817,708 bytes. Several sampled compositions also appear in the already-held [Digital Chaos full-movie compilation](https://www.youtube.com/watch?v=p-fnLnCFcaM). A new URL and a different file hash therefore do not establish new footage.

The comparison used small image hashes to nominate likely pairs, followed by visual inspection. Matching pairs include the purple-lit figure in the city and the tilted gold-lit face and hat composition. Other nominated pairs share the green figure's environment and framing. The comparison receipt records candidate matches; a hash distance by itself is not proof. Black opening frames are especially poor evidence because unrelated videos can share them. The entire new episode file is conservatively excluded from the strict qualifying-byte tally rather than counting unproven portions.

## What deeper samples still teach

The 830–1000 second detail pass contains a cyan figure with luminous square motifs, a yellow-headed figure, a dark canine-like companion, water, monoliths and a large hammer. Near 896.57, a bright circular shape sits in front of the cyan figure. Later images show particles around a raised arm, a gold glow around the yellow-headed figure, an airborne hammer pose and a transition to a red-lit version of the square motifs. Source subtitles are visible, but the study does not reproduce the dialogue or infer canon beyond this creator's animation.

The useful artistic question is how the image separates prop, body and energy. The hammer's silhouette is physical and directional, while the glow and suspended particles describe a different layer. For SMASH, that suggests a physical prop plus nonmesh energy proposal, not an instruction to copy an unknown source mesh or a claim that the creator used particles. The sample spacing is too wide to evaluate the full hammer arc, weight transfer or exact attachment timing. Those remain open until a targeted motion review.

## Original evidence model

Keep acquisition identity, footage identity and review identity separate. Acquisition identity records URL, uploader, bytes, hash and format. Footage identity records whether the scenes overlap another source, whether a compilation contains the original and what intervals remain genuinely new. Review identity records which timestamps were examined and whether the method was discovery, sampled images, continuous playback, audio review or implementation testing.

A reference can become more useful through a new detailed study without increasing the distinct-footage byte total. Conversely, a large file can increase storage without increasing knowledge. Count both honestly. This campaign's strict media target concerns distinct qualifying cinematic footage; it does not count derived contact sheets, indexes, multiple encodes or duplicated scenes merely because they have different filenames.

## Retrieval requirements

When RAG returns this source, the answer should expose the duplicate relationship and review limits. It should not recommend downloading both parents again. A prompt about cyan hammer effects should retrieve the relevant time interval and the warning that precise motion is unverified. A prompt about library size should retrieve qualification receipts rather than summing every MP4 under the vault. These two queries need different evidence fields.

Cross-source matching remains incomplete. The present comparison sampled a finite set of images and manually inspected a handful of candidates. It does not certify the entire library as free of every reused scene. Record that limitation while making the conservative exclusion already supported by evidence. Keep the original parent available for traceability; removing it is unnecessary for accurate counting.

Prompt: “Before adding a media source to the qualifying total, compare its scene lineage against existing originals and compilations. Use hashes for candidate discovery and manual visual checks for relevant pairs. Separate new files from new footage and deeper study. Report actual qualifying intervals and uncertainty; never inflate a target by duplicated encodes.”

Related: [116 Cutscene cost sheet - image complexity and retained memory](116%20Cutscene%20cost%20sheet%20-%20image%20complexity%20and%20retained%20memory.md) for cost evidence and [118 Narrative direction packet - intention before camera polish](118%20Narrative%20direction%20packet%20-%20intention%20before%20camera%20polish.md) for concise source packets. The result strengthens retrieval and measurement; it does not claim complete viewing or model-weight training.
