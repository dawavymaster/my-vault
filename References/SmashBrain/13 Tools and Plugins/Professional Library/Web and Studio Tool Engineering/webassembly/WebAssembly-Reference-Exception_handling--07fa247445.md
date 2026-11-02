---
title: MDN — WebAssembly exception handling instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b555b75c42492e314d0abacc3ba707e6d21abf9939a987ae201546d5a7413cd8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — WebAssembly exception handling instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [throw_ref: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) · [catch_all: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly exception handling instructions.

## Throw

- [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md)
  - : Throws an exception of a specified type, as defined by a [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition.
- [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md)
  - : Rethrows a previously-thrown exception represented by an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value.

## Try

- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md)
  - : Enables you to test a block of code to see whether it throws an exception, handling the exception with a [catch clause](#catch_clauses) if so.

### Catch clauses

- [`catch`](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md)
  - : Catches exceptions matching a specified error `tag`, pushing the exception payload to the stack.
- [`catch_all`](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md)
  - : Catches any exception and pushes nothing to the stack.
- [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md)
  - : Catches exceptions matching a specified error `tag`, pushing the exception payload and an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value representing the exception to the stack.
- [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md)
  - : Catches any exception and pushes an `exnref` value representing the exception to the stack.

## See also

- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
- [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) JavaScript interface
- [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md) JavaScript interface
