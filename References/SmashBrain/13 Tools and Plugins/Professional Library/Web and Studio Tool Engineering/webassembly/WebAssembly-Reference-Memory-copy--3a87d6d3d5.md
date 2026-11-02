---
title: 'MDN — copy: Wasm memory instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/copy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b2354465a3495c0c792a78ee51a6d0856bb061c7f51f4c78caa04632e3f37f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 518
---

# MDN — copy: Wasm memory instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/copy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/copy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/copy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.memory_copy`

## Reference text

The **`memory.copy`** [memory instruction](WebAssembly-Reference-Memory--7200731cf8.md) copies data from one [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) region to another.

This is analogous to [`memmove`](https://en.cppreference.com/cpp/string/byte/memmove) in C.

[MDN InteractiveExample — Wat Demo: memory.copy](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/copy)

```wat interactive-example
(module
  (memory $memory1 (export "memory") 1)
  (data $greeting (memory $memory1) (i32.const 0) "Hello ")

  (func (export "copy")
    i32.const 6      ;; destination memory offset
    i32.const 0      ;; source memory offset
    i32.const 5      ;; number of bytes to copy
    memory.copy
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.copy();
  const memBuffer = result.instance.exports.memory.buffer;
  const memArray = new Uint8Array(memBuffer, 0, 11);
  console.log(new TextDecoder().decode(memArray));
});
```

In the above example, we define an exported memory called `$memory1` with a maximum size of one page. We then include:

- A [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definition that contains the string "Hello " and immediately copies it into `$memory1`.
- An exported `copy()` function that copies the string "Hello" starting from byte `0` in `$memory1` to a region starting at byte 6 in `$memory1`. This results in the memory contents becoming "Hello Hello".

In the JavaScript, we call the `copy()` function to update the exported memory's contents, then decode the exported memory's buffer and log the result to the console.

## Syntax

```plain
memory.copy dest_memory source_memory
```

- `memory.copy`
  - : The `memory.copy` instruction type. Must always be included first.
- `dest_memory` *[optional]*
  - : The identifier for the `memory` you want to copy the data into.
- `source_memory` *[optional]*
  - : The identifier for the `memory` you want to copy the data from.

`dest_memory` and `source_memory` can be one of the following:

- `name`
  - : An identifying name [set for the `memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) when it was first defined. This must begin with a `$` symbol, for example `$my_mem`.
- `index`
  - : The `memory`'s index number, for example `0` for the first `memory` in the wasm module, `1` for the second, etc.

If `dest_memory` or `source_memory` are omitted, they default to `0`.

### Type

```plain
[dest_offset source_offset length] -> []
```

- `dest_offset`
  - : An integer representing the offset to start writing the copied data to, in the destination memory. This will be an [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) or an [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md), to match the [`address_type`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) the `memory` was defined with.
- `source_offset`
  - : An integer representing the offset to start copying data from, in the source memory. This will be an `i32` or an `i64`, to match the `address_type` the `memory` was defined with.
- `length`
  - : An integer representing the number of bytes to copy. This will be an `i32` or an `i64`, to match the `address_type` the `memory` was defined with. When copying between a 32-bit and 64-bit memory, an `i32` must be used for the `length`.

> [!NOTE]
> `memory.copy` copies memory regions in an overlap-aware way. In other words, the copy proceeds as if the source data identified by `source_offset` and `length` was first copied into a temporary value before being copied to `dest_offset`, meaning that if your source and destination data overlap, they don't interfere with one another and the source is cleanly copied into the destination region as expected.

### Traps

If any copied byte would be out of bounds in the source or destination, the instruction traps.

### Binary encoding

| Instruction   | Binary format                   | Example text => binary                     |
| ------------- | ------------------------------- | ------------------------------------------ |
| `memory.copy` | `0xfc 10:u32 x:memidx x:memidx` | `memory.copy 0 0` => `0xfc 0x0a 0x00 0x00` |

## Examples

### Copy within the default (0-index) memory

```wat
;; Copy data in default memory from [100, 125] to [50, 75]
i32.const 50 ;; Destination address to copy to
i32.const 100 ;; Source address to copy from
i32.const 25 ;; Number of bytes to copy
memory.copy  ;; Copy memory

;; Copy in default memory using an S-expression
(memory.copy (i32.const 50) (i32.const 100) (i32.const 25))
```

### Copy within a specified memory

```wat
;; Copy data within specific memory from [100, 125] to [50, 75]
i32.const 50 ;; Destination address to copy to
i32.const 100 ;; Source address to copy from
i32.const 25 ;; Number of bytes to copy
memory.copy (memory 2) (memory 2) ;; Copy memory within memory with index 2

;; Copy between memories referenced by their names
i32.const 50 ;; Destination address (in $destMem)
i32.const 100 ;; Source address (in $sourceMem)
i32.const 25 ;; Number of bytes to copy
memory.copy (memory $destMem) (memory $sourceMem) ;; Copy memory from "$sourceMem" to "$destMem"

;; Copy between memories using an S-expression
(memory.copy (memory $destMem) (memory $sourceMem) (i32.const 50) (i32.const 100) (i32.const 25))
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/copy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/copy)

## See also

- [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) definition
