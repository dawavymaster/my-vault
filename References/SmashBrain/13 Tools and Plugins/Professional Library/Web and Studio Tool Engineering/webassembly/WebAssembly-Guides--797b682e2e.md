---
title: MDN — WebAssembly guides
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Guides
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e952cb15d82b1046d9d94a06604d34222f89f3b014316d9456534dd124afcd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 547
---

# MDN — WebAssembly guides

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [Compiling a new C/C++ module to WebAssembly](WebAssembly-Guides-C_to_Wasm--75115fc92d.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Compiling an existing C module to WebAssembly](WebAssembly-Guides-Existing_C_to_Wasm--11627f1ea6.md) · [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md) · [WebAssembly Imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `listing-page`

## Reference text

The [WebAssembly](WebAssembly--3cc64514d3.md) guides cover topics such as high-level concepts, compiling from different languages, the textual representation of the Wasm binary format, and how to run WebAssembly.

- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
  - : This article explains the concepts behind how WebAssembly works including its goals, the problems it solves, and how it runs inside the web browser's JavaScript engine.

## Compiling WebAssembly

- [Compiling a new C/C++ module to WebAssembly](WebAssembly-Guides-C_to_Wasm--75115fc92d.md)
  - : When you've written a new code module in a language like C/C++, you can compile it into WebAssembly using a tool like [Emscripten](https://emscripten.org/). Let's look at how it works.
- [Compiling an existing C module to WebAssembly](WebAssembly-Guides-Existing_C_to_Wasm--11627f1ea6.md)
  - : A core use-case for WebAssembly is to take the existing ecosystem of C libraries and allow developers to use them on the web.
- [Compiling from Rust to WebAssembly](WebAssembly-Guides-Rust_to_Wasm--052aff626e.md)
  - : This tutorial shows you how to compile a Rust project into WebAssembly and use it in an existing web app.

## WebAssembly language guide

- [Understanding WebAssembly text format](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md)
  - : To enable WebAssembly to be read and edited by humans, there is a textual representation of the Wasm binary format. This is an intermediate form designed to be displayed in text editors, browser developer tools, and other similar environments. This article explains how the text format works in terms of its raw syntax, and how it relates to the underlying bytecode it represents and the wrapper objects that represent Wasm in JavaScript.
- [Converting WebAssembly text format to binary](WebAssembly-Guides-Text_format_to_Wasm--43733417ae.md)
  - : WebAssembly has an S-expression-based textual representation, an intermediate form designed to be exposed in text editors, browser developer tools, etc. This article explains a little bit about how it works, and how to use available tools to convert text format files to the Wasm format.
- [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md)
  - : Exported WebAssembly functions are how WebAssembly functions are represented in JavaScript. This article describes what they are in a little more detail.
- [WebAssembly JavaScript builtins](WebAssembly-Guides-JavaScript_builtins--50f8f4625f.md)
  - : WebAssembly JavaScript builtins are Wasm equivalents of JavaScript operations that provide a way to use JavaScript features inside Wasm modules without having to import JavaScript glue code to provide a bridge between JavaScript and WebAssembly values and calling conventions.
- [WebAssembly Imported global string constants](WebAssembly-Guides-Imported_string_constants--061c04a52e.md)
  - : WebAssembly imported global string constants make working with JavaScript strings inside Wasm modules easier by removing the need for a lot of the boilerplate associated with traditional string imports.

## JavaScript API guide

- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
  - : This article teaches you how to use the key features of the WebAssembly JavaScript API, including loading Wasm modules and manipulating WebAssembly memories, tables, and globals.
- [Loading and running WebAssembly code](WebAssembly-Guides-Loading_and_running--42e4375a16.md)
  - : To use WebAssembly in JavaScript, you first need to pull your module into memory before compilation/instantiation. This article provides a reference for the different mechanisms that can be used to fetch WebAssembly bytecode, as well as how to compile/instantiate then run it.

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md)
