---
title: "MOC: Frameworks, Toolchain & DevOps"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - moc
  - toolchain
---

# MOC: Frameworks, Toolchain & DevOps

## TL;DR
- Domain hub: 5 topics. Most link into the existing [[000 Home|LihFolk]] reference set; 1 are new gap notes in `Knowledge/05_FRAMEWORKS_TOOLCHAIN_&_DEVOPS`.
- Each bullet gives the one-line rule; open the linked note for the full detail.
- Parent: [[Roblox-Dev-Hub]].

## Notes
- [[External Tooling - Rojo Wally Selene StyLua|Rojo]]: Syncs a filesystem project into Studio: `rojo serve` + Studio plugin; `rojo build -o place.rbxl`.
- [[Luau-Language-Server]] *(new)*: Language server (JohnnyMorganz/luau-lsp): types, autocomplete, diagnostics outside Studio.
- [[Frameworks - Knit Matter and Others|Knit]]: Service/Controller framework by sleitnick, now archived and no longer maintained.
- [[Session Locking and Profile Libraries|ProfileStore]]: loleris' successor to ProfileService: session-locked player data on DataStoreService.
- [[Continuous Integration|GitHub Actions CI]]: Pipeline: Rokit install → `wally install` → `selene` → `stylua --check` → `luau-lsp analyze` → tests → `rojo build`.

## Adjacent Hubs
- [[MOC-Luau-Core]]
- [[MOC-Engine-DataModel]]
- [[MOC-Networking-Security]]
- [[MOC-UI-UX]]
- [[MOC-Game-Systems]]
- [[MOC-Performance]]
- [[MOC-Monetization-Compliance]]
- [[MOC-Community-Resources]]
