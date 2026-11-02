---
title: "Multi-client and network testing"
tags: [research, claude-campaign, track-f, engineering, testing, networking, roblox]
date: 2026-10-25
---
# Multi-client and network testing

Related: [Track F index](INDEX.md) · [Playtest protocol](21%20Playtest%20protocol.md) · [Module architecture and state ownership](39%20Module%20architecture%20and%20state%20ownership.md) · [Testing workflow](../../../10%20Optimization%20and%20QA/Production%20Guides/Testing.md)

## Purpose

To test what a fighting game actually depends on: how a move looks and resolves for the attacker, the victim and a bystander, under latency. A solo Play session cannot show this.

## Mechanism

Roblox Studio testing modes ([docs](https://create.roblox.com/docs/studio/testing-modes)):
- **Test / Test Here / Run:** solo, with a client/server view toggle and frame stepping.
- **Server & Clients:** one server plus up to eight clients, to see how players appear to each other.
- **Team Test:** collaborators join a shared test.
- **Device and controller emulation.**
- **Network Simulator:** adds latency, jitter and packet loss.
- **`StudioTestService`:** lets plugins script multi-client tests: start a server with clients, add players mid-session, pass arguments, end tests and trigger disconnects.

The docs say one or two players usually suffice, though up to eight can be simulated.

## Application to SMASH

Standard matrix for a combat move:

| Case | Setup | Look for |
| --- | --- | --- |
| Attacker view | Client 1 casts | Animation, VFX, camera, input |
| Victim view | Client 2 is hit | Pin or knockback reads, no stuck input, control-denial rule |
| Bystander | Client 3 watches | Replicated animation and VFX in sync |
| Latency | Network sim, e.g. 150 ms plus jitter | Hit feels fair, no rubber-banding during the pin |
| Interrupts | Victim dies, attacker dies, leave mid-move | Cleanup, no orphan emitters or welds |

Record which cases ran. Most Timeline entries say "Play-tested" for a single client. Write "single-client only" when that is the truth.

## Failure checklist

- [ ] I tested only as the attacker.
- [ ] No latency test for a move with a pin or carry.
- [ ] No interrupt test (death or leave mid-move).
- [ ] I reported "tested" without naming the cases.

## Sources

- [official] Roblox Creator Docs, "Studio testing modes", https://create.roblox.com/docs/studio/testing-modes. Read via a fetched summary.
- [official] StudioTestService reference, https://create.roblox.com/docs/reference/engine/classes/StudioTestService. Read via a search summary.
- [community lead] DevForum, Studio Test Presets plugin, https://devforum.roblox.com/t/studio-test-presets-plugin-ai-instructions/4768947. Search summary only, not evaluated.

## Evidence limits

Whether the MCP tools available here can drive a Server & Clients session was not verified. One MCP tool starts a single Play client.

## Next exercise

Run the matrix for the Haymaker Charge with two clients and the network simulator at 150 ms, and record the results in the Spider-Man note.
