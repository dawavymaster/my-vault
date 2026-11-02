---
title: "Studio capture pipeline and reusable direction packets"
tags: [cutscenes, r6, production, research]
date: 2026-10-26
status: source-study-and-original-production-guidance
implementation_tested: false
---

# Studio capture pipeline and reusable direction packets

## Primary production evidence

Matt Lundstrom's Roblox portfolio describes work spanning concepts, editing, motion, sound, capture, direction and custom tools. For one launch he describes building a pacing edit from storyboard animatics; for another he describes programmatic environment/camera work. His Hunt example describes a custom tool for placing and animating more than 200 avatars. These are the practitioner's own production claims, not independently audited results. [Portfolio](https://mattlundstrom.net/project/roblox). This session read the page; its embedded videos were not acquired or visually studied.

The useful lesson is that a professional result is an organized production process with explicit handoffs. It is not a single enormous prompt containing every possible visual adjective. The following packet structure is original guidance for this vault. It can help Claude use the research efficiently without pretending that access to many notes permanently trains model weights or proves studio-level output.

## The direction packet

Begin with a short scene purpose and the player-facing context. State whether the result is a trailer, a fixed cinematic, an in-game ability or a diagnostic animation. Then identify the current character version, rig restrictions, permitted tools and relevant owner rules. Retrieve only the notes that resolve the task's main uncertainties. Include the original reference media and the exact studied intervals. A link collection without an explanation of what each source contributes is an unfinished packet.

Next provide a beat table. Each beat needs an intention, attention owner, actor relationship, camera purpose and event boundary. A separate effects column states what the effect communicates and which object owns it. A separate implementation column states what is already verified and what remains proposed. Keep raw observation out of the instruction column so an uncertain inference cannot silently become a mandatory engine setting.

Then attach a small set of comparison frames. Use those frames to establish scale, silhouette and contact, not to demand a meaningless pixel-perfect match across different rigs and aspect ratios. Define the parts of the reference that matter: camera distance progression, body coil, receiver displacement, effect phase or material response. Name the parts intentionally adapted to R6. This gives an evaluator a fair basis for accepting or rejecting the output.

## Four production passes

The first pass is a storyboard or blocked animatic with a readable beginning, change and consequence. The second pass resolves body motion and contact on the actual rig. The third pass introduces the directed camera, effects, lighting and sound in dependency order. The fourth pass validates the delivered file or engine playback, including entry, exit, interruption and performance. Each pass should expose its largest remaining mismatch and stop calling it 'done' until that mismatch is addressed.

Reusable tools should remove repetitive setup while preserving artistic decisions. A camera-template tool may initialize named shots and metadata, but it should not choose arbitrary orbit angles for every move. A crowd tool may place background actors, but the director still assigns attention and silhouette. A material library may speed look development, but the selected material must fit the reference and the current performance budget. Automation is most valuable when its output remains inspectable and editable.

## Efficient retrieval without a quality shortcut

Use the local RAG to build a compact evidence packet, then read the cited source passages and inspect the relevant media. Keep source paths and line citations. If a packet contains stale rules or an unrelated example, fix the selection before authoring. Do not load all 41,000-plus indexed documents into every task, and do not assume that a retrieved passage is correct merely because it ranks highly. The source's evidence state matters.

To reduce repeated context, save the accepted beat table, approved camera decisions and measured failures in a small working manifest. On the next iteration, reload that manifest and the few changed references. Preserve the actual source links so a later reviewer can reconstruct the reasoning. A shorter packet can improve consistency if it contains the right constraints; a shorter packet that omits the contact or rig rule can create an expensive rework.

## Review prompt

Ask Claude to deliver the next concrete pass, its evidence, its two largest mismatches and the smallest useful revision. Require the final artifact to be inspected rather than only the script that generates it. For a cinematic, inspect the video; for a gameplay ability, inspect actual engine behavior under the relevant conditions. Research notes and synthetic checks are preparation, not substitutes for those observations. This session added guidance and source study, without modifying the live game.

Related: [production brief](07%20Claude%20reconstruction%20production%20brief.md), [reconstruction data](14%20Decoded%20timestamps%20and%20reconstruction%20data.md), [RAG guide](../../14%20Studio%20Production/Studio%20Playbook/SmashBrain%20RAG.md), [current owner rules](../../99%20Vault%20Administration/Rules/Owner%20preferences.md).
