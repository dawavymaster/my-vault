---
title: MDN — WebAssembly definitions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 277612a6dd5a17e2414baa523df9ae668493a713a6db2e7ad873a57471f70e74
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — WebAssembly definitions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [import: Wasm definition](WebAssembly-Reference-Definitions-import--17dd10c6b4.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`
- spec-urls: `https://webassembly.github.io/spec/core/syntax/modules.html`

## Reference text

This set of pages details the top-level module definition features available in Wasm for defining items such as tables, types, memories, functions, etc.

## Types

- [`func`](WebAssembly-Reference-Definitions-types-func--db96a1d063.md)
  - : A function signature, which defines a function's identifier, parameter types, body, and result types.

## Definitions

- [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md)
  - : Defines a segment of bytes that can be copied into linear memory.
- [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md)
  - : Declares a series of references that can be copied into a Wasm `table`.
- [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md)
  - : Creates a new global.
- [`import`](WebAssembly-Reference-Definitions-import--17dd10c6b4.md)
  - : Declares one or more **imports**. Each references a value imported from the host (such as a function or memory) and makes it available for use in the Wasm module.
- [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md)
  - : Declares a block of linear memory in units of 64KB pages.
- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md)
  - : Creates a new table.
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md)
  - : Declares an exception type that can be thrown in the module.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions)
