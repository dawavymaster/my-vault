---
title: 'MDN — copy: Wasm table instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/copy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5252124f1e87c0377fcf9936a5d83d192136eea3472ff60b01767ce8687674c8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 548
---

# MDN — copy: Wasm table instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/copy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/copy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/copy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.table_copy`

## Reference text

The **`table.copy`** [table instruction](WebAssembly-Reference-Table--f777f59676.md) copies element references from one [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) location to another.

[MDN InteractiveExample — Wat Demo: table.copy](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/copy)

```wat interactive-example
(module
  (table $first_table 2 funcref)
  (table $second_table 3 funcref)

  (func $f1 (result i32)
    i32.const 42
  )
  (func $f2 (result i32)
    i32.const 100
  )

  (elem $funcs (table $first_table) (i32.const 0) funcref (ref.func $f1) (ref.func $f2))

  (func (export "copy")
    i32.const 1    ;; destination table offset
    i32.const 0    ;; source table offset
    i32.const 2    ;; number of elements to copy
    table.copy $second_table $first_table
  )

  (func (export "accessTable") (param $index i32) (result i32)
    local.get $index
    call_indirect $second_table (result i32)
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.copy();
  const value = result.instance.exports.accessTable(2);
  console.log(value);
});
```

In the above example, we define two tables: `$first_table` with a capacity of two elements, and `$second_table` with a capacity of three elements. We then define two functions that each return a different integer and store those functions in `$first_table` using an active [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) definition.

We then define two exported functions:

- `copy()`, which uses a `table.copy` instruction to copy the two references from `$first_table` into the second and third element slots of `$second_table`.
- `accessTable()`, which calls (via `call_indirect`) the element referenced in `$second_table` in the slot number equal to the function's parameter. It then returns the value returned by the called function.

In the JavaScript, we call the two Wasm functions, then log the value returned from `accessTable()` to the console, which is equal to the return value of the function stored in the third slot of `$second_table`.

## Syntax

```plain
table.copy dest_table source_table
```

- `table.copy`
  - : The `table.copy` instruction type. Must always be included first.
- `dest_table` *[optional]*
  - : The identifier for the `table` you want to copy the references into.
- `source_table` *[optional]*
  - : The identifier for the `table` you want to copy the references from.

`dest_table` and `source_table` can be one of the following:

- `name`
  - : An identifying name [set for the `table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) when it was first defined. This must begin with a `$` symbol, for example `$my_table`.
- `index`
  - : The `table`'s index number, for example `0` for the first `table` in the wasm module, `1` for the second, etc.

If `dest_table` or `source_table` are omitted, they default to `0`.

### Type

```plain
[dest_offset source_offset length] -> []
```

- `dest_offset`
  - : An integer representing the offset to start writing the copied element references to, in the destination table. This will be an [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) or an [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md), to match the [`index_type`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) the `table` was defined with.
- `source_offset`
  - : An integer representing the offset to start copying element references from, in the source table. This will be an `i32` or an `i64`, to match the `index_type` the `table` was defined with.
- `length`
  - : An integer representing the number of references to copy. This will be an `i32` or an `i64`, to match the `index_type` the `table` was defined with. When copying between a 32-bit index table and a 64-bit index table, an `i32` must be used for the `length`.

> [!NOTE]
> `table.copy` copies references in an overlap-aware way. In other words, the copy proceeds as if the source references identified by `source_offset` and `length` was first copied into a temporary value before being copied to `dest_offset`, meaning that if your source and destination data overlap, they don't interfere with one another and the source is cleanly copied into the destination region as expected.

### Traps

If any copied element reference would be out of bounds in the source or destination, the instruction traps.

### Binary encoding

| Instruction  | Binary format                       | Example text => binary                    |
| ------------ | ----------------------------------- | ----------------------------------------- |
| `table.copy` | `0xfc 14:u32 x:tableidx x:tableidx` | `table.copy 0 0` => `0xfc 0x0e 0x00 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/copy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/copy)

## See also

- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
