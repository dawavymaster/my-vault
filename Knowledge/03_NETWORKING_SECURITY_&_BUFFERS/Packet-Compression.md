---
title: "Packet Compression"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - networking
  - serialization
  - bandwidth
---

# Packet Compression

## TL;DR
- Quantize: floats → i16/u16 with known range; angles → u8/u16.
- Delta-encode: send only changed fields with a bitmask header.
- Batch: one remote fire per frame (or per tick) instead of many.

## Detailed Spec & Code
Bandwidth per player is finite. Remote spam causes queueing and "ping" spikes. A typical pipeline: gather state → bitmask of changed fields ([[Bitwise-Operators]]) → quantized writes into a [[Buffers and Binary Data|Buffer Library]] buffer → one [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]] fire per tick (or [[References/LihFolk/57 API and Concept Atlas/UnreliableRemoteEvent|UnreliableRemoteEvent]]-style for cosmetic data).

Throttle intake with [[Rate Limiting and Abuse Prevention|Rate Limiting]] and verify decoded values with [[Server Authority and Validation|Server Authoritative Validation]]. For world-scale data, [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]] replication may beat a custom protocol. Compression maths is a good [[Luau Performance and Native Codegen|Native Code Gen]] target. Ready-made libraries are listed in [[Community-Modules]].

## Related
- Hub: [[MOC-Networking-Security]]
- [[Buffers and Binary Data|Buffer Library]]
- [[Bitwise-Operators]]
- [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]]
- [[Rate Limiting and Abuse Prevention|Rate Limiting]]
- [[Server Authority and Validation|Server Authoritative Validation]]
- [[References/LihFolk/03 Architecture and Networking/Instance Streaming|StreamingEnabled]]
- [[Luau Performance and Native Codegen|Native Code Gen]]
- [[Community-Modules]]
- [[Replication Rules|Replication Model]]
