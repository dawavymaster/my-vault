---
title: 'MDN — global.set: Wasm variable instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8c46a4afc0b330bbfcfda752a2046837d0789a72d3791427d0a156864f9e7ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — global.set: Wasm variable instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [global.get: Wasm variable instruction](WebAssembly-Reference-Variables-global-get--9b0b94d09e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/variables/global.set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/variables/global.set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.global_set`

## Reference text

The **`global.set`** [variable instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables) sets the value of a global variable.

[MDN InteractiveExample — Wat Demo: global_set](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.set)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (global $var (mut i32) (i32.const 0))
  (func $main
    i32.const 10 ;; load a number onto the stack
    global.set $var ;; set the $var

    global.get $var ;; load $var onto the stack
    call $log ;; log the result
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
global.set identifier
```

- `global.set`
  - : The `global.set` instruction type. Must always be included first.
- `identifier`
  - : An identifier for the global whose value you want to set. This can be one of the following:
    - `name`
      - : The [identifying name](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) set for the global when it was first initialized. This must begin with a `$` symbol, for example `$my_global`.
    - `index`
      - : The global's index number, for example `0` for the first global in the Wasm script, `1` for the second, etc.

### Type

```plain
[new_value] -> []
```

- `new_value`
  - : The new value set for the global. For the `global.set` instruction to succeed, the global must be mutable (the [`mut`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) flag was set when it was declared), and the `new_value` must have the same [`data_type`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) as the global.

### Opcodes

| Instruction  | Binary format | Example text => binary        |
| ------------ | ------------- | ----------------------------- |
| `global.set` | `0x24`        | `global.set 0` => `0x24 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Variables/global.set)

## See also

- [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md)
- [`global.get`](WebAssembly-Reference-Variables-global-get--9b0b94d09e.md)
