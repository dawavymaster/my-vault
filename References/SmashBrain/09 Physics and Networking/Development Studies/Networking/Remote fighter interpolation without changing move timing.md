---
title: "Remote fighter interpolation without changing move timing"
tags: [development, engineering, networking ]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Remote fighter interpolation without changing move timing

## SMASH production guidance

Other fighters need smooth presentation without concealing their actual threat. Treat ordinary movement smoothing, authored attack motion and confirmed impact as different cases. An interpolation buffer can smooth samples, but additional delay also changes what the observer sees when deciding to guard. Choose any buffer from measured jitter and combat readability, not from a universal smoothing constant.

Keep the rendered representation separate from the authority used to decide hits where the existing architecture permits it. Do not gradually blend a teleport, respawn or cinematic placement as if it were walking. Mark discontinuities with a generation or explicit transition so the observer can reset its history. Preserve approved locomotion assets and the current steering implementation.

The failure case is smoothing every transform through the same long filter. A fast punch becomes a soft drift, or a fighter appears behind the position used by hit validation. Another is extrapolating indefinitely through a wall when updates stop. Cap speculative presentation and use a coherent fallback when information becomes stale.

Investigate observer recordings under stable delay, bursty delay and packet loss. Compare visible foot sliding, position discontinuities, attack startup clarity and disagreement with confirmed hits. Evaluate at the gameplay camera distance as well as close inspection. A smoother curve is not automatically a better combat result if it makes the opponent's timing less readable.

Basis: Physics ownership affects responsiveness and observer behavior. [Network ownership](https://create.roblox.com/docs/physics/network-ownership). The production decisions and proposed checks above are SMASH research synthesis, not runtime verification.

Related: [Networking](INDEX.md), [Prediction that can be corrected without duplicate effects](Prediction%20that%20can%20be%20corrected%20without%20duplicate%20effects.md), [A latency laboratory for combat disagreements](A%20latency%20laboratory%20for%20combat%20disagreements.md), [Clock domains for cooldowns deadlines and presentation](Clock%20domains%20for%20cooldowns%20deadlines%20and%20presentation.md), [Movement and speed tiers](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Movement%20and%20speed%20tiers.md)
