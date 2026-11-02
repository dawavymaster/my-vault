---
title: 137 Nonmesh reveal effects - preserve the pose and the room
date: 2026-10-26
tags: [VFX, nonmesh, Forge, cutscenes, optimization]
evidence: sampled-images-primary-text-original-exercises
implementation_tested: false
---

# 137 Nonmesh reveal effects - preserve the pose and the room

## Observed cue and scope

The [Ink Game trailer](https://www.youtube.com/watch?v=5fOj0A8waBI) makes a distant figure readable through a warm lamp pool, dark foreground walls and a bright head silhouette. The [MAYDAY reference](https://www.youtube.com/watch?v=qo6775SIxPo) uses cyan eye/energy imagery outdoors and red environmental lighting in the later confrontation. These sampled appearances do not reveal their original effect implementations. This note proposes a Roblox design method; it does not claim a mesh, particle or post-processing technique was reverse engineered from compressed frames.

## Give every layer a job

Write one visual sentence for the power: energy gathers into a hand, a charge travels along a weapon, or a pressure wave leaves a contact point. Then assign components to the nouns and verbs. A particle texture can supply a brief spark or mist; a beam can describe a deliberate path between attachments; a trail can record a moving edge; a small light can connect the event to nearby surfaces. These are candidate component roles, not a requirement to use all of them at once.

Keep three spatial scales distinct. The local cue identifies the emitter. The travelling cue communicates direction. The environmental response communicates consequence. If all three occupy the entire screen at the same time, the viewer loses the causal sequence. Reduce the largest layer first when readability fails. A brighter white centre is not automatically a clearer effect.

For a quiet reveal, the environment may react before the whole power is visible. A restrained shift near the hand can draw attention without covering the face. For a fast strike, the effect should make the path and contact easier to understand, then clear enough space for recovery. The body must remain the carrier of intent. Use [133 Patient reveal direction - Ink Game corridor trailer](133%20Patient%20reveal%20direction%20-%20Ink%20Game%20corridor%20trailer.md) for a reveal and [134 Mayday close combat - guarding continuity and honest timing analysis](134%20Mayday%20close%20combat%20-%20guarding%20continuity%20and%20honest%20timing%20analysis.md) for close combat.

## R6 attachment discipline

Define attachments in relation to the real six-part rig and the intended physical prop. Do not attach a spark to a temporary helper that disappears during export. Inspect local orientation at neutral, anticipation and peak poses. An emitter that faces correctly in neutral can point into the torso after a large whole-arm rotation.

State whether the effect follows the moving attachment, remains at the emission position, or travels independently. This decision changes the perceived force. A contact flash that follows a retreating hand can imply the impact happened in the air. A lingering trail can falsely show a second attack path if it is not cleared when the move is cancelled. The state contract should cover completion, interruption, respawn and repeat activation.

Current owner choices remain binding: nonmesh spatial energy is preferred; Green Lantern constructs are a scoped exception; tangible props may be meshes. Forge is the chosen VFX authoring tool, but its installed controls were not inspected in this session. Describe the desired emission and timing first, then verify the available Forge controls during implementation. Do not claim an effect is Forge-ready merely because a prompt names Forge.

## Deliberate exaggeration without concealment

Exaggerate the dominant direction, scale contrast or timing contrast. Keep a recognizable beginning and end. Do not add unrelated rings, random zigzags and constant shake to compensate for weak choreography. Evaluate with bloom disabled and against both light and dark backgrounds. A white effect that only reads on a dark test plane is not ready for a mixed arena.

For a proposed effect, capture body-only, body-plus-core, and full-stack versions using identical camera timing. Ask whether the contact can be located, which fighter owns the effect, and when the danger has ended. If the full version is less clear, remove or retime layers. The answer should be visible without explaining it in text.

## Optimization evidence

Define the target device and a repeatable stress scene before claiming optimization. Compare an idle baseline, one effect, and overlapping effects at the expected encounter density. Record frame time, visible density, lifetime, screen coverage and cleanup behavior. Change one variable at a time. A smaller file on disk is not proof of cheaper rendering, and a high-end desktop capture is not a mobile benchmark.

No runtime measurements or Forge tests were performed here. This note supplies the design and evaluation contract to be measured later. Connect cleanup and ownership to [135 R6 upper-body contracts - preserving locomotion without hiding footwork](135%20R6%20upper-body%20contracts%20-%20preserving%20locomotion%20without%20hiding%20footwork.md), and package a minimal effect rehearsal with the Claude prompt in [139 Claude rehearsal brief - directed R6 cinema with delivery gates](139%20Claude%20rehearsal%20brief%20-%20directed%20R6%20cinema%20with%20delivery%20gates.md).
