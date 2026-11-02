---
title: "Bitwise Operators"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - networking
  - bit32
  - serialization
---

# Bitwise Operators

## TL;DR
- Luau uses the `bit32` library (no `&|<<` operators): `band`, `bor`, `bxor`, `lshift`, `rshift`, `extract`, `replace`, `btest`.
- Operates on unsigned 32-bit integers.
- Use for flag sets, packed IDs, and checksum/hash mixing.

## Detailed Spec & Code
`bit32.extract(n, field, width)` and `bit32.replace(n, v, field, width)` are the cleanest way to read/write packed fields. Eight booleans fit one u8 written with the [[Buffers and Binary Data|Buffer Library]].

~~~lua
--!strict
local flags = 0
flags = bit32.replace(flags, 1, 0, 1)   -- isSprinting
flags = bit32.replace(flags, 3, 1, 2)   -- stance (0-3)
~~~

Used in [[Packet-Compression]], procedural seeds/hashes ([[Procedural World Generation|Procedural Generation]]), and compact save formats ([[DataStore Fundamentals|DataStoreService]]). Hot bit math benefits from [[Luau Performance and Native Codegen|Native Code Gen]].

## Related
- Hub: [[MOC-Networking-Security]]
- [[Buffers and Binary Data|Buffer Library]]
- [[Packet-Compression]]
- [[Procedural World Generation|Procedural Generation]]
- [[DataStore Fundamentals|DataStoreService]]
- [[Luau Performance and Native Codegen|Native Code Gen]]
- [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]]
- [[Exploits and Anti-Cheat|Anti Cheat Patterns]]
- [[Luau Type System and Strict Mode|Luau Type System]]
