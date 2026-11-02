---
title: "09 Hierarchy transforms and attachment ownership"
tags: ["smash", "graphics-production", "claude-execution"]
date: 2026-10-24
type: original-production-study
---

# 09 Hierarchy transforms and attachment ownership

**Evidence status:** Original production synthesis. Linked primary passages inform the distinction being discussed; proposed tests were not executed. No live game, model, animation, profiler or audio changes are claimed.

Primary references: [Scenes](../glTF/Scenes.md), [Geometry](../glTF/Geometry.md), [Animations](../glTF/Animations.md).

A scene hierarchy describes how transforms compose. Animation channels can target specific nodes, while geometry may be attached or skinned through other relationships. These standard concepts help diagnose a prop that moves twice, drifts away or changes scale when attached. They do not replace inspection of the current Roblox rig and scripts.

Write down who owns each transform. A physical prop may inherit a hand transform, contain a local grip offset and have its own authored motion. If two systems both apply the same movement, the visible result can double it. If neither owns an expected offset after a transition, the prop can snap to an origin.

Start with a static attachment test at neutral scale. Then rotate the parent through representative poses while keeping the child offset unchanged. Add the intended animation only after that relationship works. Record whether transforms are local or world-space at every conversion boundary. The words position and rotation are insufficient without their reference frame.

For a lightsaber hilt, preserve the grip and blade origin as separate named relationships. The hilt is a physical prop; the blade effect must follow the project's current VFX constraints. An effect endpoint should not independently chase a world position if it is supposed to inherit the hilt's exact motion. Likewise, a released effect should not remain attached after the story says it has departed.

Use asymmetrical markers when investigating axis flips. A perfectly symmetrical test object can conceal a reversed orientation. Examine non-uniform scale deliberately rather than assuming a transform that works at uniform scale will behave identically. Avoid repairing an incorrect hierarchy by adding unexplained offsets at every use site.

Acceptance requires a single documented ownership chain and predictable behavior at equip, action, interruption and cleanup. Claude should provide the transform diagram, observed failures and localized correction. No rig or scene was edited for this note, and the imported renderer references do not grant additional animation-control APIs inside Roblox.

Related: [01 Export contracts before visual polish](01%20Export%20contracts%20before%20visual%20polish.md), [08 Animation interchange is not animation direction](08%20Animation%20interchange%20is%20not%20animation%20direction.md), [11 Feature negotiation and honest fallbacks](11%20Feature%20negotiation%20and%20honest%20fallbacks.md), [Study index](INDEX.md).
