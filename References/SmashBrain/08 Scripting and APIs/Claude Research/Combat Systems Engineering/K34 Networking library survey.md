---
title: K34 Networking library survey
tags: [research, combat, networking, libraries, tools]
date: 2026-10-25
status: researched-guidance
implementation: false
---

# K34 Networking library survey

**Purpose:** what the popular Roblox networking libraries offer and whether Smash Universe needs one.

## Survey (from each README)

| Library | Approach | Security claims | Status |
|---|---|---|---|
| ByteNet (ffrostfall) | Serializes Luau values into buffers with a custom serializer; handles type validation and packet structure | Validation built in | Recommended by its author over BridgeNet2 |
| BridgeNet2 (ffrostfall) | Wraps RemoteEvents, single table argument, trims about 7 bytes of header per call | n/a | Author now points users to ByteNet |
| Zap (red-blox) | IDL compiler generating buffer-packing code | Validates all received data; buffers make traffic harder to read | "Early pre-release", API may change |
| Blink (1Axen) | IDL compiler for buffer networking; benchmarks provided | Validates client data before game code; compression hinders snooping | Released versions on GitHub |
| Red (red-blox) | One remote with identifiers, packed events, claims up to 75% less bandwidth | Obfuscation of traffic | Older project |

Roblox's own `buffer` library is a fixed-size mutable byte block for compact binary data; a buffer passed through remotes arrives as a copy, and unreliable remotes encode buffers compactly.

## Mechanism (why they exist)

Generic remote encoding spends bytes on type tags and names. Games that send many updates per second per player (shooters, large crowds, vehicles) save real bandwidth by packing fixed layouts. IDL tools also generate validation, which is a genuine safety gain.

## Application to Smash Universe

Not now:
- Combat intents are a few per second per player; FX cues are small. Bandwidth is not the bottleneck found in any vault performance note.
- A library touches every remote in a 300-hero codebase the owner cannot maintain himself.
- "Obfuscation" is not security; the server still has to validate ([K30](K30%20Validating%20combat%20remote%20arguments.md)).

Revisit if measured network receive on clients during 16-player fights becomes a top cost, or for a new project started from scratch (Zap/Blink IDL style gives typed validation for free).

## Failure checklist
- Adopting a library for "security" while skipping server validation.
- Mixing raw remotes and library traffic with different ordering assumptions.
- Pinning an unreleased pre-release version.

## Sources
- READMEs read: [ByteNet](https://github.com/ffrostfall/ByteNet), [BridgeNet2](https://github.com/ffrostfall/BridgeNet2), [Zap](https://github.com/red-blox/zap), [Blink](https://github.com/1Axen/blink), [Red](https://github.com/red-blox/Red).
- [buffer library reference](https://create.roblox.com/docs/reference/engine/libraries/buffer) (read description).
- [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) (read).

## Evidence limits
No benchmarks run; README claims are the authors'.

## Next exercise
Capture network receive stats in a 4-client Studio fight (MicroProfiler / Developer Console network tab) before considering any library.

Related: [K Combat Systems Engineering](INDEX.md) · [K15 Hitbox library survey](K15%20Hitbox%20library%20survey.md) · [Bandwidth budgets based on scene consequences](../../../09%20Physics%20and%20Networking/Development%20Studies/Networking/Bandwidth%20budgets%20based%20on%20scene%20consequences.md)
