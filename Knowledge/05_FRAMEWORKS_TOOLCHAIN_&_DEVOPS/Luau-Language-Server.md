---
title: "Luau Language Server"
created: "2026-11-03"
type: reference
status: reference
tags:
  - roblox
  - toolchain
  - toolchain
  - editor
---

# Luau Language Server

## TL;DR
- Language server (JohnnyMorganz/luau-lsp): types, autocomplete, diagnostics outside Studio.
- Needs a [[External Tooling - Rojo Wally Selene StyLua|Rojo]] sourcemap (`sourcemap.json`) to resolve `script.Parent` paths.
- Uses Roblox API definitions + optional `globalTypes.d.luau`.

## Detailed Spec & Code
Luau-Language-Server gives VS Code / Neovim the same checking Studio does, under [[Strict Type Checking|Strict Mode]]. Keep the sourcemap fresh (`rojo sourcemap --watch`) or requires turn into `any`.

Package types from [[External Tooling - Rojo Wally Selene StyLua|Wally]] need `wally-package-types`. Formatting delegates to [[External Tooling - Rojo Wally Selene StyLua|StyLua]], linting to [[External Tooling - Rojo Wally Selene StyLua|Selene]]. Language features it exposes track [[Luau-RFCs]]. It also runs headless (`luau-lsp analyze`) in [[Continuous Integration|GitHub Actions CI]].

## Related
- Hub: [[MOC-Toolchain-DevOps]]
- [[External Tooling - Rojo Wally Selene StyLua|Rojo]]
- [[Strict Type Checking|Strict Mode]]
- [[Luau-RFCs]]
- [[Continuous Integration|GitHub Actions CI]]
- [[Luau Type System and Strict Mode|Luau Type System]]
- [[Advanced Types - Generics and Type Functions|Generic Functions]]
- [[Community-Modules]]
- [[Luau Performance and Native Codegen|Native Code Gen]]
- [[Engine-Quirks]]
- [[UI-Labs]]
