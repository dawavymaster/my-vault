---
title: "Cold audio starts and loading priorities"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Cold audio starts and loading priorities

Related: [Discipline index](INDEX.md) · [Audio permissions and fallback assets](Audio%20permissions%20and%20fallback%20assets.md) · [Routing ownership and duplicate playback](Routing%20ownership%20and%20duplicate%20playback.md) · [Loading screen](../../../11%20UI%20and%20UX/SMASH%20Production/Loading%20screen.md)

The first use of a cue may reveal loading behavior that disappears after repeated auditions. Divide sounds by when they must become available: immediate UI acknowledgement, common combat events, selected character audio and rare cinematic decoration. A loading plan should improve the first meaningful experience without bringing the entire roster's audio into memory at join.

Roblox's performance guidance identifies loading unnecessary audio as a possible memory contributor. [Improve performance](https://create.roblox.com/docs/performance-optimization/improve) The SMASH proposal is to prepare the selected experience slice and retain a fallback for late or unavailable cues. Do not let audio readiness grant damage, delay server authority or permanently lock input. A missing flourish can be omitted while the approved action still resolves correctly.

Run separate cold and warmed tests and label them explicitly. Start with a new client session, choose a character, enter combat and trigger each important cue once. Record whether the cue starts late, is absent or plays after its useful moment. Then repeat the same sequence to distinguish initial availability from a recurring scheduling defect. Inspect memory after changing characters several times to find retained unused audio. Acceptance should cover both prompt feedback and bounded resource use. Preloading every file can hide first-use delay in a small test while creating a longer and less reliable join for real players.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
