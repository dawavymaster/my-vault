---
title: "Give an AI animation assistant a failure case before a quality adjective"
tags: [research, cinematography, animation, ai, verification]
date: 2026-10-16
---

# Give an AI animation assistant a failure case before a quality adjective

A useful request for animation repair identifies an observable defect, the preserved intention and the evidence that would establish an improvement. In this campaign, the request can point to a particular saved frame: at 21.3125, the raw eighth-frame proxy turns its upper arm across the torso, while the evaluated source points down beside the body. The task is to preserve the source pose and its transitions, not to invent a more dramatic action.

The assistant's first job is to separate possible causes. Are the source endpoints wrong? Does the bake match its keys? Do the rotations choose inconsistent representations? Are the coordinate spaces different? Does the destination evaluate the same interpolation? Only the first three and the saved Blender evaluation are directly investigated here. No destination runtime has been tested, so it would be inaccurate to call the repaired artifact Roblox-ready.

An original working prompt can be explicit: inspect the retained raw experiment and compatible comparison; preserve source control curves, camera, segment lengths and scene scale; compare all four sample densities; retain the known failing times; report world and projected endpoint errors separately; and show source, failed and repaired images at the same time. If a test assumption fails, save the evidence and explain it before proposing another variable.

The prompt should also restrict the assistant's freedom. It must not hide the error by moving the camera, stretching the arm, changing the hand target, anchoring another player or lowering the reported precision. Those actions would answer a different question. If changing the source performance is artistically desirable, create a separate version with a separate purpose and review it as animation design. Technical correction and artistic revision can support each other without being conflated.

Require a handoff that another session can reproduce. The package retains source hashes, scripts, sixteen baked scene variants, measured schedules, failed expectations and targeted checks. Its README explains how to place the prior two source scenes beside the scripts in a new work folder. The scripts intentionally preserve the raw and random-verifier assertions that failed. A shell process returning zero is not accepted as proof that the Python checks passed; the saved JSON and logs must be read.

This is AI-assisted procedural authoring and review, not model training. No motion-generation weights, datasets or checkpoints were installed. The assistant authored and executed a diagnostic through Blender, examined images and wrote production guidance. That capability can be valuable without claiming that a language model has learned a new motor skill or that the vault changes its underlying weights.

For a real SMASH cinematic, extend the handoff with a shot purpose, character intent, support ledger and separately approved gameplay event. Preserve the existing locomotion and interface. G-only restrictions still govern any stun, anchoring, dragging or other control denial. The offline reach is a neutral test object; it authorizes no live move, camera sequence or roster change.

## Evidence and scope

[Lab evidence](Artifacts/README.md) · [Measurements](Artifacts/experiment.json) · [Compatible comparison](Artifacts/compatible-euler/experiment.json) · [Independent probes](Artifacts/verification.json) · [Targeted verification](Artifacts/targeted-verification.json)

## Connections

[An AI sampler must report timing failures separately from image gains](../../../03%20VFX/Cinematic%20Atlas/Phase-preserving%20VFX%20lab/An%20AI%20sampler%20must%20report%20timing%20failures%20separately%20from%20image%20gains.md) · [Integer-frame agreement can hide a subframe bake mismatch](../Support%20and%20contact%20lab/Integer-frame%20agreement%20can%20hide%20a%20subframe%20bake%20mismatch.md) · [Dense motion index](INDEX.md)
