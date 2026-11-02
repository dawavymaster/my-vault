---
title: "Preserving snap when smoothing noisy motion"
tags: [development, art, animation-and-rigging]
date: 2026-10-15
status: researched-guidance
implementation: false
---

# Preserving snap when smoothing noisy motion

Blender provides several curve smoothing methods, and its manual describes possible shape changes and ripple tradeoffs. [Official smoothing guidance](https://docs.blender.org/manual/en/5.0/editors/graph_editor/fcurves/editing.html).

SMASH already has owner feedback that heavy smoothing can dull fast strikes. Separate unwanted jitter from deliberate high acceleration. Mark the essential extrema and contact timings before filtering: the first visible intent, strongest extension, direction reversal and settled recovery. Those points explain the action. Removing every abrupt change can make the clip mathematically smooth while destroying its punch.

Inspect the noisy channel in context. A jittering wrist may originate in a moving shoulder or unstable constraint, so smoothing the wrist alone can conceal the cause while breaking a prop grip. Prefer repairing the responsible control or a narrow troublesome interval. Keep a clean baseline and avoid repeated filtering whose cumulative effect is difficult to explain.

The failure case is a strike that retains its duration but spends more time easing toward contact, leaving less time for the readable recovery. A different failure is ringing after a sharp turn, making the head wobble even though the original motion had only one reversal. For future validation, compare source and candidate at normal speed with sound and VFX disabled. Then inspect the marked extrema and contact trajectories. Ask whether the candidate removes distraction while preserving the intended acceleration. A successful result is a demonstrable local repair, not a blanket claim that a smoother curve is better animation.

Related: [Discipline index](INDEX.md) · [Blend windows that preserve contact poses](Blend%20windows%20that%20preserve%20contact%20poses.md) · [Reducing animation keys by contact error](Reducing%20animation%20keys%20by%20contact%20error.md) · [Comparing world arcs with camera-space arcs](Comparing%20world%20arcs%20with%20camera-space%20arcs.md)

## Sources and evidence scope

- [Blender Manual 5.0 - Editing F-Curves](https://docs.blender.org/manual/en/5.0/editors/graph_editor/fcurves/editing.html)
