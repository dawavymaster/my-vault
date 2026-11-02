---
title: "Music state transitions and recovery"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Music state transitions and recovery

Related: [Discipline index](INDEX.md) · [Loop lifecycle and cancellation](Loop%20lifecycle%20and%20cancellation.md) · [Player volume settings and safe defaults](Player%20volume%20settings%20and%20safe%20defaults.md) · [Match flow](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Match%20flow.md)

Music should follow a small set of meaningful game states rather than every visual event. Draft a transition table for lobby, active match, personal cinematic, result and return. Identify which system owns the state and whether a transition can be interrupted. Two simultaneous tracks may be an intentional crossfade, but two tracks persisting after a match reset usually indicate missing ownership.

Roblox provides source and output routing through modular audio objects. [Audio objects](https://create.roblox.com/docs/audio/objects) The proposed SMASH design places music decisions behind one state controller while retaining player settings. Track the requested state separately from what has finished loading. If a result arrives while a battle track is still becoming ready, its stale completion must not overwrite the result music.

Audition the full sequence including a canceled queue, a match that ends quickly, a disconnected participant and a return to lobby during a crossfade. Record which track owns the foreground and whether any transition produces an abrupt level jump. Review emotional pacing at ordinary listening levels, not only in headphones at maximum volume. An unresolved loading failure should lead to a stable quiet fallback, not a retry loop that creates many players. Keep the scene's essential status visible in the approved UI so music remains support rather than the sole explanation of state.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
