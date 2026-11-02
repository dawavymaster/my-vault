---
title: MDN — Compile
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Compile
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c53cfd243cb4ba0df7f50b4abf1bb2869530959c4ac90976077bfa3b9cf7e24
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — Compile

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Compile) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/compile/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/compile/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Compiling** is the process of transforming a computer program written in a given [language](https://developer.mozilla.org/en-US/docs/Glossary/computer%20programming) into a set of instructions in another format or language. A **compiler** is a computer program to execute that task.

Typically, a compiler transforms code written in a higher-level language such as [C++](https://en.wikipedia.org/wiki/C++), [Rust](https://en.wikipedia.org/wiki/Rust_(programming_language)), or [Java](https://en.wikipedia.org/wiki/Java_(programming_language)) into executable (runnable) code — so-called **binary code** or **machine code**. [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md), for example, is a form of executable binary code that [can be compiled from code written in C++, Rust, C#, Go, Swift, and several other languages](https://webassembly.org/getting-started/developers-guide/) and run on any web page, with good support across modern browsers.

Most compilers perform either ahead-of-time (AOT) compilation or [just-in-time (JIT)](https://developer.mozilla.org/en-US/docs/Glossary/Just%20In%20Time%20Compilation) compilation.

The GNU `gcc` compiler is one well-known example of an AOT compiler. AOT compilers are typically invoked from the command line in a shell environment (from within a terminal or console) or within an [IDE](https://developer.mozilla.org/en-US/docs/Glossary/IDE).

JIT compilers are typically not invoked directly but are instead built into software runtimes internally, for the purpose of improving performance. For example, all major browsers now use JavaScript engines that have built-in JIT compilers.

Compilers may also translate among higher-level languages — for example, from TypeScript to [JavaScript](Glossary-JavaScript--f7bd363848.md) — in which case, they are often sometimes referred to as **transpilers**.

## See also

- [Compiler](https://en.wikipedia.org/wiki/Compiler) on Wikipedia
- [WebAssembly](../webassembly/WebAssembly--3cc64514d3.md)
- Related glossary terms:
  - [Just-In-Time (JIT)](https://developer.mozilla.org/en-US/docs/Glossary/Just%20In%20Time%20Compilation)
