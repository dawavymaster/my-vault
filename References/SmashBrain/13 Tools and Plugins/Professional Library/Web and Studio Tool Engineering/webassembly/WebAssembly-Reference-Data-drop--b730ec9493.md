---
title: 'MDN — drop: Wasm data instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data/drop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ac02f830510828a4f88ce7886c9ba5825c779a25c0c4be7b71fcf70c95bf4bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — drop: Wasm data instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [init: Wasm memory instruction](WebAssembly-Reference-Memory-init--acf10a5ded.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data/drop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/data/drop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/data/drop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.data_drop`

## Reference text

The **`data.drop`** [data instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data) discards the data contained by a [passive](WebAssembly-Reference-Definitions-data--7dd3057433.md) `data` definition, freeing up its memory, after being used in a [`memory.init`](WebAssembly-Reference-Memory-init--acf10a5ded.md).

> [!NOTE]
> [Active](WebAssembly-Reference-Definitions-data--7dd3057433.md) data segments are dropped automatically during module instantiation, and therefore are not available to drop via `data.drop`.

[MDN InteractiveExample — Wat Demo: data.drop](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data/drop)

```wat interactive-example
(module
  (memory (export "memory") 1)
  (data $greeting "Hello")

  (func (export "init")
    i32.const 0       ;; destination offset in memory
    i32.const 0       ;; offset into the data segment
    i32.const 5       ;; number of bytes to copy
    memory.init $greeting
    data.drop $greeting
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.init();
  const memBuffer = result.instance.exports.memory.buffer;
  const memArray = new Uint8Array(memBuffer, 0, 5);
  console.log(new TextDecoder().decode(memArray));
});
```

In the above example, we define a `memory` and a `data` called `$greeting` that contains the string `Hello`. We then invoke `memory.init` to copy the string over to the `memory`. With this done, the `data` is no longer needed, so we call `data.drop` to free up the memory it was using.

## Syntax

```plain
data.drop identifier
```

- `data.drop`
  - : The `data.drop` instruction type. Must always be included first.
- `identifier`
  - : The identifier for the `data` you want to drop. This can be one of the following:
    - `name`
      - : An identifying name [set for the `data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) when it was first defined. This must begin with a `$` symbol, for example `$my_data`.
    - `index`
      - : The `data`'s index number, for example `0` for the first `data` in the wasm module, `1` for the second, etc.

### Type

```plain
[] -> []
```

### Binary encoding

| Instruction | Binary format          | Example text => binary            |
| ----------- | ---------------------- | --------------------------------- |
| `data.drop` | `0xfc 9:u32 x:dataidx` | `data.drop 0` => `0xfc 0x09 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data/drop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Data/drop)

## See also

- [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) definition
- [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definition
- [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md)
