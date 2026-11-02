---
title: "Loop boundaries beyond matching the first pose"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Loop boundaries beyond matching the first pose

Roblox's Animation Editor guide notes that a loop needs matching ending keys because the end does not automatically interpolate into the beginning. [Official loop guidance](https://create.roblox.com/docs/animation/editor).

Matching the first and last pose is necessary but does not guarantee a convincing loop. SMASH review should also compare movement direction and speed near the seam. A hand can arrive at exactly the same position yet visibly hesitate because the incoming motion slows to zero and the outgoing motion starts in a different direction. Secondary objects may expose the seam even when the torso looks continuous.

For a future authorized idle or effect-support animation, identify a stable phase boundary: a point where the primary pose, secondary motion and prop relationship can repeat coherently. Avoid solving the seam by adding a long dead hold that makes a restless hero look inactive. Conversely, tiny motion everywhere can make a powerful stance look nervous. The loop's motion hierarchy should match the approved character identity.

A useful review plays many consecutive cycles and alternates between a fixed close view and gameplay framing. Mark every perceived hitch before inspecting curves, so the investigation follows visible evidence. Check attachment points, head direction and any event markers for duplicates at the seam. Test entering and exiting the loop as separate transitions. This research does not authorize replacing Loco190 or approved speedster idles; it establishes a way to evaluate an explicitly requested future loop without confusing pose continuity with motion continuity.

Related: [Discipline index](INDEX.md) · [Animation markers as semantic production cues](Animation%20markers%20as%20semantic%20production%20cues.md) · [Blend windows that preserve contact poses](Blend%20windows%20that%20preserve%20contact%20poses.md) · [Secondary motion with an explicit settling deadline](Secondary%20motion%20with%20an%20explicit%20settling%20deadline.md)

## Sources and evidence scope

- [Roblox - Animation Editor](https://create.roblox.com/docs/animation/editor)
