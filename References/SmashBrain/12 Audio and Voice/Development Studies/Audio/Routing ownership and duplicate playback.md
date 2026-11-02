---
title: "Routing ownership and duplicate playback"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Routing ownership and duplicate playback

Related: [Discipline index](INDEX.md) · [Loop lifecycle and cancellation](Loop%20lifecycle%20and%20cancellation.md) · [Audio event timing and visual contact](Audio%20event%20timing%20and%20visual%20contact.md) · [Remotes and events](../../../09%20Physics%20and%20Networking/SMASH%20Production/Remotes%20and%20events.md)

A sound can be perfectly authored yet play twice because both a local attack prediction and a replicated confirmation start it. Begin an audio routing plan with who owns the event, who may hear it, and which state transition permits playback. Separate initiating a gesture from confirming its result. A local swing can provide immediate feedback while a hit confirmation remains tied to the accepted outcome.

The modular audio documentation separates sources, wires, spatial emitters, listeners and device output. [Audio objects](https://create.roblox.com/docs/audio/objects) Draw the intended path for one cue before building many copies. Mark any branch that intentionally feeds more than one listener or mix layer. During future integration, inventory legacy Sound objects alongside modular graphs so the same asset is not unknowingly routed through both systems.

A useful diagnostic scenario is two players watching one attack, followed by a late observer arriving during a loop. Record the number of cue starts per participant and the event identifiers that caused them. Repeated requests, character respawn and delayed confirmation should not create an extra impact. A late observer may need the active loop state but should not receive every historical startup sound. This investigation tests event ownership; changing volume until duplicates become unobtrusive merely conceals the underlying error.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
