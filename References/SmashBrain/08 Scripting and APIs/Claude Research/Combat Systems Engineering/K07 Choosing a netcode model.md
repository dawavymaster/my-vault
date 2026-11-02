---
title: K07 Choosing a netcode model
tags: [research, combat, networking, rollback, decision]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K07 Choosing a netcode model

**Purpose:** compare the four netcode families used by action games and state which one fits a 16-player Roblox R6 brawler, so nobody proposes GGPO-style rollback for the arena again without knowing the cost.

## Mechanism

| Model | How it works | Needs | Fit for Smash arena |
|---|---|---|---|
| Delay-based lockstep | Every machine waits for all inputs of a frame before simulating it. Input feels late by the network delay. | Determinism | Poor: variable "underwater" delay, one slow player stalls all. |
| Rollback (GGPO) | Simulate with predicted remote inputs (usually "same as last"), and when real inputs arrive, reload a saved state and re-run. Optional fixed input delay shortens rollbacks. | Full determinism, saveable game state, cheap frames (resimulating many frames inside one render frame) | Poor: Roblox physics and humanoids are not deterministic across machines, and 16 players means constant mispredictions. Good for a 1v1 side-view duel built on pure math. |
| Snapshot interpolation | Server simulates; clients predict only their own character and show everyone else slightly in the past between received snapshots; server rewinds for hits. | Authoritative server; lag compensation | Roblox's default replication is close to this. Weak for melee contact between two moving players (a stomp lands where the target was). |
| Engine server authority (Roblox beta) | Server is authoritative; clients predict and roll back using the engine. | All logic in BindToSimulation, six workspace settings | Promising later ([K03](K03%20Roblox%20server%20authority%20beta.md)); not now. |

Practical numbers from sources: SnapNet treats prediction beyond roughly 100 to 150 ms as unplayable and converts the first part of latency into input delay; VALORANT runs movement on a fixed 128 Hz step and caps rewind so high-ping shooters cannot kill players already behind cover; GGPO's guide says to choose the largest frame delay that does not spoil the feel because longer rollbacks show more glitches.

## Recommendation for Smash Universe

Keep the **authoritative server with client-predicted presentation** that the code already has ([K20](K20%20Predicted%20presentation%20with%20authoritative%20hits.md)), add a **bounded, ping-aware rewind** for melee and fast projectiles ([K22](K22%20Server%20rewind%20for%20melee.md)), and design moves to tolerate latency (startup that reads, short active windows checked over several frames, effects that land on confirmation).

The side-view duel (`DuelMoves170`) is the one place where rollback ideas fit: it is a 2D, two-player, server-run move engine. Even there, Roblox clients cannot run peer-to-peer, so the realistic upgrade is server authority plus prediction of the local fighter only.

## Failure checklist
- Proposing deterministic rollback while using Humanoid physics.
- Adding input delay to the arena to "sync" players (punishes everyone for the worst ping).
- Judging a model by the attacker's view only; defenders pay for every rewind.

## Sources
- [SnapNet: Netcode architectures part 2, rollback](https://snapnet.dev/blog/netcode-architectures-part-2-rollback/) and [part 3, snapshot interpolation](https://snapnet.dev/blog/netcode-architectures-part-3-snapshot-interpolation/): read both.
- [GGPO developer guide](https://github.com/pond3r/ggpo/blob/master/doc/DeveloperGuide.md): read state/input model, frame delay tuning, determinism warnings, SyncTest.
- [Riot: Peeking into VALORANT's netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode): read the first 100k characters (tick rate, buffering, peeker's advantage, rewind cap).
- [Infil glossary](https://glossary.infil.net/): definitions of delay-based and rollback netcode.

## Evidence limits
No model was prototyped on Roblox. The VALORANT and SnapNet numbers come from other engines.

## Next exercise
Write a one-page duel-mode spike plan: local-fighter prediction for `DuelMoves170`, with acceptance numbers measured in the Network Simulator.

Related: [K Combat Systems Engineering](INDEX.md) · [K26 Rollback ideas that transfer to Roblox](K26%20Rollback%20ideas%20that%20transfer%20to%20Roblox.md) · [K24 What remote viewers see](K24%20What%20remote%20viewers%20see.md) · [Duels](../../../07%20Game%20Design%20and%20Combat/SMASH%20Systems/Duels.md)
