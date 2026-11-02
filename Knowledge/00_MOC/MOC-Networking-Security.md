---
title: "MOC: Networking, Security & Buffers"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - networking
---

# MOC: Networking, Security & Buffers

## TL;DR
- Domain hub: 8 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 2 are new gap notes in `Knowledge/03_NETWORKING_SECURITY_&_BUFFERS`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]]: RemoteEvent: one-way, fire-and-forget. RemoteFunction: request/response, yields.
- [[Buffers and Binary Data|Buffer Library]]: `buffer.create(n)`, `buffer.writeu8/i16/u32/f32/f64(b, offset, v)`, matching `read*`, `writestring`, `buffer.len`.
- [[Bitwise-Operators]] *(new)*: Luau uses the `bit32` library (no `&|<<` operators): `band`, `bor`, `bxor`, `lshift`, `rshift`, `extract`, `replace`, `btest`.
- [[Packet-Compression]] *(new)*: Quantize: floats → i16/u16 with known range; angles → u8/u16.
- [[Server Authority and Validation|Server Authoritative Validation]]: Rule: the client sends intent, the server decides outcome.
- [[Rate Limiting and Abuse Prevention|Rate Limiting]]: Token bucket per player per remote: refill r/s, burst b; drop (don't error) when empty.
- [[Exploits and Anti-Cheat|Anti Cheat Patterns]]: Server-side heuristics > client anti-cheat (client code is fully readable/modifiable).
- [[References/LihFolk/57 API and Concept Atlas/UnreliableRemoteEvent|UnreliableRemoteEvent]]: Unordered and may drop packets; ~900-byte payload limit.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-UI-UX]]
- [[MOC-Toolchain-DevOps]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
