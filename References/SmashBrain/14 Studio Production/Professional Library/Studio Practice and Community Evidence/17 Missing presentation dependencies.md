---
title: Missing presentation dependencies
date: 2026-10-24
tags: [smash, professional-library, vfx, audio, robustness]
type: applied-study
implementation: false
---

# Missing presentation dependencies

Evidence context: [Roblox performance guidance](https://create.roblox.com/docs/performance-optimization/improve) (selected primary technical sections); [Riot 2XKO production and balance account](https://2xko.riotgames.com/en-us/news/dev/2xko-live-balance-philosophy/) (previously read primary historical studio account). See [source boundaries](SOURCES.md). Methods and examples below are original proposals, not measured SMASH outcomes.

A gameplay event should not become incomprehensible because a decorative dependency fails. A missing texture, unavailable sound, delayed animation, or unready camera asset can expose hidden assumptions in a polished sequence. Define the minimum presentation needed to communicate the event and the fallback behavior when optional components are absent. This is a production resilience exercise, not a claim that current SMASH assets are failing.

Create a dependency table for one move. Distinguish gameplay authorization from presentation readiness. A cosmetic sound should not grant damage, and a missing visual flourish should not leave the character permanently recovering. Conversely, if a critical warning cannot be presented, the design needs an explicit policy rather than silently allowing an unreadable attack. The correct policy depends on the move and current architecture and must be reviewed rather than guessed.

For a hypothetical Iron Man charge, identify a minimal readable origin and commitment cue. Then remove the most elaborate layer in a controlled test specification. Can the player still understand that the action is preparing? If the sound is absent, does the visual cue carry the necessary meaning? If the camera fails to acquire, can ordinary gameplay continue coherently? These are separate cases, not one blanket missing-assets test.

Keep fallbacks modest and truthful. A fallback should not imply a different range, target, or timing. It should also not conceal that an optional asset failed when developers need to diagnose the issue. Use appropriate internal evidence while keeping player-facing behavior clear. Do not expose implementation jargon in the normal user flow merely because a production note contains it.

Review partial completion. An effect may start successfully and then lose its parent, target, or event connection. The lifecycle contract should define whether remaining presentation ends, follows a safe reference, or transitions to a simpler result. Avoid indefinite waiting for a signal that may never arrive. Preserve current control limits and ensure a visual failure does not create additional gameplay restriction simply to protect the cinematic.

Pass when critical information remains honest under the selected missing-dependency cases and the action returns to a valid state. Fail when a missing sound stalls the move, a failed camera traps the player, or a fallback effect misrepresents danger. Record the exact cases tested and do not infer universal reliability from a normal successful take.

**Prompt:** Separate gameplay authority, essential information, and optional presentation dependencies. Define bounded fallbacks for missing or late components and test partial completion. Preserve current combat rules. Report resilience evidence separately from ordinary visual approval.

Related:
- [[16 Reused effects and reset contracts]]
- [[12 Camera collision and composition bailout]]
- [[36 Content acceptance by evidence type]]
- [Competence benchmarks](BENCHMARKS.md)
- [Applicability hub](INDEX.md)
