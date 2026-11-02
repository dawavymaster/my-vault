---
title: 'MDN — init: Wasm memory instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/init
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48315199f1c451c123b586cdfca5dd631a001188c44be6475090e11c03d511c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 483
---

# MDN — init: Wasm memory instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [drop: Wasm data instruction](WebAssembly-Reference-Data-drop--b730ec9493.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/init) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/init/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/init/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.memory_init`

## Reference text

The **`memory.init`** [memory instruction](WebAssembly-Reference-Memory--7200731cf8.md) manually copies the bytes from a [passive](WebAssembly-Reference-Definitions-data--7dd3057433.md) [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definition into a [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md).

[MDN InteractiveExample — Wat Demo: memory.init](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/init)

```wat interactive-example
(module
  (memory (export "memory") 1)
  (data $greeting "Hello World")

  (func (export "init")
    i32.const 0       ;; destination offset in memory
    i32.const 0       ;; offset into the data segment
    i32.const 11      ;; number of bytes to copy
    memory.init $greeting
    data.drop $greeting
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.init();
  const memBuffer = result.instance.exports.memory.buffer;
  const memArray = new Uint8Array(memBuffer, 0, 11);
  console.log(new TextDecoder().decode(memArray));
});
```

In the above example, we specify a `data` definition with the identifier `$greeting`, containing the string "Hello World". In the `init()` function, the `data` segment is written to memory using the `memory.init` instruction; we then drop the `data` segment using [`data.drop`](WebAssembly-Reference-Data-drop--b730ec9493.md), as it is no longer needed.

In the JavaScript, we call the exported `init()` function to write the data definition into memory, then decode the exported memory buffer and log the result to the console.

## Syntax

```plain
memory.init memory_identifier data_identifier
```

- `memory.init`
  - : The `memory.init` instruction type. Must always be included first.

- `memory_identifier` *[optional]*
  - : The identifier for the `memory` you want to copy the `data` into. This can be one of the following:
    - `name`
      - : An identifying name [set for the `memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) when it was first defined. This must begin with a `$` symbol, for example `$my_mem`.
    - `index`
      - : The `memory`'s index number, for example `0` for the first `memory` in the wasm module, `1` for the second, etc.

    If omitted, `memory_identifier` defaults to `0`.

- `data_identifier`
  - : The identifier for the `data` definition you want to copy data from. This can be one of the following:
    - `name`
      - : An identifying name [set for the `data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) when it was first defined. This must begin with a `$` symbol, for example `$my_data`.
    - `index`
      - : The `data`'s index number, for example `0` for the first `data` in the wasm module, `1` for the second, etc.

### Type

```plain
[dest_offset source_offset length] -> []
```

- `dest_offset`
  - : An integer representing the offset to start writing the copied data to, in the destination memory. This will be an [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) or an [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md), to match the [`address_type`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) the `memory` was defined with.
- `source_offset`
  - : An `i32` representing the byte offset in the `data` segment to start reading data from.
- `length`
  - : An `i32` representing the number of bytes to copy.

### Traps

The `memory.init` instruction traps if:

- The `dest_offset` plus the `length` exceeds the size of the `memory`.
- The `source_offset` plus the `length` exceeds the size of the `data` segment.
- The [`data.drop`](WebAssembly-Reference-Data-drop--b730ec9493.md) instruction was previously called on the [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) segment referenced in [`data_identifier`](#data_identifier).

### Binary encoding

| Instruction   | Binary format                   | Example text => binary                     |
| ------------- | ------------------------------- | ------------------------------------------ |
| `memory.init` | `0xfc 8:u32 x:memidx x:dataidx` | `memory.init 0 0` => `0xfc 0x08 0x00 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/init)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/init)

## See also

- [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) definition
- [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definition
