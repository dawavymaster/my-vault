---
title: 'MDN — global.get: Wasm variable instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.get
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b054ba9d7b8c68bd9ff3ff6c79e8eb196931d9d2f3274675dddff461d87ba6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — global.get: Wasm variable instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [global.set: Wasm variable instruction](WebAssembly-Reference-Variables-global-set--c029b0168d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.get) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/variables/global.get/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/variables/global.get/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.global_get`

## Reference text

The **`global.get`** [variable instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables) loads the value of a global variable onto the stack.

[MDN InteractiveExample — Wat Demo: global_get](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.get)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (global $var i32 (i32.const 10))
  (func $main

    global.get $var ;; Load the value of $var variable onto the stack
    call $log ;; Log the result

  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

## Syntax

```plain
global.get identifier
```

- `global.get`
  - : The `global.get` instruction type. Must always be included first.
- `identifier`
  - : An identifier for the global whose value you want to get. This can be one of the following:
    - `name`
      - : The [identifying name](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) set for the global when it was declared. This must begin with a `$` symbol, for example `$my_global`.
    - `index`
      - : The global's index number, for example `0` for the first global in the Wasm script, `1` for the second, etc.

### Type

```plain
[] -> [output]
```

- `output`
  - : The global value retrieved by the `global.get` instruction.

### Opcodes

| Instruction  | Binary format | Example text => binary        |
| ------------ | ------------- | ----------------------------- |
| `global.get` | `0x23`        | `global.get 0` => `0x23 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.get)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.get)

## See also

- [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md)
- [`global.set`](WebAssembly-Reference-Variables-global-set--c029b0168d.md)
