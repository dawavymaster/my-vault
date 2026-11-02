---
title: "Preserve rotation and contact across Blender export"
date: 2026-10-17
tags: [animation, r6, blender, export, continuity, claude]
status: researched-guidance
implementation: false
---

# Preserve rotation and contact across Blender export

## Preserve the evaluated action

A Blender control rig, the baked animation, the exported file, and the imported Roblox animation are four different representations. A smooth control-rig preview does not establish that the latter three preserve it. Keep a source copy and a small witness action containing a turn, a planted contact, a fast strike, and a recovery. Record Blender version, exporter version, frame rate, unit scale, rig axes, action range, and channel assumptions before comparison.

Blender's Bake Action evaluates final motion, including drivers and constraints, and can key the evaluated transforms through Visual Keying. Baking and clearing constraints should be done on a controlled copy, then checked for equivalent poses. The cited manual is Blender 4.4, matching the known local major/minor installation; its localized page contains the relevant English operator descriptions. [Bake Action](https://docs.blender.org/manual/ru/4.4/editors/nla/editing/strip.html).

## Detect rotation representation failures

Equivalent orientations can have very different Euler values. A sequence that jumps between representations can interpolate through an unintended large rotation even though both endpoint poses look correct. Do not conclude that adding keys solves this. A dense bake can reproduce or concentrate the discontinuity, and inspection only at integer frames can miss it.

Blender's documented Euler filter works on rotation-axis triplets and also adjusts full-turn differences. That makes it a targeted tool, not a guarantee of correct choreography. Preserve intentional full spins and compare the filtered result against the source. The linked release note documents the mechanism historically; it does not establish that every exporter or current imported rig uses the same rotation representation. [Blender Euler filter explanation](https://developer.blender.org/docs/release_notes/2.92/animation_rigging/).

For a spin attack, write down its intended signed travel before filtering: for example, one complete rotation followed by a partial recovery. A tool that minimizes representation jumps must not erase the desired turn. For a small shoulder correction, by contrast, an unexpected almost-full revolution is a strong representation-error clue. Check the actual transformed limb and its contact path, not only the graph's apparent visual smoothness.

Quaternions are also not a universal artistic repair. Choosing a different representation can change interpolation, while pose timing, root travel, and contact demands remain wrong. Specify the representation used by authoring, bake, export, and runtime stages. If one stage converts it, inspect that boundary independently.

## Compare between the keys

Use a deterministic probe set that includes authored keys, midpoint samples, times immediately before and after contact changes, and the specific interval where the user observed a twitch. Add wider coverage only after the known failure is reproduced. Uniform or random probes alone can skip a brief problem. The vault's previous [dense bake experiment](../../Cinematic%20Atlas/Dense%20motion%20bake%20lab/More%20animation%20keys%20can%20amplify%20a%20rotation%20discontinuity.md) supports this diagnostic concern, but used proxy rods rather than a shipped R6 character.

Compare world transforms of visible rigid parts, bottom-surface contact witnesses, and projected screen positions from the intended camera. A rotational error near a shoulder can create a much larger positional error at the far end of an arm. A root-space pose match can coexist with incorrect world travel. Include both rather than substituting a single generic error score.

Keep interpolation changes local to their purpose. A hold may need a stable plateau; a strike may need decisive spacing; a recovery may need a softer approach. Automatically smoothing an entire action can introduce overshoot or weaken timing. If an automatic handle change improves one joint, inspect neighboring intervals because curve edits can alter more than the selected pose.

## Claude export prompt

**Prompt:** "Save a source and a bake copy. Record the complete transform and timing contract. Compare evaluated source, baked copy, exported/imported clip, and final runtime at matched times. Probe contact changes and suspected discontinuities between keys. Preserve intentional spins. Report maximum pose/contact error with the time, stage, and screenshot that exposes it."

**Negative prompt:** "Do not report export success from an existing file alone; do not clear constraints in the only source; do not increase bake density without measuring the error; do not compare unmatched times; do not apply Euler filtering to intentional rotations without review; do not call the existing two-bone proxy laboratory an R6 round-trip test."

Acceptance requires a saved comparison artifact and verified imported behavior on the intended rig. This note proposes the procedure; no new bake, R6 export, or Roblox import was executed for this document.

Related: [Mechanics index](INDEX.md) · [Runtime ownership diagnosis](03%20Diagnose%20twitching%20by%20separating%20animation%20owners.md) · [Support planning](02%20Plan%20support%20before%20moving%20the%20root.md) · [Subframe bake mismatch study](../../Cinematic%20Atlas/Support%20and%20contact%20lab/Integer-frame%20agreement%20can%20hide%20a%20subframe%20bake%20mismatch.md)
