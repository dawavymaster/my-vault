---
title: "Animation Graph state machines for combo flow"
tags: [research, animation, roblox, animation-graphs, combo, track-h, claude-campaign]
date: 2026-10-25
---

# Animation Graph state machines for combo flow

**Purpose:** summarise what the 2026-10-08 State Machine beta means for M1 strings specifically. [C18](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/18%20Roblox%20native%20animation%20stack%202025-2026%20-%20Clip%20Editor%20Curve%20Editor%20Graphs.md) covers it as a tool; this note covers combo design.

## Mechanism (Roblox announcement, own words)

- Animation Graphs left beta in July 2026. On 2026-10-08 Roblox added **State Machine** and **Expression** nodes as a Studio beta (File → Beta Features → Animation Graphs State Machines).
- Roblox's own example is a sword combo: Swing 1 → Swing 2 is allowed, Idle → Swing 2 is not unless wired. Before this, a Priority Select node checked all conditions every frame, so a Swing1 → Swing2 condition could fire while still in Idle; developers had to track combo state in Luau.
- Each transition has a condition written as a Luau expression over graph parameters (e.g. `Speed > 5`), or Wait For = Finished. Each has a blend **Length** and **Curve**. An `(Any)` state transitions from everywhere (e.g. holster mid-combo). Higher **Priority** wins when two transitions are valid on the same frame.
- Scripts still set parameters with `AnimationTrack:SetParameter`.
- Since July: a **One Shot** node (play a pose over a base pose, then reset; use Trigger parameters), `When = BeforeFinished` on sequences, and lower bandwidth under Server Authority.

## What it would mean for SMASH M1 strings

| SMASH rule | Graph equivalent |
|---|---|
| Hit n+1 only from hit n inside a cancel window | Transition Swing n → n+1 with condition `Attack and Window` |
| Post-string pause 1.1 s (owner 2026-10-25) | State "Recovery" with Wait For = Finished on a 1.1 s clip, no transition to Swing 1 until done |
| Hit reaction interrupts anything | `(Any)` → Hit, highest priority |
| Grab (X/C/V) from neutral only | Transition Idle/Move → Grab only |

## Recommendation

Evaluate only in a disposable place. Do not migrate SMASH combat. The owner has approved current combat timing and locomotion; graphs change which system owns transitions (and the beta is moving). Graph blend Lengths would also need the same fade discipline as [Play/Stop](14%20Play%20Stop%20AdjustWeight%20AdjustSpeed%20exact%20behaviour.md): strike transitions ≈0.03-0.05 s, reactions 0.

## Failure checklist

- [ ] Beta feature adopted in the live game.
- [ ] Combo legality duplicated in both Luau and graph (two owners).
- [ ] Default blend lengths left on strike transitions.
- [ ] (Any) transition stealing a protected grab or G state.

## Sources and what was read

- Roblox announcement: "[Studio Beta] Introducing State Machines and Luau Expressions for Animation Graphs", https://devforum.roblox.com/t/4921939. First post read.
- Roblox reference, AnimationTrack (SetParameter, GetParameterDefaults): https://create.roblox.com/docs/reference/engine/classes/AnimationTrack. Read.

## Evidence limits

No graph was built. Replies after the first post were skimmed only.

## Next exercise

Build a 3-swing test graph in a disposable place and measure the transition delay from input to Swing 2's first frame.

Related: [Track H index](INDEX.md) · [M1 string rules](29%20M1%20string%20community%20rules.md) · [A25 combo strings](../R6%20Combat%20Animation/25%20Combo%20strings%20and%20repetition%20control.md) · [Four-hit string recipe](R3%20Recipe%20-%20four-hit%20string%20with%20return%20to%20stance.md)
