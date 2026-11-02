---
title: "Community Modules"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - community
  - community
  - libraries
---

# Community Modules

## TL;DR
- Data: [[Session Locking and Profile Libraries|ProfileStore]]. UI: [[Declarative UI - React-Lua and Fusion|Fusion]], [[Declarative UI - React-Lua and Fusion|React Lua]]. Cleanup: Trove, Janitor.
- Networking: buffer-based libs (e.g. ByteNet, Blink, Zap codegen) over [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]].
- Install via [[External Tooling - Rojo Wally Selene StyLua|Wally]]; vet maintenance status + license before adopting.

## Detailed Spec & Code
Prefer small, maintained, typed libraries. Check last release, issue activity and [[Strict Type Checking|Strict Mode]] compatibility. Archived frameworks like [[Frameworks - Knit Matter and Others|Knit]] still work but get no fixes.

Networking libraries automate [[Buffers and Binary Data|Buffer Library]] + [[Packet-Compression]] schemas. Cleanup libraries implement [[Events Signals and Connections|Connection Cleanup]]. Discovery happens on [[DevForum]] (Community Resources) and GitHub. Review any module's remote surface with [[Server Authority and Validation|Server Authoritative Validation]] before shipping.

## Related
- Hub: [[MOC-Community-Resources]]
- [[Session Locking and Profile Libraries|ProfileStore]]
- [[Declarative UI - React-Lua and Fusion|Fusion]]
- [[RemoteEvents RemoteFunctions and Unreliable Remotes|RemoteEvents and RemoteFunctions]]
- [[External Tooling - Rojo Wally Selene StyLua|Wally]]
- [[Strict Type Checking|Strict Mode]]
- [[Frameworks - Knit Matter and Others|Knit]]
- [[Buffers and Binary Data|Buffer Library]]
- [[Packet-Compression]]
- [[Events Signals and Connections|Connection Cleanup]]
- [[DevForum]]
- [[Server Authority and Validation|Server Authoritative Validation]]
