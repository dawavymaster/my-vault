---
title: "Loop lifecycle and cancellation"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Loop lifecycle and cancellation

Related: [Discipline index](INDEX.md) · [Routing ownership and duplicate playback](Routing%20ownership%20and%20duplicate%20playback.md) · [Music state transitions and recovery](Music%20state%20transitions%20and%20recovery.md) · [Temporary objects and interruption cleanup](../../../14%20Studio%20Production/Knowledge/Concepts/Temporary%20objects%20and%20interruption%20cleanup.md)

Persistent power hums require a lifecycle, not just a play command. Define the states absent, starting, sustained, stopping and disposed, with a single owner for every transition. A beam that has ended must not leave a hum attached to a discarded character. A stopped loop must not resume because an older delayed startup callback finally runs.

Use Roblox's distinction between audio source objects and their connections as the routing foundation. [Audio objects](https://create.roblox.com/docs/audio/objects) The SMASH proposal is a generation token per active effect: any deferred completion must still belong to the current effect before changing playback. Specify whether interruption cuts immediately, fades the active sound or plays a short release. Keep release tails separately owned so cleaning the main loop does not unexpectedly remove intentional decay.

The validation exercise should end the same ability through ordinary completion, death, respawn, target disappearance, match exit and repeated activation attempts. Listen after each exit and inspect the remaining audio objects and event connections. Repeat long enough to reveal accumulating sources, not just one successful cast. Measure object counts after a settling period and compare them with the initial baseline. A fade is a presentation choice; cleanup must still complete if the character or its containing folder is removed before the fade finishes.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
