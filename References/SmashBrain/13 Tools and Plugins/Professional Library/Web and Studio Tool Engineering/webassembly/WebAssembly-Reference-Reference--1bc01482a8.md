---
title: MDN — WebAssembly reference instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91c6fd0860850d53bc807141b2e7e1cd74853e2dd3ce10125a2c6fd8f6a5efd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — WebAssembly reference instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [as_non_null: Wasm reference instruction](WebAssembly-Reference-Reference-as_non_null--e516460abc.md) · [cast: Wasm reference instruction](WebAssembly-Reference-Reference-cast--8368abd2d0.md) · [eq: Wasm reference instruction](WebAssembly-Reference-Reference-eq--d9d41d71c4.md) · [func: Wasm reference instruction](WebAssembly-Reference-Reference-func--560d54be91.md) · [is_null: Wasm reference instruction](WebAssembly-Reference-Reference-is_null--3b75461462.md) · [null: Wasm reference instruction](WebAssembly-Reference-Reference-null--569194abb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

This set of pages details the reference instructions available in Wasm to create, test and convert references. References are opaque handles to functions, host (for example JavaScript) values, or garbage-collected objects. Common reference types include [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) and [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md).

- [`ref.as_non_null`](WebAssembly-Reference-Reference-as_non_null--e516460abc.md)
  - : Converts a nullable reference into a non-nullable one, trapping if the reference is null.
- [`ref.cast`](WebAssembly-Reference-Reference-cast--8368abd2d0.md)
  - : Casts a reference to a given reference type, trapping if the cast fails.
- [`ref.eq`](WebAssembly-Reference-Reference-eq--d9d41d71c4.md)
  - : Checks whether two references are equal.
- [`ref.func`](WebAssembly-Reference-Reference-func--560d54be91.md)
  - : Creates a reference to a given function.
- [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md)
  - : Checks whether a reference is null.
- [`ref.null`](WebAssembly-Reference-Reference-null--569194abb3.md)
  - : Creates a null reference of a given heap type.
- [`ref.test`](WebAssembly-Reference-Reference-test--f6e172824f.md)
  - : Checks whether a reference matches a given reference type.
