---
title: 'MDN — init: Wasm table instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/init
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3595a5d7e78ddd9f9952a351a3c21d84348260da0f40ea8d8ac179b6b473b3d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 463
---

# MDN — init: Wasm table instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [drop: Wasm elem instruction](WebAssembly-Reference-Elem-drop--133f054e17.md) · [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md) · [i32: Wasm value type](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) · [i64: Wasm value type](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/init) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/init/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/init/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.table_init`

## Reference text

The **`table.init`** [table instruction](WebAssembly-Reference-Table--f777f59676.md) manually copies the references from a [passive](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) definition into a [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md).

[MDN InteractiveExample — Wat Demo: table.init](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/init)

```wat interactive-example
(module
  (table $return_values 2 funcref)

  (func $f1 (result i32)
    i32.const 42
  )
  (func $f2 (result i32)
    i32.const 100
  )

  (elem $funcs funcref (ref.func $f1) (ref.func $f2))

  (func (export "init")
    i32.const 0    ;; destination table index
    i32.const 0    ;; offset into elem segment
    i32.const 2    ;; number of elements to copy
    table.init $funcs
    elem.drop $funcs
  )

  (func (export "accessTable") (param $index i32) (result i32)
    local.get $index
    call_indirect (result i32)
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.init();
  const value = result.instance.exports.accessTable(1);
  console.log(value);
});
```

In the above example, we define a `table`, two functions, and an `elem` segment called `$funcs` that references the two functions. We then invoke `table.init` to copy the references from the `$funcs` `elem` over to the `table`, and drop the `elem` segment using [`elem.drop`](WebAssembly-Reference-Elem-drop--133f054e17.md) when it is no longer needed.

## Syntax

```plain
table.init table_identifier elem_identifier
```

- `table.init`
  - : The `table.init` instruction type. Must always be included first.

- `table_identifier` *[optional]*
  - : The identifier for the `table` you want to insert the references into. This can be one of the following:
    - `name`
      - : An identifying name [set for the `table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) when it was first defined. This must begin with a `$` symbol, for example `$my_table`.
    - `index`
      - : The `table`'s index number, for example `0` for the first `table` in the wasm module, `1` for the second, etc.

    If omitted, `table_identifier` defaults to `0`.

- `elem_identifier`
  - : The identifier for the `elem` you want to copy references from. This can be one of the following:
    - `name`
      - : An identifying name [set for the `elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) when it was first defined. This must begin with a `$` symbol, for example `$my_elem`.
    - `index`
      - : The `elem`'s index number, for example `0` for the first `elem` in the wasm module, `1` for the second, etc.

### Type

```plain
[dest_offset source_offset length] -> []
```

- `dest_offset`
  - : An integer representing the table index to start copying the element references at. This will be an [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) or an [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md), to match the [`index_type`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) the `table` was defined with.
- `source_offset`
  - : An `i32` representing the starting offset in the `elem` [`element_list`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) to start copying the element references from.
- `length`
  - : An `i32` representing the number of references to copy.

### Traps

The `table.init` instruction traps if:

- The `dest_offset` plus the `length` exceeds the size of the `table`.
- The `source_offset` plus the `length` exceeds the size of the `elem` segment.
- The [`elem.drop`](WebAssembly-Reference-Elem-drop--133f054e17.md) instruction was previously called on the [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) segment referenced in [`elem_identifier`](#elem_identifier).

### Binary encoding

| Instruction  | Binary format                      | Example text => binary                    |
| ------------ | ---------------------------------- | ----------------------------------------- |
| `table.init` | `0xfc 12:u32 x:tableidx x:elemidx` | `table.init 0 0` => `0xfc 0x0c 0x00 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/init)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/init)

## See also

- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
- [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) definition
