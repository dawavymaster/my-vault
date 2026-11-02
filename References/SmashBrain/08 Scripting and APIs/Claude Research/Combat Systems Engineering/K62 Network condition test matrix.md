---
title: K62 Network condition test matrix
tags: [research, combat, testing, networking, qa]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K62 Network condition test matrix

**Purpose:** a fixed set of network conditions and combat scenarios to run before accepting any combat change, so "it felt fine in Studio" is replaced by comparable evidence.

## Mechanism

Studio's Network Simulator adds latency, jitter and packet loss to playtest connections, separately for inbound (server to client) and outbound (client to server). Ping is round trip, so both directions add up. Values add to the real connection, which matters in Team Test. Documented presets (latency / jitter / loss):

| Preset | Inbound | Outbound |
|---|---|---|
| Ideal Fiber | 8 ms / 0 / 0% | 8 ms / 0 / 0% |
| Wired Broadband | 25 / 3 / 0% | 25 / 3 / 0% |
| Home Wi-Fi | 30 / 12 / 0.2% | 30 / 15 / 0.3% |
| Standard Mobile (4G/LTE) | 45 / 20 / 0.4% | 55 / 30 / 0.5% |
| Bad Connection (3G) | 150 / 70 / 0.5% | 180 / 90 / 0.5% |

Roblox's own workflow suggestion: test on a good connection, then representative (Wi-Fi, 4G), then 3G as a resilience test, then change only one direction to isolate the cause, and repeat the same runs after a fix. The tool is beta and must be enabled under Beta Features (New Device Simulator).

## Matrix for Smash combat

| Scenario | Measure | Pass idea |
|---|---|---|
| S1 4-hit M1 string on a strafing player | hits landed / attempted; phantom swings | 4G: at least 90% of strings complete; zero phantom impacts |
| S2 Parry a scripted M1 at perfect timing | parry rate | Wired near 100%; record 4G/3G for the owner's fairness decision |
| S3 Dash through an incoming M1 | dodge disputes | consistent with the policy in [K25](K25%20Favor-the-attacker%20policy%20table.md) |
| S4 Grab a sprinting player | snap/rubber-band on victim screen; freeze <= 0.35 s | no wall pass-through; control returns by 0.35 s server time |
| S5 Finisher push and G launch | distance spread; visual stutter | distance within 15%; no teleport on bystander view |
| S6 Spam test: 500 intents/s from one client | Block release honored; server Heartbeat stable | release always processed |
| S7 Projectile at strafing target | hit rate | similar across Wired and 4G within tolerance |

Record for each: preset, both clients' and server view captures, the server log, and the result in the vault.

## Application

Use the matrix as acceptance evidence in the handoff for any combat change, alongside the visual acceptance workflow for animation and VFX. Keep a baseline run of the current live behavior first so changes are compared, not judged in isolation.

## Failure checklist
- Testing only Ideal Fiber.
- Changing two variables at once (preset and code).
- Forgetting that Team Test already adds real latency.
- Pass thresholds invented after seeing results.

## Sources
- [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) (read: directions, controls, presets, workflow).
- [Studio testing modes: network simulation, multi-client](https://create.roblox.com/docs/studio/testing-modes) (read).

## Evidence limits
Pass thresholds are proposals. The beta tool's availability in the owner's Studio was not checked.

## Next exercise
Run S1 only, at Wired and 4G, on the current live M1 in a copy of the place, and save the numbers as the baseline.

Related: [K Combat Systems Engineering](INDEX.md) · [K19 Latency budget for an M1](K19%20Latency%20budget%20for%20an%20M1.md) · [K61 Automated combat harness in Studio](K61%20Automated%20combat%20harness%20in%20Studio.md) · [A latency laboratory for combat disagreements](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/A%20latency%20laboratory%20for%20combat%20disagreements.md)
