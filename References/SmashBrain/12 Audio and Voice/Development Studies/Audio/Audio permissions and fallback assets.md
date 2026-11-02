---
title: "Audio permissions and fallback assets"
tags: [development, audio]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Audio permissions and fallback assets

Related: [Discipline index](INDEX.md) · [Cold audio starts and loading priorities](Cold%20audio%20starts%20and%20loading%20priorities.md) · [Voice concurrency in crowded fights](Voice%20concurrency%20in%20crowded%20fights.md) · [Required tools per job](../../../14%20Studio%20Production/Workflows/Required%20tools%20per%20job.md)

A local preview is not enough to prove that an uploaded sound will work in the published experience. Maintain a small audio manifest containing intended event, asset ID, ownership, permitted experience, source provenance and fallback. This is especially important when a collaborator imports a file under their personal account while the game belongs elsewhere.

Roblox documents private audio and explicit usage permissions for experiences. [Audio assets](https://create.roblox.com/docs/audio/assets) Treat permission verification as a release dependency. A downloaded reference clip belongs in the research library; it does not become an approved shipped audio asset merely because the game can technically play a file. Keep authored or properly licensed production sounds distinguishable from study media.

During a future release check, audition through the intended experience and a normal permitted player context, then deliberately substitute an unavailable asset in a test copy. The result should preserve game logic and visual feedback while using a modest fallback or silence. Avoid retrying forever or blocking an entire ability on a failed sound. Record moderation or access failures separately from timing and routing problems. When replacing an asset, update the manifest and test the actual ID used by the game, not just a similarly named source file in the creator's folder.

*Evidence: official documentation consulted 2026-10-15; production decisions and validation exercises here are proposed SMASH guidance, not executed tests.*
