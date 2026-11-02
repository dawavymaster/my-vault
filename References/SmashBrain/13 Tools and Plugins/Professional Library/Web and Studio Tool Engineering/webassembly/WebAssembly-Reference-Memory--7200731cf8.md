---
title: MDN — WebAssembly memory instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d2bf3d9c0fb138875cb94beed853a71d75d0a7b14480b38fc51af1a61ad90d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — WebAssembly memory instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [WebAssembly.Memory](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) · [copy: Wasm memory instruction](WebAssembly-Reference-Memory-copy--3a87d6d3d5.md) · [fill: Wasm memory instruction](WebAssembly-Reference-Memory-fill--e588150309.md) · [grow: Wasm memory instruction](WebAssembly-Reference-Memory-grow--0232c30fff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly memory instructions.

- [`copy`](WebAssembly-Reference-Memory-copy--3a87d6d3d5.md)
  - : Copies data from one [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) region to another.
- [`fill`](WebAssembly-Reference-Memory-fill--e588150309.md)
  - : Sets all values in a region to a specific byte.
- [`grow`](WebAssembly-Reference-Memory-grow--0232c30fff.md)
  - : Increases the size of the memory instance.
- [`init`](WebAssembly-Reference-Memory-init--acf10a5ded.md)
  - : Copies the bytes from a passive [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definition into a [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md).
- [`load`](WebAssembly-Reference-Memory-load--1c552a078c.md)
  - : Loads a number from memory.
- [`size`](WebAssembly-Reference-Memory-size--778a13fffd.md)
  - : Gets the size of the memory instance.
- [`store`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/store)
  - : Stores a number in memory.

## See also

- [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) definition
- [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) JavaScript API
