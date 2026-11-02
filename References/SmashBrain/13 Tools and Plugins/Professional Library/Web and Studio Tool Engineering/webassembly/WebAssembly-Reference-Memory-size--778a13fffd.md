---
title: 'MDN — size: Wasm memory instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 188cdcf3f8d860e37e9704299100f17c6dbe7ef1832c79aaba4c2448212c75f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — size: Wasm memory instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/memory/size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.memory_size`

## Reference text

The **`memory.size`** [memory instruction](WebAssembly-Reference-Memory--7200731cf8.md) is used to get the current number of pages in a memory.

The instruction adds the size (in pages) to the top of the stack.
Currently each page is 64KiB.

[MDN InteractiveExample — Wat Demo: size](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/size)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (memory 2)
  (func $main

    memory.size ;; get the memory size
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

Get size of default memory

```wat
;; Get the number of pages in the default memory
memory.size
;; The number of pages is now added at top of stack
```

Get size of specified memory (if multi-memory supported)

```wat
;; Size of memory with index 1
memory.size (memory 1)

;; Size of memory named $memory2
memory.size (memory $memory2)
```

### Instructions and opcodes

| Instruction   | Binary opcode |
| ------------- | ------------- |
| `memory.size` | `0x3f`        |

## Examples

### Getting size of the default memory

The first memory added to a Wasm module is the default memory and has index 0.
We can get the number of pages in this memory by calling `memory.size`.

The code below shows a WAT file that demonstrates this:

```wat
(module
  (import "console" "log" (func $log (param i32)))
  (memory 1 2) ;; default memory with one page and max of 2 pages

  (func $main
    ;; get size
    memory.size
    call $log ;; log the result (1)

    ;; grow default memory by 1 page
    i32.const 1
    memory.grow

    ;;get size again
    memory.size
    call $log ;; log the result (2)
  )
  (start $main) ;; call immediately on loading
)
```

Above we didn't need to specify the memory index in the `memory.size` instruction, but we could have done so using the memory index (0) of the default memory:

```wat
memory.size (memory 0)
```

For completeness, we can use the compiled version of the above file `size.wasm` with code similar to that shown below (the log function is imported into the module, and called by the module):

```js
start();
async function start() {
  const importObject = {
    console: {
      log(arg) {
        console.log(arg);
      },
    },
  };
  const result = await WebAssembly.instantiateStreaming(
    fetch("size.wasm"),
    importObject,
  );
}
start();
```

### Getting size of a particular memory

As memories are defined in a Wasm module they are sequentially allocated an index number from zero.
You can get the size of a specific memory by specifying the `memory` instruction and the desired index or name (if it has one), after the `memory.size` instruction.
If you don't specify a particular memory the default memory with index 0 is used.

The module below shows how you might directly reference a memory by index and by name.

```wat
(module
  (import "console" "log" (func $log (param i32)))
  (memory 1 2)  ;; Default memory with one page and max of 2 pages
  (memory $memory1 2 4)  ;; Memory with index 1, initial 2 page, max 4 pages
  (func $main
    ;; Get size for memory by index
    memory.size (memory 1)
    call $log ;; log the result (2)

    ;; Get size for memory by memory name
    memory.size (memory $memory1)
    call $log ;; log the result (2)
  )
  (start $main)
)
```

The WAT files could be loaded using the same JavaScript code as the first example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/size)
