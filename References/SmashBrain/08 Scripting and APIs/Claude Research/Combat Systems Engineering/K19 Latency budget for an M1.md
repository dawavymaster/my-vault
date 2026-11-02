---
title: K19 Latency budget for an M1
tags: [research, combat, networking, latency, frame-data]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K19 Latency budget for an M1

**Purpose:** a worked timeline of what each player sees during one M1 at realistic pings, to judge whether a 0.3 s hitstun and a short active window survive the network.

## Mechanism

Delays that stack in a server-authoritative Roblox fight:
- **Input to send:** the client reads input on its next frame (up to one frame, about 16.7 ms at 60 FPS).
- **Client to server:** half the round-trip time (RTT/2) plus jitter. Reliable remotes are ordered, so a lost packet delays every later message.
- **Server processing:** the request waits for the next server step (up to one server frame).
- **Server to clients:** another RTT/2 for the result, plus each client's buffering of replicated movement (remote characters are drawn slightly in the past).
- **Render:** up to one client frame.

VALORANT's analysis is a useful model: they count fractional frames of buffering on both server and client and find even 10 ms matters to skilled players. Studio's Network Simulator presets give realistic one-way values: Wired Broadband 25 ms, Home Wi-Fi 30 ms (jitter 12 to 15), 4G 45 to 55 ms (jitter 20 to 30), Bad 3G 150 to 180 ms (jitter 70 to 90).

## Worked example (Home Wi-Fi both players, about 60 ms RTT each, 60 FPS)

| t (ms) | Attacker | Server | Victim |
|---|---|---|---|
| 0 | Presses M1; predicted wind-up starts immediately | | |
| ~35 | | Receives intent, starts the move timeline | |
| ~35 + 75 = 110 | | Contact window opens (export delay 0.075 s), hit confirmed | |
| ~140 | Receives "Hit": impact VFX, damage number | | ~140: sees attacker's wind-up (replicated) and own stun at about the same time |
| ~110 + 300 = 410 | | Hitstun ends | ~440: control returns locally |

Lessons:
- The victim sees the wind-up only about 30 ms before the hit lands. At 4G or 3G the victim often sees the hit **before** the wind-up. Readability of M1 startup cannot rely on reaction; that is fine for M1s but matters for parries ([K41](K41%20Block%20and%20parry%20resolution%20order.md)).
- A 0.3 s hitstun leaves the attacker about 300 minus RTT ms of real time to land the next hit on their own screen. At 3G (about 330 ms RTT) the next confirmation arrives after the victim is free, so strings can break at high ping unless the next M1 intent is buffered and sent early ([K38](K38%20Input%20buffering%20for%20M1%20strings.md)).
- Parry windows (export 0.18 s) shorter than the victim's RTT are effectively prediction-only for high-ping defenders.

## Application to Smash Universe

Use this table as an acceptance gate: before changing hitstun, active windows or the parry window, recompute it at Wired, Wi-Fi, 4G and 3G and test the string in the Network Simulator ([K62](K62%20Network%20condition%20test%20matrix.md)).

## Failure checklist
- Tuning combo timing only in Studio solo tests with zero latency.
- Assuming the victim sees what the attacker sees.
- Parry window shorter than typical RTT with no client-side buffering of the parry intent.

## Sources
- [Riot: Peeking into VALORANT's netcode](https://www.riotgames.com/en/news/peeking-valorants-netcode): buffering model and numbers (read).
- [Network Simulator](https://create.roblox.com/docs/studio/network-simulator): presets (read).
- [Remote events guide](https://create.roblox.com/docs/scripting/events/remote): ordering and delivery (read).
- Local export timings (0.075 s contact delay, 0.18 s parry window).

## Evidence limits
The timeline is arithmetic, not a measurement. Roblox's character replication buffering was not measured.

## Next exercise
Log server time at intent receipt and at hit confirm, and client time at impact display, for 50 M1s under each preset.

Related: [K Combat Systems Engineering](INDEX.md) · [K24 What remote viewers see](K24%20What%20remote%20viewers%20see.md) · [K22 Server rewind for melee](K22%20Server%20rewind%20for%20melee.md) · [A latency laboratory for combat disagreements](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/A%20latency%20laboratory%20for%20combat%20disagreements.md)
