---
title: MDN — WebAssembly
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e740e39ae2473cb7e49ce7f521e62fadedebd6d611911afdcde3ea44f3a48cd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — WebAssembly

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly guides](WebAssembly-Guides--797b682e2e.md) · [WebAssembly reference](WebAssembly-Reference--aa31eda1be.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [WebAssembly](WebAssembly-Reference-JavaScript_interface--da4b257cf5.md) · [WebAssembly value types](WebAssembly-Reference-Value_types--6997daaadf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly (Wasm) is a low-level assembly-like language that brings near-native performance to the web. It serves as a compilation target for languages like C/C++, C#, and Rust, allowing high-performance code to run directly in the browser.

WebAssembly is designed to complement and run alongside JavaScript. Using the WebAssembly JavaScript APIs, you can load WebAssembly modules into a JavaScript app and share functionality between the two. This allows you to take advantage of WebAssembly's performance and power and JavaScript's expressiveness and flexibility in the same app — without having to write low-level WebAssembly code yourself.

## Guides

The [WebAssembly guides](WebAssembly-Guides--797b682e2e.md) cover topics such as high-level concepts, compiling from different languages, the textual representation of the Wasm binary format, and how to run WebAssembly.

## API reference

The [WebAssembly reference](WebAssembly-Reference--aa31eda1be.md) is split into the following sections:

- [WebAssembly JavaScript API](WebAssembly-Reference-JavaScript_interface--da4b257cf5.md)
  - : The WebAssembly JavaScript object acts as the namespace for all WebAssembly-related functionality.
- [WebAssembly value types](WebAssembly-Reference-Value_types--6997daaadf.md)
  - : The different WebAssembly value types.
- [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md)
  - : The top-level definitions available in Wasm for defining module features such as tables, types, memories, functions, etc.
- [WebAssembly instructions](WebAssembly-Reference--aa31eda1be.md)
  - : The instructions available in Wasm for handling logic.

## Examples

Our reference documentation has several live examples to demonstrate how the different features work. You can find additional examples in our [webassembly-examples](https://github.com/mdn/webassembly-examples/) repo.

## See also

- [webassembly.org](https://webassembly.org/)
- [WebAssembly browser feature support status](https://webassembly.org/features/?categories=browsers) on webassembly.org (2026)
- [W3C WebAssembly Community Group](https://www.w3.org/community/webassembly/)
