---
title: MDN — WebAssembly table instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eb83f7c0180c9421651a4cb9f9f1ede489b7d371de9f93e35502b6abca02580b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 186
---

# MDN — WebAssembly table instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly.Table](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md) · [copy: Wasm table instruction](WebAssembly-Reference-Table-copy--0dbc1cef9c.md) · [fill: Wasm table instruction](WebAssembly-Reference-Table-fill--661b2af2a9.md) · [get: Wasm table instruction](WebAssembly-Reference-Table-get--2bb2616361.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This set of pages details the table instructions available in Wasm to create and manipulate [tables](WebAssembly-Reference-Definitions-table--1c6ef75b29.md).

> [!NOTE]
> Equivalent functionality is available to JavaScript via the [`WebAssembly.Table`](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md) API.

- [`table.copy`](WebAssembly-Reference-Table-copy--0dbc1cef9c.md)
  - : Copies references from one [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) location to another.
- [`table.fill`](WebAssembly-Reference-Table-fill--661b2af2a9.md)
  - : Sets a range of table elements to the same value.
- [`table.get`](WebAssembly-Reference-Table-get--2bb2616361.md)
  - : Retrieves the reference stored at a particular table index.
- [`table.grow`](WebAssembly-Reference-Table-grow--0534531caf.md)
  - : Increases the size of the table by a specified number of elements.
- [`table.init`](WebAssembly-Reference-Table-init--91bc5c1474.md)
  - : Manually copies the references from a passive [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) definition into a `table`.
- [`table.set`](WebAssembly-Reference-Table-set--6248ccb1bb.md)
  - : Changes the value stored in a particular table element.
- [`table.size`](WebAssembly-Reference-Table-size--b7a09cddcc.md)
  - : Returns the current size of the table.
