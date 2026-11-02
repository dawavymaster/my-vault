---
title: 'MDN — memory: Wasm definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/memory
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dee361a1a08c93acf70508109aaafc5a083aac9501f0c1952457df3553c13783
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 553
---

# MDN — memory: Wasm definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) · [Understanding WebAssembly text format](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [WebAssembly.Memory](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/memory) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/memory/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/memory/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.memory`

## Reference text

The **`memory`** [definition](WebAssembly-Reference-Definitions--a53468ddeb.md) declares a block of linear memory in units of 64KiB pages.

[MDN InteractiveExample — Wat Demo: memory](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/memory)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (memory $my_mem 1 2) ;; start with one memory page, and max of 2 pages
  (func $main

    ;; grow memory by 1 page
    ;; grow returns 1 for success and -1 for failure
    ;; will fail if you grow to more than 2 pages
    (memory.grow $my_mem (i32.const 1))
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
memory name address_type min max
```

- `memory`
  - : The `memory` definition type. Must always be included first.
- `name` *[optional]*
  - : An optional identifying name for the memory. This must begin with a `$` symbol, for example `$my_mem`. If this is omitted, the `memory` can be identified by its index, for example `0` for the first `memory` in the Wasm module, `1` for the second, etc.

- `address_type` *[optional]*
  - : An integer value type that indicates what address type the memory will have. Possible values are:
    - [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)
      - : Data will be stored at 32-bit addresses. Pointers used to identify memory addresses (for example when [storing](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Memory/store) or [loading](WebAssembly-Reference-Memory-load--1c552a078c.md)) will be `i32` values.
    - [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
      - : Data will be stored at 64-bit addresses. Pointers used to identify memory addresses (for example when storing or loading) will be `i64` values.

    If omitted, `address_type` defaults to `i32`.

- `min`
  - : The minimum number of 64KiB pages in the `memory`, which is also the initial number of pages.
- `max` *[optional]*
  - : The maximum number of 64KiB pages in the `memory`.

## Description

WebAssembly memories provide raw working memory for Wasm modules. The `memory` definition itself declares the data store, while [`data`](WebAssembly-Reference-Definitions-data--7dd3057433.md) definitions can be used to initialize a memory with data. For example:

```wat
(module
  (memory $my_mem 1 2)
  (data $greeting (memory $my_mem) (i32.const 0) "Hello world")
  ;; ...
)
```

Each `memory` is defined as a number of "pages", each one 64KiB (65,536 bytes) in size. After the optional identifying memory name, the two number values define the minimum (and initial) number of pages, and the maximum number of pages the memory can contain. The `data` definition is also named, and specifies an identifier for the memory to store the data in. A Wasm module can contain multiple memories, each identifiable by name or index.

If you only have one memory in your module, or you want to store the data in the first memory in the module, you can omit the memory name and identifier, like so:

```wat
(module
  (memory 1 2)
  (data $greeting (i32.const 0) "Hello world")
  ;; ...
)
```

By default, the data is written to memory 0.

Once a `memory` has been created, there are several [memory instructions](WebAssembly-Reference-Memory--7200731cf8.md) available for manipulating it. You can find more details about using Wasm memories in [WebAssembly memory](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md).

### Manipulating Wasm memories from JavaScript

WebAssembly memories can be exported from a Wasm module:

```wat
(module
  (memory (export "memory") 1)
  (data $greeting (i32.const 0) "Hello world")
  ;; ...
)
```

Over in the JavaScript host, they are then available in the relevant [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) object, for example:

```js
WebAssembly.instantiateStreaming(fetch("module.wasm")).then((result) => {
  const mem = result.instance.exports.memory;
  // ...
});
```

The memory is represented by a JavaScript [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) object instance, which can be viewed and modified using [typed array objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [`DataView` objects](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). See [`memory.init`](WebAssembly-Reference-Memory-init--acf10a5ded.md) for an example.

You can also create a new `memory` using the JavaScript [`WebAssembly.Memory()`](WebAssembly-Reference-JavaScript_interface-Memory-Memory--a6bf024811.md) constructor and import it into a Wasm module.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/memory)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/memory)

## See also

- [WebAssembly memory instructions](WebAssembly-Reference-Memory--7200731cf8.md)
- [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md) JavaScript API
