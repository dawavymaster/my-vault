---
title: "Spatial warnings and listener perspective"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Spatial warnings and listener perspective

Related: [Discipline index](INDEX.md) · [Mono speaker cue recognition](Mono%20speaker%20cue%20recognition.md) · [Environmental transitions without mix jumps](Environmental%20transitions%20without%20mix%20jumps.md) · [Camera ownership and safe return](../../../14%20Studio%20Production/Knowledge/Concepts/Camera%20ownership%20and%20safe%20return.md)

Choose the reference frame of a warning deliberately. A world-space projectile, a personal cooldown reminder and a cinematic score do not need the same spatial behavior. For an arena threat, the relevant question is whether the listener can infer useful direction and proximity while the camera or character moves. A beautiful stereo asset can still communicate a misleading location if its playback path contradicts the event.

Roblox's modular system distinguishes an emitter from a listener and an output device. [Audio objects](https://create.roblox.com/docs/audio/objects) Treat the listener choice as part of camera design. During a cutscene, decide whether continuing arena sounds should follow the shot or the player's gameplay perspective. That decision depends on whether the player can still act and which information is relevant; it must not create awareness of hidden opponents that ordinary play would withhold.

Test a fixed threat with the player rotating, the camera orbiting, and the camera temporarily detached for an approved cinematic. Include headphones and phone speakers. Ask testers to point toward the perceived source before showing the true position. If the direction becomes ambiguous, strengthen visual support instead of relying on loudness alone. Document any intentional non-spatial warning as a personal alert so future audio work does not accidentally convert it into a world beacon.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
