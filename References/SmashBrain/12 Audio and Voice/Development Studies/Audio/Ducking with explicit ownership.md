---
title: "Ducking with explicit ownership"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Ducking with explicit ownership

Related: [Discipline index](INDEX.md) · [Combat cue priority and masking](Combat%20cue%20priority%20and%20masking.md) · [Player volume settings and safe defaults](Player%20volume%20settings%20and%20safe%20defaults.md) · [Hero voice lines](../../SMASH%20Production/Hero%20voice%20lines.md)

Ducking should make a specific message understandable, then restore the previous mix. Define the triggering event, affected categories, attack and recovery behavior, and what happens when another trigger overlaps. A cinematic, announcer and nearby danger may all request space at once. Three independent scripts restoring the music to their remembered values can leave the final mix arbitrarily loud or quiet.

Roblox documents compression and ducking as audio effect uses. [Audio effects](https://create.roblox.com/docs/audio/effects) The production proposal is to centralize category gain decisions or combine named requests through a deterministic policy. Let requests expire or be released by their owner; never assume that a completion callback always arrives. Preserve player volume preferences as the baseline beneath temporary processing.

Test nested cases: dialogue begins, a danger cue interrupts it, the player exits the cinematic, and the character respawns before the dialogue ends. Track the active requests and resulting gains through the sequence. After all requests end, compare the mix to the player's actual selected settings rather than a hardcoded default. Also audition at low listening volume: ducking that technically reduces the music but leaves the warning itself inaudible has not fulfilled its purpose. Avoid using aggressive pumping as a substitute for choosing cleaner, more distinct cue spectra.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
